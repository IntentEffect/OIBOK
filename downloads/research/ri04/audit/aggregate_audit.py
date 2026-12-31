#!/usr/bin/env python3
"""Build RI-04 metadata-only audit exports without modifying lane inputs.

Counts deliberately distinguish retrieval occurrences, bibliographic records,
report groups, appraisal records and dependent samples. Unknown independent
study/sample counts remain null. No raw third-party response is exported.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import io
import json
import re
import shutil
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit, urlunsplit

LANES = ('direct', 'mechanisms', 'interventions', 'methods')
REQUIRED = ('execution', 'screening', 'studies', 'citations', 'known-items')
OPTIONAL = ('summary', 'deferred')
CITATION_SEEDS = ('M01', 'M02', 'P01', 'P02', 'P03', 'P04', 'L02')
PREPARATION_SEEDS = ('M01', 'M02', 'M03', 'M04', 'M05', 'P01', 'P02', 'P03', 'P04', 'P05', 'L01', 'L02')
FROZEN_NAMES = (
 'OIBOK-RI04-Research-Protocol-v0.1-2026-12-28.md',
 'OIBOK-RI04-Evidence-Search-Plan-v0.1-2026-12-28.md',
 'OIBOK-RI04-Search-Matrix-v0.1-2026-12-28.csv',
 'OIBOK-RI04-Baseline-Manifest-v0.1-2026-12-28.json',
 'OIBOK-RI04-Preparation-Source-Register-v0.1-2026-12-28.json',
 'OIBOK-RI04-Preparation-Source-Register-v0.1-2026-12-28.csv',
 'OIBOK-RI04-Sources-and-Baseline-v0.1-2026-12-28.md',
 'OIBOK-RI04-Search-Execution-Template-v0.1-2026-12-28.csv',
 'OIBOK-RI04-Screening-Template-v0.1-2026-12-28.csv',
 'OIBOK-RI04-Study-Extraction-Template-v0.1-2026-12-28.csv',
 'OIBOK-RI04-Appraisal-Template-v0.1-2026-12-28.csv',
 'OIBOK-RI04-Citation-Queue-Template-v0.1-2026-12-28.csv',
)
SENSITIVE_KEYS = {
 'signature','sig','token','access_token','refresh_token','auth','authorization',
 'password','passwd','credential','credentials','api_key','apikey','key',
 'awsaccesskeyid','key-pair-id','policy','security-token','sessiontoken',
 'se','sp','sv','sr','st','skoid','sktid','skt','ske','sks','skv',
}
URL_PATTERN = re.compile(r'https?://[^\s<>"\x00-\x20]+')
REDACTED_URL_DIGESTS = set()
INPUT_MANIFEST = []
ISSUES = []

def digest_bytes(value): return hashlib.sha256(value).hexdigest()
def digest(value):
    return digest_bytes(json.dumps(value, ensure_ascii=False, sort_keys=True, default=str).encode())
def now(): return datetime.now(timezone.utc).isoformat()
def first(record, *keys, default=None):
    for k in keys:
        if k in record and record[k] is not None: return record[k]
    return default
def as_list(x):
    if x is None:return []
    if isinstance(x,list):return x
    return [x]
def rows(value):
    if isinstance(value,list):return value
    if isinstance(value,dict):
        for key in ('records','events','studies','items'):
            if isinstance(value.get(key),list):return value[key]
    return []
def unique(values):return list(dict.fromkeys(v for v in values if v is not None))
def issue(code, severity, message, **context):
    ISSUES.append(dict(code=code,severity=severity,message=message,context=context))

def signed_url(url):
    try:
        p=urlsplit(url)
        names={k.lower() for k,v in parse_qsl(p.query,keep_blank_values=True)}
        if names&SENSITIVE_KEYS or any(k.startswith(('x-amz-','x-goog-')) for k in names): return True
        expanded=unquote(url).lower()
        return bool(re.search(r'(?:[?&])(?:x-amz-[^=]+|x-goog-[^=]+|awsaccesskeyid|signature|sig|access_token|token|policy)=',expanded))
    except ValueError:return False

def redact_url(url):
    if not signed_url(url):return url
    REDACTED_URL_DIGESTS.add(digest(url))
    try:
        p=urlsplit(url)
        # The complete signed query is removed. A digest preserves original identity.
        # This also avoids leaking a second credential parameter or nested signed URL.
        return urlunsplit((p.scheme,p.netloc,p.path,'',p.fragment))
    except ValueError:return '[signed URL redacted]'

def redact_text(text):
    return URL_PATTERN.sub(lambda m:redact_url(m.group(0)),text)

def safe(value):
    if isinstance(value,str):return redact_text(value)
    if isinstance(value,list):return [safe(v) for v in value]
    if isinstance(value,dict):
        output={}
        for k,v in value.items():
            if str(k).lower() in ('authorization','password','passwd','access_token','refresh_token','api_key','apikey','secret'):
                output[k]='[redacted]'
            else:output[k]=safe(v)
        return output
    return value

def canonical_url(url):
    if not url:return None
    try:
        p=urlsplit(redact_url(str(url)))
        return urlunsplit((p.scheme.lower(),p.netloc.lower(),unquote(p.path).rstrip('/'),p.query,''))
    except ValueError:return str(url)

def normal_title(title):
    title=unicodedata.normalize('NFKD',str(title or '')).casefold()
    title=''.join(c for c in title if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+',' ',title).strip()

def normal_doi(value):
    if not value:return None
    value=unquote(str(value)).strip().lower()
    m=re.search(r'10\.\d{4,9}/[^\s<>"?&#]+',value)
    if not m:return None
    return m.group(0).rstrip('.,;:)').removesuffix('/abstract').removesuffix('/full').removesuffix('/pdf')

def doi_from_url(value):
    if not value:return None
    v=unquote(str(value))
    d=normal_doi(v)
    if d:return d
    return None

def read_input(path,kind,required=False):
    if not path.exists():
        if required:issue('missing_input','error','Required lane input is missing.',path=str(path),kind=kind)
        return None
    data=path.read_bytes()
    entry={'source_path':str(path),'kind':kind,'bytes':len(data),'original_sha256':digest_bytes(data)}
    INPUT_MANIFEST.append(entry)
    try:return json.loads(data)
    except json.JSONDecodeError as e:
        issue('invalid_json','error','Input JSON could not be decoded.',path=str(path),detail=str(e));return None

def timestamp(value):
    if not value:return None
    try:
        return datetime.fromisoformat(str(value).replace(' UTC','+00:00').replace('Z','+00:00')).isoformat()
    except ValueError:
        issue('timestamp_format','warning','Timestamp retained but not parsed.',value=value);return str(value)

def event_args(r):return first(r,'tool_args','request','args',default={})
def search_queries(args):
    out=[]
    for engine in ('system1_search_query','system2_search_query'):
        for q in args.get(engine,[]) or []:
            out.append({'engine':engine,'query':q.get('q'),'domain_filter':q.get('domains'),'recency_filter':q.get('recency')})
    return out

def event_normalise(lane,r,query_by_text):
    eid=first(r,'event_id','record_id')
    args=event_args(r); qs=search_queries(args)
    qids=unique(query_by_text[q['query']] for q in qs if q.get('query') in query_by_text)
    explicit_qid=r.get('query_id')
    if explicit_qid and explicit_qid not in qids and re.fullmatch(r'Q\d{2}',str(explicit_qid)):
        qids.append(explicit_qid)
    phase=r.get('phase','unspecified')
    if qids:kind='fixed_core_search'
    elif qs:kind='ancillary_search'
    elif 'local' in str(phase).lower() or 'download' in str(phase).lower() or 'urllib' in str(r.get('tool','')).lower():kind='local_retrieval'
    else:kind='document_or_metadata_retrieval'
    raw=first(r,'raw_response_internal_path','raw_internal_path','raw_log_internal_only')
    return {
      'audit_event_id':f'{lane}::{eid}','lane':lane,'source_event_id':eid,'event_kind':kind,
      'source_phase':phase,'query_ids':qids,'queries':qs,
      'actual_timestamp_utc':timestamp(first(r,'started_at_utc','actual_started_at_utc','timestamp_utc')),
      'status':first(r,'status',default='executed' if r.get('actual_started_at_utc') else None),
      'tool':first(r,'tool',default='search_service_web_run' if qs or any(k in args for k in ('open','click','find','screenshot')) else None),
      'public_arguments':safe(args),'original_arguments_sha256':digest(args),
      'arguments_redacted':safe(args)!=args,'raw_internal_locator':raw,
      'rank_policy':first(r,'rank_status','result_order','search_result_order',default='See occurrence records; exposure order is not engine rank.'),
      'per_query_attribution':r.get('per_query_attribution'),
      'reported_search_exposure_occurrences':first(r,'search_exposed_url_occurrences','exposed_url_occurrences','exposed_count') if qs else None,
      'reported_distinct_exposed_urls':first(r,'distinct_search_exposed_urls','retained_distinct_urls','distinct_exposed_urls') if qs else None,
      'reported_metadata_blocks':len(first(r,'exposed_result_metadata','source_blocks',default=[])),
      'original_metadata':safe(r),
    }

def citation_containers(value,lane):
    """Return rows and source summaries for all current citation schemas."""
    out=[];coverage=[]
    if not isinstance(value,dict):return rows(value),coverage
    if isinstance(value.get('records'),list):
        out.extend(value['records'])
        for p in value.get('providers',[]):coverage.append(dict(lane=lane,**p))
        # Any explicit extra queue is retained, then occurrence IDs deduplicate it.
        out.extend(value.get('unprocessed_forward_beyond_cap',[]))
    seeds=value.get('seeds') or [value]
    for seed in seeds:
        sid=first(seed,'seed_id','seed')
        for direction in ('backward','forward'):
            section=seed.get(direction)
            if not isinstance(section,dict):continue
            records=section.get('records',[])
            for r in records:
                rr=dict(r);rr.setdefault('seed_id',sid);rr.setdefault('direction',direction)
                out.append(rr)
            excluded_keys={'records','out_of_cap_exposed_records','unprocessed_formal_list'}
            cov={k:v for k,v in section.items() if k not in excluded_keys}
            coverage.append(dict(lane=lane,seed_id=sid,direction=direction,**cov))
            out.extend(section.get('out_of_cap_exposed_records',[]) or [])
            full=section.get('unprocessed_formal_list')
            if isinstance(full,list):out.extend(full)
    return out,coverage

def record_id(r,index):
    return first(r,'occurrence_id','citation_occurrence_id','record_id',default=f'unidentified-{index:05d}')

def disposition(r):return first(r,'original_decision','disposition','decision',default=None)
def decision_category(value):
    value=str(value or '').lower()
    if value in ('retrieval_exposure_only','notice_check_result_only','citation_fallback_exposure'):return 'auxiliary_exposure'
    if value=='possible_shared_sample':return 'unresolved_lineage'
    if value=='scope_extension_queue':return 'scope_extension'
    if any(s in value for s in ('deferred','outside_first20','out_of_cap')):return 'deferred_coverage'
    if any(s in value for s in ('awaiting','unresolved','pending')):return 'pending'
    if value.startswith('exclude'):return 'excluded'
    if 'duplicate' in value or 'companion' in value:return 'duplicate_or_companion'
    if 'include' in value or 'linked_claim' in value:return 'linked_or_included'
    if 'context' in value or 'mechanism' in value:return 'context'
    return 'other_or_unspecified'

def occurrence_normalise(lane,r,index,origin,events):
    rid=record_id(r,index);eid=first(r,'event_id','source_event')
    event=events.get((lane,eid),{})
    sid=first(r,'seed_id','seed');direction=r.get('direction')
    is_citation=bool(direction and sid) or origin=='citations'
    if is_citation:
        kind='incomplete_intext_citation' if r.get('complete_citation') is False or direction=='backward_visible_intext' else 'bibliographic_citation_occurrence'
    elif event.get('event_kind') in ('fixed_core_search','ancillary_search'):kind='search_result_url_occurrence'
    elif r.get('query_id') or r.get('route') in ('core','ancillary','adaptive_search'):kind='search_result_url_occurrence'
    elif lane in ('interventions','methods') and origin=='screening':kind='search_result_url_occurrence'
    else:kind='opened_document_exposure'
    raw_url=r.get('url') or r.get('primary_url')
    title=first(r,'title','title_as_listed','title_and_publication_as_printed')
    refs=unique(as_list(first(r,'reference_id','ref_id','tool_ref','source_reference_id','source_ref'))+as_list(first(r,'source_refs','primary_resolution_refs',default=[])))
    d=disposition(r);cat=decision_category(d)
    explicit_screened=r.get('screened')
    assessed=explicit_screened if explicit_screened is not None else bool(d) and cat!='deferred_coverage'
    qids=event.get('query_ids',[]) or [q for q in as_list(r.get('query_id')) if re.fullmatch(r'Q\d{2}',str(q))]
    cap=first(r,'retained_within_cap','retained_under_cap','within_A01_first20_distinct')
    return {
     'audit_occurrence_id':f'{lane}::{rid}','lane':lane,'source_occurrence_id':rid,'source_components':[origin],
     'occurrence_kind':kind,'source_event_id':eid,'audit_event_id':f'{lane}::{eid}' if eid else None,'query_ids':qids,
     'source_phase':first(r,'phase','route',default=event.get('source_phase')),'source_query_id':r.get('query_id'),
     'seed_id':sid,'direction':direction,'generation':r.get('generation',1 if is_citation else None),
     'provider':r.get('provider'),'provider_url':first(r,'provider_url','provider_list_url','source_url'),
     'actual_exposure_order':first(r,'exposed_order','exposure_order','provider_order','list_position'),
     'engine_rank':r.get('rank'),'title':title,'normalised_title':normal_title(title) or None,
     'title_includes_publication_metadata':bool(r.get('title_and_publication_as_printed') and not r.get('title')),
     'url':safe(raw_url),'original_url_sha256':digest(raw_url) if raw_url else None,
     'canonical_public_url':canonical_url(raw_url),
     'signed_url_redacted':bool(raw_url and safe(raw_url)!=raw_url) or bool(first(r,'signed_url_sanitized','signed_url_query_redacted',default=False)),
     'doi':normal_doi(first(r,'resolved_doi','doi')) or doi_from_url(raw_url),
     'author_year_only':r.get('author_year_as_exposed'),'reference_ids':refs,
     'actual_retrieval_utc':timestamp(first(r,'timestamp_utc',default=event.get('actual_timestamp_utc'))),
     'decision_recorded_utc':timestamp(first(r,'decision_timestamp_utc','decision_recorded_at_utc')),
     'source_stage':first(r,'source_stage','screen_stage','screening_stage',default='title_bibliography' if is_citation else None),
     'original_disposition':d,'decision_category':cat,'reason':r.get('reason'),
     'screening_decision_present':bool(d),'assessed_at_exposed_depth':assessed,
     'title_screened':bool(assessed and title and kind!='incomplete_intext_citation'),
     'retained_under_declared_cap':cap,
     'access_or_inspected_scope':first(r,'inspected_scope','access'),
     'source_linked_study_id':r.get('study_id') or (r.get('record_id') if lane=='mechanisms' and r.get('occurrence_id') else None),
     'original_records':[{'component':origin,'metadata':safe(r)}],
    }

def normal_appraisal(lane,r,index):
    local=first(r,'record_id','study_id',default=f'record-{index}')
    access=first(r,'access_depth','access_class','access')
    scope=first(r,'inspected_scope',default=(r.get('extraction') or {}).get('inspected_scope'))
    if isinstance(access,dict):scope=scope or access.get('inspected');access=access.get('class')
    ex=r.get('extraction') or {}
    refs=unique(as_list(first(r,'reference_ids','inspected_source_refs','tool_refs',default=[])))
    urls=as_list(first(r,'canonical_url','primary_url'))+as_list(r.get('urls'))
    primary=urls[0] if urls else None
    lineage=first(r,'lineage','study_sample_lineage','sample_lineage')
    status=first(r,'review_status','disposition','status','main_review_disposition',default='claim_limited_methods_or_evidence_record' if lane=='methods' else None)
    lower_access=str(access).lower()
    if lane=='direct':depth='bounded_sections' if status=='bounded_appraisal' else 'partial_mapping' if status=='mapping_partial_appraisal' else 'intervention_context'
    elif 'working_paper_methods' in lower_access or ('earlier' in lower_access and 'working paper' in lower_access):depth='earlier_version_plus_final_summary'
    elif 'abstract' in lower_access and not any(x in lower_access for x in ('sections','pages','excerpts','preview','appendices','introduction')):depth='abstract_only'
    elif 'abstract_and_excerpts_only' in lower_access:depth='abstract_and_indexed_excerpts'
    elif 'metadata only' in str(access).lower():depth='metadata_only'
    elif 'inaccessible' in str(access).lower():depth='inaccessible'
    else:depth='see_specified_scope'
    return {
      'audit_appraisal_id':f'{lane}::{local}','lane':lane,'source_record_id':local,
      'source_study_id':r.get('study_id'),'source_bibliographic_id':r.get('bibliographic_record_id'),
      'source_report_version_id':r.get('report_version_id'),'source_sample_id':r.get('sample_id'),'source_analysis_id':r.get('analysis_id'),
      'title':r.get('title'),'normalised_title':normal_title(r.get('title')),'authors':r.get('authors'),
      'publication_year':first(r,'year','publication_year'),'doi':normal_doi(r.get('doi')),
      'primary_url':safe(primary),'urls':safe(unique(urls)),'reference_ids':refs,
      'source_stream':first(r,'source_stream','stream','evidence_stream'),'source_status':status,
      'access_class_as_recorded':access,'inspected_scope':scope,'normalised_access_bucket':depth,
      'design':first(r,'design',default=ex.get('design')),
      'unit_context_denominators':first(r,'sampling_and_levels','units','unit_of_inference',default=ex.get('context_and_level')),
      'sample_denominators':first(r,'denominators','sample'),
      'capability_exposure':first(r,'capability_measure',default=ex.get('exposure')),
      'performance_criterion':first(r,'outcome_measure','outcomes',default=ex.get('outcomes')),
      'time_order':first(r,'chronology','timing'),
      'capability_criterion_overlap':first(r,'capability_outcome_overlap','capability_criterion_overlap','capability_criterion_independence','overlap'),
      'claim_appraisal':first(r,'claim_specific_appraisal','claim_appraisal','appraisal'),
      'permitted_claims':first(r,'permitted_claims','permitted_claim'),
      'costs_burden_distribution':{'costs':first(r,'costs','costs_and_distribution',default=ex.get('costs_distribution')),'distribution':r.get('distribution')},
      'lineage_as_recorded':lineage,
      'notice_check':first(r,'notice_check','correction_replication_validation_check','correction_check'),
      'reviewer':'AI-assisted review; no independent human dual screening established',
      'original_metadata':safe(r),
    }

class UnionFind:
    def __init__(self,n):self.p=list(range(n))
    def find(self,a):
        while self.p[a]!=a:self.p[a]=self.p[self.p[a]];a=self.p[a]
        return a
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b:self.p[b]=a

def build_report_groups(appraisals,occurrences):
    uf=UnionFind(len(appraisals));doi_first={};title_first={};url_first={}
    aliases={'10.2307/255932':'10.5465/255932'}
    for i,a in enumerate(appraisals):
        d=aliases.get(a['doi'],a['doi']);t=a['normalised_title']
        if d:
            if d in doi_first:uf.union(i,doi_first[d])
            else:doi_first[d]=i
        if t:
            if t in title_first:
                j=title_first[t]
                if not a['doi'] or not appraisals[j]['doi'] or a['doi']==appraisals[j]['doi']:uf.union(i,j)
                else:issue('same_title_different_dois','warning','Identical normalised title has different DOIs; no automatic merge.',records=[a['audit_appraisal_id'],appraisals[j]['audit_appraisal_id']])
            else:title_first[t]=i
        for u in a['urls']:
            cu=canonical_url(u)
            if cu in url_first:uf.union(i,url_first[cu])
            else:url_first[cu]=i
    members=defaultdict(list)
    for i,a in enumerate(appraisals):members[uf.find(i)].append(a)
    groups=[];app_to_group={}
    for aa in sorted(members.values(),key=lambda aa:min(x['audit_appraisal_id'] for x in aa)):
        gid='REPORT-'+digest(sorted(a['audit_appraisal_id'] for a in aa))[:12]
        for a in aa:a['audit_report_group_id']=gid;app_to_group[a['audit_appraisal_id']]=gid
        groups.append({'audit_report_group_id':gid,'canonical_title':aa[0]['title'],'dois':unique(a['doi'] for a in aa),
          'appraisal_ids':[a['audit_appraisal_id'] for a in aa],'lanes':unique(a['lane'] for a in aa),
          'cross_lane_duplicate_appraisal':len({a['lane'] for a in aa})>1,
          'merge_rule':'Exact DOI, exact normalised title without conflicting DOI, or shared canonical source URL.',
          'independent_study_count':None,'sample_independence':'Not implied by this bibliographic report group.'})
    doi_map=defaultdict(set);title_map=defaultdict(set);url_map=defaultdict(set);local_map={};related=[]
    for a in appraisals:
        gid=a['audit_report_group_id'];local_map[(a['lane'],a['source_record_id'])]=gid
        if a['source_study_id']:local_map[(a['lane'],a['source_study_id'])]=gid
        if a['doi']:doi_map[aliases.get(a['doi'],a['doi'])].add(gid)
        if a['normalised_title']:title_map[a['normalised_title']].add(gid)
        for u in a['urls']:url_map[canonical_url(u)].add(gid)
        lineage=a['lineage_as_recorded']
        if isinstance(lineage,dict):
            for r in lineage.get('related_reports',[]):
                related.append({'parent_appraisal_id':a['audit_appraisal_id'],'parent_report_group_id':gid,'relationship':'possible_related_report_or_shared_sample','metadata':r})
    links=[]
    for o in occurrences:
        matched=set();reasons=[]
        d=aliases.get(o['doi'],o['doi'])
        if d and d in doi_map:matched|=doi_map[d];reasons.append('exact_doi')
        if o['normalised_title'] in title_map:matched|=title_map[o['normalised_title']];reasons.append('exact_normalised_title')
        if o['title_includes_publication_metadata'] and o['normalised_title']:
            possible=[t for t in title_map if len(t)>40 and o['normalised_title'].startswith(t+' ')]
            if len(possible)==1:matched|=title_map[possible[0]];reasons.append('known_title_prefix_in_printed_bibliography')
        if o['canonical_public_url'] in url_map:matched|=url_map[o['canonical_public_url']];reasons.append('canonical_url')
        k=(o['lane'],o['source_linked_study_id'])
        if k in local_map:matched.add(local_map[k]);reasons.append('lane_explicit_link')
        o['linked_report_groups']=sorted(matched)
        o['report_link_basis']=reasons
        for gid in sorted(matched):links.append({'audit_occurrence_id':o['audit_occurrence_id'],'audit_report_group_id':gid,'link_basis':reasons,'source_lane':o['lane']})
    for g in groups:
        matched=[o for o in occurrences if g['audit_report_group_id'] in o['linked_report_groups']]
        g['linked_occurrence_count']=len(matched);g['discovery_lanes']=unique(o['lane'] for o in matched)
        g['cross_lane_retrieval']=len(g['discovery_lanes'])>1
    return groups,links,related

def build_dependencies(appraisals,related):
    out=[]
    by_id={a['audit_appraisal_id']:a for a in appraisals}
    def add(ids,kind,certainty,basis,external=None):
        actual=[i for i in ids if i in by_id]
        out.append({'dependency_id':'DEP-'+digest([ids,kind,basis])[:12],
          'appraisal_ids':actual,'report_group_ids':unique(by_id[i]['audit_report_group_id'] for i in actual),
          'relationship':kind,'certainty':certainty,'basis':basis,'external_related_identity':external,
          'independent_evidence_rule':'Do not count linked versions, follow-ups or possibly overlapping samples as certainly independent corroboration.'})
    for a in appraisals:
        if a['lineage_as_recorded']:
            add([a['audit_appraisal_id']],'lane_recorded_lineage','as_qualified_in_source',a['lineage_as_recorded'])
        if 'meta-analy' in str(a['design']).lower():
            add([a['audit_appraisal_id']],'review_primary_study_dependence','overlap_not_resolved','Pooled review and its primary studies are not independent cohorts; exact underlying overlap not reconciled.')
    groups=defaultdict(list)
    for a in appraisals:
        lin=a['lineage_as_recorded']
        if isinstance(lin,dict) and lin.get('group'):groups[lin['group']].append(a['audit_appraisal_id'])
    for key,ids in groups.items():
        if len(ids)>1:add(ids,'same_experiment_followup','explicit_in_lane_records',f'Shared lineage group {key}; preserve separate reports and analyses.')
    add(['direct::RI04-D-S06','methods::RI04-M12'],'possible_shared_population_or_dataset','unresolved','Both concern English NHS hospital trusts with a2008 observation window. Root reviewer flagged plausible overlapping trusts; exact sample/data-source linkage is unknown.')
    add(['methods::RI04-M06','methods::RI04-M07'],'same_reported_firm_dataset','explicit_in_lane_records','Both methods records describe4,868 firms and37,262 firm-years with the same period; retain separate reports and do not count them as independent samples.')
    for r in related:add([r['parent_appraisal_id']],'companion_report_candidate','unresolved',r['relationship'],r['metadata'])
    return out

def cross_lane_retrieval_groups(occurrences):
    """Map duplicate discovery across every lane without claiming study identity."""
    uf=UnionFind(len(occurrences));indexes={};title_dois=defaultdict(set)
    for o in occurrences:
        if o['normalised_title'] and o['doi']:title_dois[o['normalised_title']].add(o['doi'])
    for i,o in enumerate(occurrences):
        tokens=[]
        if o['doi']:tokens.append(('doi',o['doi']))
        if o['canonical_public_url']:tokens.append(('url',o['canonical_public_url']))
        t=o['normalised_title']
        if t and len(t)>40 and len(t.split())>=6 and len(title_dois[t])<=1 and not o['title_includes_publication_metadata']:tokens.append(('long_exact_title',t))
        for token in tokens:
            if token in indexes:uf.union(i,indexes[token])
            else:indexes[token]=i
    groups=defaultdict(list)
    for i,o in enumerate(occurrences):groups[uf.find(i)].append(o)
    out=[]
    for oo in groups.values():
        lanes=unique(o['lane'] for o in oo)
        if len(lanes)<2:continue
        ids=sorted(o['audit_occurrence_id'] for o in oo)
        out.append({'retrieval_duplicate_group_id':'DISCOVERY-'+digest(ids)[:12],
          'lanes':lanes,'occurrence_count':len(oo),'audit_occurrence_ids':ids,
          'titles':unique(o['title'] for o in oo),'dois':unique(o['doi'] for o in oo),
          'canonical_locations':unique(o['canonical_public_url'] for o in oo),
          'linked_appraisal_report_groups':unique(g for o in oo for g in o['linked_report_groups']),
          'interpretation':'Same DOI/location or a sufficiently specific exact title. This maps duplicate discovery; generic pages and versions do not establish independent studies or exact sample identity.'})
    return sorted(out,key=lambda x:x['retrieval_duplicate_group_id'])

def source_integrity(appraisals,events,occurrences,inputs,output):
    by_local=defaultdict(list)
    for a in appraisals:
        by_local[a['source_record_id']].append(a['audit_appraisal_id'])
        if a['source_study_id']!=a['source_record_id'] and a['source_study_id']:by_local[a['source_study_id']].append(a['audit_appraisal_id'])
    duplicate_ids={k:v for k,v in by_local.items() if len(set(v))>1}
    if duplicate_ids:issue('ambiguous_source_id','error','Unqualified source IDs resolve to multiple appraisal records.',duplicates=duplicate_ids)
    # Trace tool references to metadata registers, without requiring raw bodies.
    ref_index=defaultdict(lambda:{'event_ids':set(),'occurrence_ids':set(),'appraisal_ids':set()})
    pattern=re.compile(r'turn\d+(?:search|view|fetch)\d+')
    for e in events:
        original=e['original_metadata']
        exposed=original.get('exposed_result_metadata',original.get('source_blocks',[]))
        for ref in pattern.findall(json.dumps(exposed,ensure_ascii=False)):ref_index[ref]['event_ids'].add(e['audit_event_id'])
    for o in occurrences:
        for ref in o['reference_ids']:
            if pattern.fullmatch(str(ref)):ref_index[ref]['occurrence_ids'].add(o['audit_occurrence_id'])
    missing=[]
    for a in appraisals:
        for ref in a['reference_ids']:
            if not pattern.fullmatch(str(ref)):continue
            if not ref_index[ref]['event_ids'] and not ref_index[ref]['occurrence_ids']:missing.append({'audit_appraisal_id':a['audit_appraisal_id'],'reference_id':ref})
            ref_index[ref]['appraisal_ids'].add(a['audit_appraisal_id'])
    # A reference may be in an opened source whose output metadata a lane did not enumerate.
    if missing:issue('tool_ref_not_in_exported_exposure_metadata','warning','Some appraisal tool references are not indexed in search/occurrence metadata; inspect their recorded source events/raw locations if needed. This does not infer a fabricated reference.',references=missing)
    ref_rows=[{'reference_id':ref,**{k:sorted(v) for k,v in val.items()},'traceable_to_exposure_metadata':bool(val['event_ids'] or val['occurrence_ids'])} for ref,val in sorted(ref_index.items())]
    review_root=inputs.parent/'review_inputs'
    if not review_root.exists():review_root=output.parent
    ledger_path=review_root/'OIBOK-RI04-Claim-Ledger-v0.1-2026-12-28.json'
    claim_rows=[];document_rows=[]
    if ledger_path.exists():
        ledger=read_input(ledger_path,'review_claim_ledger',False)
        write_json(output/'review_inputs'/ledger_path.name,ledger)
        for claim in ledger.get('claims',[]):
            source_ids=claim.get('source_record_ids',[]);missing_ids=[s for s in source_ids if s not in by_local]
            claim_rows.append({'claim_id':claim.get('claim_id'),'source_record_ids':source_ids,'audit_appraisal_ids':unique(a for s in source_ids for a in by_local.get(s,[])),'all_source_ids_resolve':not missing_ids,'missing_source_ids':missing_ids})
            if missing_ids:issue('claim_source_id_missing','error','Claim ledger refers to an unknown source ID.',claim_id=claim.get('claim_id'),ids=missing_ids)
    def get_ids(text):
        ids=set(re.findall(r'\bI(?:0[1-9]|1[0-2])\b',text))
        for m in re.findall(r'RI04-M\d{2}(?:/M\d{2})*',text):
            parts=m.split('/');ids.add(parts[0]);ids.update('RI04-'+x for x in parts[1:])
        for m in re.findall(r'RI04-D-S\d{2}(?:/S\d{2})*',text):
            parts=m.split('/');ids.add(parts[0]);ids.update('RI04-D-'+x for x in parts[1:])
        for m in re.findall(r'MECH-[A-Z0-9]+(?:/[A-Z0-9]+)*',text):
            parts=m.split('/');ids.add(parts[0]);ids.update('MECH-'+x for x in parts[1:])
        return sorted(ids)
    for p in sorted(review_root.glob('OIBOK-RI04-*.md')):
        content=p.read_bytes();text=content.decode('utf-8');ids=get_ids(text);missing_ids=[s for s in ids if s not in by_local]
        INPUT_MANIFEST.append({'source_path':str(p),'kind':'review_source_id_input','bytes':len(content),'original_sha256':digest_bytes(content)})
        dest=output/'review_inputs'/p.name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(redact_text(text))
        document_rows.append({'document':p.name,'source_ids':ids,'all_source_ids_resolve':not missing_ids,'missing_source_ids':missing_ids})
        if missing_ids:issue('document_source_id_missing','error','Review Markdown refers to an unknown source ID.',document=p.name,ids=missing_ids)
    notice_rows=[]
    event_ids={(e['lane'],e['source_event_id']) for e in events}
    for a in appraisals:
        check=a['notice_check'] or {};check=check if isinstance(check,dict) else {'note':check}
        ids=unique(as_list(first(check,'event_id','event'))+as_list(check.get('related_report_event_id'))+as_list(check.get('events')))
        missing_events=[x for x in ids if (a['lane'],x) not in event_ids]
        notice_rows.append({'audit_appraisal_id':a['audit_appraisal_id'],'source_record_id':a['source_record_id'],'event_ids':ids,'all_events_resolve':not missing_events,'missing_event_ids':missing_events,'check_as_recorded':check,'interpretation':'A bounded notice search does not certify absence of corrections, retractions or dependent analyses.'})
        if missing_events:issue('notice_event_missing','warning','Notice-check event not located in lane execution register.',appraisal=a['audit_appraisal_id'],ids=missing_events)
    return {'primary_source_record_id_count':len({a['source_record_id'] for a in appraisals}),'unique_unqualified_source_ids_including_study_aliases':len(by_local),'ambiguous_source_ids':duplicate_ids,'claim_source_checks':claim_rows,'document_source_checks':document_rows,'appraisal_reference_count':sum(len(a['reference_ids']) for a in appraisals),'unindexed_tool_references':missing,'validation_basis':'Source IDs checked against the current appraisal records; tool refs checked against exported event/occurrence metadata only.'},ref_rows,notice_rows

def execution_notes(events):
    notes=[]
    for e in events:
        original=e['original_metadata']
        fields={k:original[k] for k in ('logging_note','amendment_note','resolution','error','errors','access_failure','access_limit') if original.get(k)}
        status=str(e.get('status') or '')
        if fields or any(s in status.lower() for s in ('fail','error','block','denied')):
            notes.append({'note_id':'NOTE-'+digest(e['audit_event_id'])[:12],'note_type':'recorded_execution_issue_or_correction','audit_event_ids':[e['audit_event_id']],'actual_timestamp_utc':e['actual_timestamp_utc'],'status':e['status'],'details':fields,'interpretation':'Retained from the execution metadata. An access failure is not evidence of study ineligibility or a null result.'})
    fixed=[e for e in events if e['event_kind']=='fixed_core_search' and e['actual_timestamp_utc']]
    other=[e for e in events if e['event_kind']!='fixed_core_search' and e['actual_timestamp_utc']]
    if fixed and other:
        last=max(fixed,key=lambda e:e['actual_timestamp_utc']);first_other=min(other,key=lambda e:e['actual_timestamp_utc'])
        if first_other['actual_timestamp_utc']<last['actual_timestamp_utc']:
            details={'last_fixed_start':last['actual_timestamp_utc'],'first_noncore_start':first_other['actual_timestamp_utc'],'first_noncore_phase':first_other['source_phase'],'seconds_overlap':(datetime.fromisoformat(last['actual_timestamp_utc'])-datetime.fromisoformat(first_other['actual_timestamp_utc'])).total_seconds()}
            note={'note_id':'NOTE-GLOBAL-SEQUENCING','note_type':'execution_sequencing_note','audit_event_ids':[first_other['audit_event_id'],last['audit_event_id']],'details':details,'interpretation':'One lane began its predefined known-item check one second before another lane began the final fixed query. Each lane completed its own six fixed queries before its ancillary work, as attested by the lane reviewers. This is a global execution-order deviation, not a changed query strategy, eligibility rule or favourable source selection.'}
            notes.append(note);issue('global_sequence_overlap','execution_note',note['interpretation'],**details)
    return notes

def write_json(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(safe(value),ensure_ascii=False,indent=2,default=str)+'\n')

def cell(value):
    if isinstance(value,(dict,list)):return json.dumps(safe(value),ensure_ascii=False,separators=(',',':'))
    if value is None:return ''
    if isinstance(value,bool):return 'true' if value else 'false'
    text=str(safe(value))
    # Prevent spreadsheet formula execution without dropping the underlying JSON value.
    if text.startswith(('=','+','-','@')):return "'"+text
    return text

def write_csv(path,records,columns=None):
    records=list(records)
    if columns is None:columns=unique(k for r in records for k in r if k not in ('original_metadata','original_records'))
    with path.open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=columns,extrasaction='ignore');w.writeheader()
        for r in records:w.writerow({k:cell(r.get(k)) for k in columns})

def export_pair(output,name,records,columns=None):
    write_json(output/(name+'.json'),records);write_csv(output/(name+'.csv'),records,columns)

def self_test():
    test='https://example.org/paper.pdf?X-Amz-Credential=synthetic&X-Amz-Signature=synthetic#page=2'
    assert redact_url(test)=='https://example.org/paper.pdf#page=2'
    assert redact_url('https://example.org/article?id=10.1000%2Fexample')=='https://example.org/article?id=10.1000%2Fexample'
    assert 'synthetic' not in json.dumps(safe({'open':[{'ref_id':test}]}))
    assert normal_doi('https://doi.org/10.1111/joms.12881')=='10.1111/joms.12881'
    assert cell('=SUM(A1:A2)').startswith("'")
    REDACTED_URL_DIGESTS.clear()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    root=Path(__file__).resolve().parents[2]
    parser.add_argument('--inputs',type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument('--baseline',type=Path,default=root/'output'/'ri04')
    parser.add_argument('--output',type=Path,default=root/'output'/'ri04_review'/'audit')
    parser.add_argument('--require-complete',action='store_true')
    parser.add_argument('--self-test',action='store_true')
    opt=parser.parse_args();self_test()
    if opt.self_test:print('Synthetic credential-redaction, DOI-normalisation and CSV-safety checks passed.');return 0
    generated=now();output=opt.output.resolve();output.mkdir(parents=True,exist_ok=True)
    inputs=opt.inputs.resolve();baseline=opt.baseline.resolve()
    qdata=read_input(inputs/'queries.json','frozen_query_input',True) or []
    query_records=rows(qdata);query_by_text={q['exact_query']:q['query_id'] for q in query_records}
    amendments=read_input(inputs/'amendments.json','amendments',True) or []
    data={};input_values={}
    for lane in LANES:
        data[lane]={}
        for name in REQUIRED+OPTIONAL:
            p=inputs/lane/(name+'.json');x=read_input(p,f'lane_{name}',name in REQUIRED)
            if x is not None:data[lane][name]=x;input_values[(lane,name)]=x
    if opt.require_complete and any(i['severity']=='error' for i in ISSUES):
        write_json(output/'audit-validation.json',{'generated_at_utc':generated,'issues':ISSUES});print('Missing or invalid required inputs; see audit-validation.json',file=sys.stderr);return 2
    events=[];event_lookup={}
    for lane in LANES:
        for r in rows(data[lane].get('execution')):
            e=event_normalise(lane,r,query_by_text);events.append(e)
            key=(lane,e['source_event_id'])
            if key in event_lookup:issue('duplicate_event_id','error','Repeated event identifier within lane.',lane=lane,event_id=key[1])
            event_lookup[key]=e
    occ_lookup={}
    coverage=[]
    for lane in LANES:
        citation_rows,cov=citation_containers(data[lane].get('citations'),lane);coverage+=cov
        components=[('screening',rows(data[lane].get('screening'))),('citations',citation_rows),('deferred',rows(data[lane].get('deferred')))]
        for component,rr in components:
            for n,r in enumerate(rr,1):
                o=occurrence_normalise(lane,r,n,component,event_lookup);key=o['audit_occurrence_id']
                if key not in occ_lookup:occ_lookup[key]=o
                else:
                    old=occ_lookup[key]
                    if component in old['source_components']:
                        issue('duplicate_occurrence_within_component','warning','Occurrence ID repeated within one component; original records preserved.',lane=lane,id=key,component=component)
                    old['source_components']=unique(old['source_components']+[component]);old['original_records']+=o['original_records']
                    # Same citation ID in screening and citations is one occurrence, not two.
                    for k in ('seed_id','direction','generation','provider','provider_url','actual_exposure_order','source_event_id','audit_event_id','reason'):
                        if old.get(k) is None:old[k]=o.get(k)
                    if component=='citations':old['occurrence_kind']=o['occurrence_kind']
                    if old['original_disposition']!=o['original_disposition']:
                        issue('decision_difference_across_components','warning','Same occurrence has differing source decisions; no original overwritten.',id=key,decisions=[old['original_disposition'],o['original_disposition']])
    occurrences=list(occ_lookup.values())
    appraisals=[normal_appraisal(lane,r,i) for lane in LANES for i,r in enumerate(rows(data[lane].get('studies')),1)]
    report_groups,report_links,related=build_report_groups(appraisals,occurrences)
    dependencies=build_dependencies(appraisals,related)
    retrieval_duplicates=cross_lane_retrieval_groups(occurrences)
    integrity,reference_index,notice_checks=source_integrity(appraisals,events,occurrences,inputs,output)
    notes=execution_notes(events)
    fixed=[]
    for q in query_records:
        qid=q['query_id'];ee=[e for e in events if qid in e['query_ids']]
        oo=[o for o in occurrences if qid in o['query_ids'] and o['occurrence_kind']=='search_result_url_occurrence']
        actual_strings=[qq['query'] for e in ee for qq in e['queries']]
        same=actual_strings==[q['exact_query']]
        domains=[qq for e in ee for qq in e['queries'] if qq['domain_filter'] or qq['recency_filter'] is not None]
        n_distinct=len({o['original_url_sha256'] for o in oo if o['original_url_sha256']})
        retained=[o for o in oo if o['retained_under_declared_cap'] is not False and o['decision_category']!='deferred_coverage']
        nr=len({o['original_url_sha256'] for o in retained if o['original_url_sha256']})
        row={'query_id':qid,'expected_query':q['exact_query'],'event_count':len(ee),'audit_event_ids':[e['audit_event_id'] for e in ee],
          'exact_single_query_match':same,'system1_only':bool(ee) and all(x['engine']=='system1_search_query' for e in ee for x in e['queries']),
          'no_domain_or_recency_filters':not domains,'actual_timestamps_utc':[e['actual_timestamp_utc'] for e in ee],
          'exposed_url_occurrences':len(oo),'distinct_input_url_strings':n_distinct,'retained_distinct_input_urls':nr,
          'declared_cap':20,'cap_obeyed':nr<=20,'all_exposed_rows_have_decision':all(o['screening_decision_present'] for o in oo),
          'rank_supplied_count':sum(o['engine_rank'] is not None for o in oo),'raw_event_exposure_count':[e['reported_search_exposure_occurrences'] for e in ee],
          'counts_note':'URL strings are counted before output redaction when present in lane inputs. Source-provider hit estimates are not denominators.'}
        fixed.append(row)
        if not same or not row['system1_only'] or domains or nr>20:issue('fixed_query_protocol','error','Fixed query mismatch, engine/filter deviation or cap breach.',query_id=qid,check=row)
        if len(ee)==1 and ee[0]['reported_search_exposure_occurrences'] is not None and ee[0]['reported_search_exposure_occurrences']!=len(oo):
            issue('fixed_exposure_count_mismatch','error','Execution and screening core exposure counts differ.',query_id=qid,reported=ee[0]['reported_search_exposure_occurrences'],rows=len(oo))
    if len(fixed)!=24:issue('frozen_query_count','error','Expected24 fixed query definitions.',found=len(fixed))
    citation_occ=[o for o in occurrences if o['occurrence_kind'] in ('bibliographic_citation_occurrence','incomplete_intext_citation')]
    search_occ=[o for o in occurrences if o['occurrence_kind']=='search_result_url_occurrence']
    retrieval_occ=[o for o in occurrences if o['occurrence_kind']=='opened_document_exposure']
    known=[]
    for lane in LANES:
        for r in rows(data[lane].get('known-items')):
            known.append({'lane':lane,'seed_id':first(r,'seed_id','seed','lead_id'),'core_retrieved':r.get('core_retrieved'),
              'core_occurrence_ids':first(r,'core_occurrences','core_occurrence_ids','retrieval_records',default=[]),
              'known_item_fallback_event':first(r,'known_item_fallback_event','known_item_query_event','doi_title_check_event'),
              'study_id':first(r,'study_id','record_id'),'original_metadata':safe(r)})
    known_seeds={r['seed_id'] for r in known}
    if known_seeds!=set(PREPARATION_SEEDS):issue('known_seed_coverage','error','Known-item coverage differs from12 preparation seeds.',missing=sorted(set(PREPARATION_SEEDS)-known_seeds),extra=sorted(known_seeds-set(PREPARATION_SEEDS)))
    cited_seeds={o['seed_id'] for o in citation_occ}|{c.get('seed_id') for c in coverage}
    if set(CITATION_SEEDS)-cited_seeds:issue('citation_seed_coverage','error','Missing prescribed citation seed metadata.',missing=sorted(set(CITATION_SEEDS)-cited_seeds))
    if any(o['generation'] not in (1,None) for o in citation_occ):issue('second_generation','warning','A citation row reports a later generation; check amendment.')
    seed_counts=[]
    for sid in CITATION_SEEDS:
        oo=[o for o in citation_occ if o['seed_id']==sid]
        forward=[o for o in oo if o['direction']=='forward'];back=[o for o in oo if str(o['direction']).startswith('backward')]
        screened=[o for o in forward if o['assessed_at_exposed_depth']]
        identity=lambda o:o['doi'] or o['canonical_public_url'] or o['normalised_title'] or o['audit_occurrence_id']
        fs=len({identity(o) for o in screened})
        if fs>20:issue('forward_cap','error','More than20 distinct assessed forward records for a seed.',seed=sid,found=fs)
        unassessed_back=[o for o in back if not o['assessed_at_exposed_depth']]
        if unassessed_back:issue('backward_screening_incomplete','warning','Exposed backward records have no screening decision.',seed=sid,count=len(unassessed_back))
        seed_counts.append({'seed_id':sid,'backward_occurrences':len(back),'backward_complete_bibliographic_occurrences':sum(o['occurrence_kind']=='bibliographic_citation_occurrence' for o in back),
          'backward_incomplete_intext_mentions':sum(o['occurrence_kind']=='incomplete_intext_citation' for o in back),
          'backward_title_screened_occurrences':sum(o['title_screened'] for o in back),'forward_exposed_occurrences':len(forward),
          'forward_title_screened_occurrences':sum(o['title_screened'] for o in forward),'forward_screened_distinct_identifier_groups':fs,
          'forward_deferred_occurrences':sum(o['decision_category']=='deferred_coverage' for o in forward),
          'coverage_note':'Counts include overlapping provider records/versions. Unexposed global citations are not fabricated records.'})
    cap_exclusions=[]
    for o in occurrences:
        if o['decision_category']=='excluded' and re.search(r'\b(cap|quota|workload|first\s*\d+|top\s*\d+|priority\s*limit)\b',str(o['reason']),re.I):cap_exclusions.append(o['audit_occurrence_id'])
    if cap_exclusions:issue('possible_cap_as_exclusion','warning','Excluded records mention a workload boundary; inspect to ensure coverage was not mistaken for ineligibility.',ids=cap_exclusions)
    for o in occurrences:
        if not o['screening_decision_present']:issue('missing_occurrence_decision','warning','Exposed occurrence lacks a decision.',id=o['audit_occurrence_id'])
        if o['source_event_id'] and (o['lane'],o['source_event_id']) not in event_lookup:
            issue('unmatched_event_reference','warning','Occurrence event does not match the lane execution register.',id=o['audit_occurrence_id'],event=o['source_event_id'])
    unresolved=[]
    for o in occurrences:
        if o['decision_category'] in ('pending','deferred_coverage','other_or_unspecified','scope_extension','unresolved_lineage') or o['occurrence_kind']=='incomplete_intext_citation':
            unresolved.append({'queue_id':'QUEUE-'+digest(o['audit_occurrence_id'])[:12],'queue_kind':'incomplete_identity' if o['occurrence_kind']=='incomplete_intext_citation' else o['decision_category'],
              'audit_occurrence_id':o['audit_occurrence_id'],'lane':o['lane'],'seed_id':o['seed_id'],'direction':o['direction'],'title':o['title'],
              'author_year_only':o['author_year_only'],'url':o['url'],'doi':o['doi'],'original_disposition':o['original_disposition'],'reason':o['reason'],
              'linked_appraisal_report_groups':o['linked_report_groups'],'cross_lane_reconciliation_available':bool(o['linked_report_groups']),
              'not_an_exclusion':o['decision_category']!='excluded'})
    for a in appraisals:
        if a['normalised_access_bucket'] in ('abstract_only','metadata_only','inaccessible','partial_mapping','earlier_version_plus_final_summary','abstract_and_indexed_excerpts'):
            unresolved.append({'queue_id':'ACCESS-'+digest(a['audit_appraisal_id'])[:12],'queue_kind':'claim_specific_access_limit','audit_appraisal_id':a['audit_appraisal_id'],
              'lane':a['lane'],'title':a['title'],'url':a['primary_url'],'doi':a['doi'],'reason':a['access_class_as_recorded'],
              'not_an_exclusion':True,'permitted_claims':a['permitted_claims']})
    # Audit messages are coverage findings, not automatically blocking scientific conclusions.
    issue('independent_sample_count_unknown','limitation','No independent-study or sample denominator is derived from appraisals. Report versions, follow-ups, pooled studies and possible population overlap remain linked.')
    issue('citation_coverage_partial','limitation','A01 permits bounded forward discovery. Exposed deferred records and advertised-but-unenumerated totals remain separate; provider lists do not constitute a citation census.')
    issue('report_appraisal_partial','limitation','Pending report queues and claim-specific access limits are preserved. Completing title-level screening does not complete full-text appraisal of all candidate reports.')
    if any('logging_note' in e['original_metadata'] for e in events):issue('unpersisted_retrieval_before_retry','limitation','Direct O11 records an immediate retry after a prior retrieval response failed to persist. The prior raw response and exact timestamp are unavailable; fixed-query logs are unaffected.')
    core_starts=[e['actual_timestamp_utc'] for e in events if e['event_kind']=='fixed_core_search' and e['actual_timestamp_utc']]
    adaptive_starts=[e['actual_timestamp_utc'] for e in events if e['event_kind']!='fixed_core_search' and e['actual_timestamp_utc']]
    ordering=bool(core_starts and adaptive_starts and max(core_starts)<=min(adaptive_starts))
    lane_counts=[]
    for lane in LANES:
        ee=[e for e in events if e['lane']==lane];oo=[o for o in occurrences if o['lane']==lane];aa=[a for a in appraisals if a['lane']==lane]
        lane_counts.append({'lane':lane,'execution_events':len(ee),'individual_search_queries':sum(len(e['queries']) for e in ee),
          'fixed_queries':len({q for e in ee for q in e['query_ids']}),'core_url_occurrences':sum(bool(o['query_ids']) and o['occurrence_kind']=='search_result_url_occurrence' for o in oo),
          'all_search_result_url_occurrences':sum(o['occurrence_kind']=='search_result_url_occurrence' for o in oo),
          'opened_document_exposures_registered':sum(o['occurrence_kind']=='opened_document_exposure' for o in oo),
          'citation_occurrences':sum(o['occurrence_kind'] in ('bibliographic_citation_occurrence','incomplete_intext_citation') for o in oo),
          'appraisal_records':len(aa),'source_access_buckets':dict(Counter(a['normalised_access_bucket'] for a in aa)),
          'core_pending_occurrences':sum(bool(o['query_ids']) and o['occurrence_kind']=='search_result_url_occurrence' and o['decision_category']=='pending' for o in oo),
          'all_pending_occurrences':sum(o['decision_category']=='pending' for o in oo),
          'citation_pending_occurrences':sum(o['occurrence_kind']=='bibliographic_citation_occurrence' and o['decision_category']=='pending' for o in oo),
          'deferred_occurrences':sum(o['decision_category']=='deferred_coverage' for o in oo),
          'unresolved_queue_rows':sum(x['lane']==lane for x in unresolved)})
    summary={'schema_version':'1.0','generated_at_utc':generated,'availability_cutoff':'2026-12-28','user_timezone':'Australia/Sydney',
      'reviewer':'AI-assisted aggregation and audit; not independent human dual screening',
      'fixed_query_definitions':len(query_records),'fixed_queries_with_matching_execution':sum(x['exact_single_query_match'] for x in fixed),
      'fixed_query_url_occurrences':sum(x['exposed_url_occurrences'] for x in fixed),
      'search_result_url_occurrences_all_routes':len(search_occ),'opened_document_exposures_registered':len(retrieval_occ),
      'citation_occurrences':len(citation_occ),'complete_bibliographic_citation_occurrences':sum(o['occurrence_kind']=='bibliographic_citation_occurrence' for o in citation_occ),
      'incomplete_intext_citation_mentions':sum(o['occurrence_kind']=='incomplete_intext_citation' for o in citation_occ),
      'citation_occurrences_title_screened':sum(o['title_screened'] for o in citation_occ),
      'citation_occurrences_deferred':sum(o['decision_category']=='deferred_coverage' for o in citation_occ),
      'appraisal_records':len(appraisals),'bibliographic_report_groups_from_appraisal_records':len(report_groups),
      'cross_lane_duplicate_appraisal_groups':sum(g['cross_lane_duplicate_appraisal'] for g in report_groups),
      'report_groups_retrieved_across_lanes':sum(g['cross_lane_retrieval'] for g in report_groups),
      'cross_lane_duplicate_discovery_groups':len(retrieval_duplicates),
      'known_item_seeds_recorded':len(known_seeds),'known_items_core_retrieved':sum(r['core_retrieved'] is True for r in known),
      'independent_study_count':None,'independent_sample_count':None,'unresolved_queue_rows':len(unresolved),
      'unresolved_queue_categories':dict(Counter(q['queue_kind'] for q in unresolved)),
      'unresolved_queue_counting_note':'Includes pending exposures, unresolved identities/lineage, proposed scope extensions, coverage-deferred entries and explicitly classified appraisal access limits. Auxiliary notice/retrieval-only exposures stay in the occurrence register rather than this queue. The access categories are descriptive, not a completeness score; consult every appraisal scope.',
      'core_pending_occurrences':sum(x['core_pending_occurrences'] for x in lane_counts),
      'all_pending_occurrences':sum(x['all_pending_occurrences'] for x in lane_counts),
      'source_id_integrity':{'primary_source_ids':integrity['primary_source_record_id_count'],'claim_count_checked':len(integrity['claim_source_checks']),'documents_checked':len(integrity['document_source_checks']),'unresolved_claim_or_document_ids':sum(len(x['missing_source_ids']) for x in integrity['claim_source_checks']+integrity['document_source_checks'])},
      'all_fixed_start_times_precede_first_adaptive_start':ordering,
      'ordering_limit':'Registers record starts, not complete operation-end timestamps. Each lane attests completing its own fixed searches first. The one-second global overlap is retained in issue-correction-audit; no strict global all-fixed-before-noncore claim is made.',
      'lane_counts':lane_counts,'citation_seed_counts':seed_counts,
      'counting_rules':['Occurrences are never summed as independent studies.','Same-ID citation rows repeated in screening and citations are one occurrence with both provenance origins.','Bibliographic grouping is conservative and does not assert independent samples.','In-text author-year mentions are not resolved bibliographic reports.','Raw open-document counts are not comparable across lanes; search-result and citation counts are reported separately.','Unsigned canonical locations replace signed query credentials in exported metadata; original input hashes remain available.'],
      'possible_exclusions_due_to_caps':cap_exclusions,'raw_third_party_content_included':False,
    }
    # Archive only own metadata and frozen protocol inputs, never raw responses or papers.
    for (lane,name),x in input_values.items():write_json(output/'inputs'/lane/(name+'.json'),x)
    write_json(output/'inputs'/'queries.json',qdata);write_json(output/'inputs'/'amendments.json',amendments)
    write_json(output/'amendments.json',amendments)
    frozen_manifest=[]
    for name in FROZEN_NAMES:
        src=baseline/name
        if not src.exists():issue('frozen_input_missing','warning','A proposed frozen protocol/baseline input was not found.',filename=name);continue
        content=src.read_bytes();text=content.decode('utf-8-sig')
        if src.suffix=='.json':clean=json.dumps(safe(json.loads(text)),ensure_ascii=False,indent=2)+'\n'
        else:clean=redact_text(text)
        dest=output/'frozen_inputs'/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(clean)
        frozen_manifest.append({'filename':name,'source_path':str(src),'original_sha256':digest_bytes(content),'packaged_sha256':digest_bytes(dest.read_bytes()),'credential_redaction_applied':redact_text(text)!=text,'role':'Historical protocol/preparation baseline; status text is preserved and not recast as current execution.'})
    for entry in INPUT_MANIFEST:
        p=Path(entry['source_path'])
        entry['unchanged_during_aggregation']=p.exists() and digest_bytes(p.read_bytes())==entry['original_sha256']
        if not entry['unchanged_during_aggregation']:issue('input_changed_during_run','error','Input changed while snapshot was assembled. Rerun before release.',path=str(p))
    summary['unique_original_url_values_redacted_this_run']=len(REDACTED_URL_DIGESTS)
    export_pair(output,'search-execution',events)
    export_pair(output,'fixed-query-checks',fixed)
    export_pair(output,'screening-occurrences',occurrences)
    export_pair(output,'citation-occurrences',citation_occ)
    export_pair(output,'citation-provider-coverage',coverage)
    export_pair(output,'citation-seed-counts',seed_counts)
    export_pair(output,'appraisal-records',appraisals)
    export_pair(output,'report-groups',report_groups)
    export_pair(output,'report-occurrence-links',report_links)
    export_pair(output,'related-report-candidates',related)
    export_pair(output,'sample-dependencies',dependencies)
    export_pair(output,'cross-lane-retrieval-duplicates',retrieval_duplicates)
    export_pair(output,'issue-correction-audit',notes)
    export_pair(output,'source-reference-index',reference_index)
    export_pair(output,'notice-checks',notice_checks)
    write_json(output/'source-id-integrity.json',integrity)
    export_pair(output,'unresolved-queue',unresolved)
    export_pair(output,'known-items',known)
    write_json(output/'audit-summary.json',summary)
    write_json(output/'input-manifest.json',{'generated_at_utc':generated,'lane_inputs':INPUT_MANIFEST,'frozen_inputs':frozen_manifest})
    errors=[i for i in ISSUES if i['severity']=='error'];warnings=[i for i in ISSUES if i['severity']=='warning']
    validation={'generated_at_utc':generated,'technical_status':'pass' if not errors else 'needs_resolution','errors':len(errors),'warnings':len(warnings),'issues':ISSUES,
      'checks':{'required_input_files_present':not any(i['code']=='missing_input' for i in ISSUES),'fixed_queries_exact':all(r['exact_single_query_match'] for r in fixed),'core_caps_obeyed':all(r['cap_obeyed'] for r in fixed),
      'source_files_unchanged':all(e['unchanged_during_aggregation'] for e in INPUT_MANIFEST),'excluded_due_to_arbitrary_cap_detected':bool(cap_exclusions),'raw_content_exported':False},
      'scientific_completion_note':'A technically valid audit does not upgrade access depth, causal inference, independence or evidence coverage.'}
    write_json(output/'audit-validation.json',validation)
    write_json(output/'data-dictionary.json',{
      'audit_occurrence_id':'Qualified lane identifier; one exposure, not one study.',
      'occurrence_kind':['search_result_url_occurrence','opened_document_exposure','bibliographic_citation_occurrence','incomplete_intext_citation'],
      'original_disposition':'Unchanged lane decision. Derived links do not overwrite it.',
      'source_components':'All metadata components in which the same occurrence was recorded; duplicated representation is not counted twice.',
      'audit_report_group_id':'Conservative bibliographic grouping among appraisal records; never an independent-sample assertion.',
      'original_url_sha256':'Digest of URL string before export redaction when available in lane metadata; redacted source metadata may already have lost signed query details.',
      'null':'Unknown/not applicable, never silently treated as zero.',
      'csv_nested_values':'Arrays and objects are JSON-encoded cells; formula-leading scalar cells are prefixed with an apostrophe for spreadsheet safety.',
      'citation_advertised_totals':'Provider metadata only; conflicts and unenumerated totals are retained without inventing records.',
    })
    readme=f'''# RI-04 metadata audit package

Generated: {generated}. Availability cutoff: 28 December 2026, Australia/Sydney.

This package contains review metadata and the frozen protocol inputs. It contains no raw third-party papers, source response bodies or proprietary questionnaire items. Signed URL query credentials are removed from exported metadata; original source-input digests preserve the audit trail.

## Counts and interpretation

- Fixed core: {summary['fixed_queries_with_matching_execution']} of24 exact queries; {summary['fixed_query_url_occurrences']} exposed query-URL occurrences.
- All search routes: {len(search_occ)} search-result URL occurrences. Opened-document exposures are separate and have different lane coverage.
- Citation discovery: {len(citation_occ)} occurrences, comprising {summary['complete_bibliographic_citation_occurrences']} bibliographic occurrences and {summary['incomplete_intext_citation_mentions']} incomplete author-year mentions. Of the bibliographic occurrences, {summary['citation_occurrences_title_screened']} were title-screened and {summary['citation_occurrences_deferred']} exposed entries remain deferred under A01.
- Appraisal: {len(appraisals)} source records in {len(report_groups)} conservative bibliographic groups. These are not independent-study counts.
- Unresolved queue: {len(unresolved)} occurrence/access rows; duplicate sources and cross-lane appraisal links remain visible.

Read `audit-validation.json` before using the exports. Technical validation status: **{validation['technical_status']}**, with {len(errors)} errors and {len(warnings)} warnings. Coverage and methodological limitations remain even when technical checks pass.

## Files

Each principal register has JSON and CSV versions. JSON retains original lane metadata and provenance. CSV keeps structured nested values in JSON cells. `screening-occurrences` merges repeated representations of the same citation ID without deleting appearances across queries/providers. `report-occurrence-links` identifies exact DOI, title, URL or explicit lane matches. It does not adjudicate scientific eligibility. `sample-dependencies` preserves confirmed follow-ups and unresolved overlap; no independent-study denominator is manufactured.

`cross-lane-retrieval-duplicates` maps repeated discovery across lanes. `issue-correction-audit` retains execution corrections, access failures recorded in event metadata and the one-second global sequencing overlap. `source-id-integrity` checks narrative and Claim Ledger source IDs against all {len(appraisals)} appraisal records. `source-reference-index` checks tool references against exported exposure metadata; an unindexed open-document reference is explicitly flagged without assuming fabrication. `notice-checks` preserves the scope and provenance of targeted correction/retraction/replication searches.

`inputs/` contains the metadata used for this run. `frozen_inputs/` preserves the initiation protocol, search plan, matrix, baseline and preparation records, including their historical planned-status wording. `review_inputs/` contains the three narrative Markdown files and the Claim Ledger JSON used for source-ID validation. `amendments.json` records A01. `input-manifest.json` records original and packaged hashes. `MANIFEST-SHA256.json` fingerprints this package.

## Reproduce

From an original workspace:

```sh
python work/ri04_review/aggregate_audit.py --require-complete
```

From this standalone metadata package, write to a separate destination:

```sh
python aggregate_audit.py --inputs inputs --baseline frozen_inputs --output ../audit-rerun --require-complete
```

The script does not modify lane inputs. A synthetic credential-redaction/CSV-safety check is available through `--self-test`. Rerun after any lane metadata change. Input hashes are checked for concurrent edits during each run.

## Limits

All screening and this audit are AI-assisted. No independent human dual screening has occurred. The bounded search, provider lists and report appraisals do not establish exhaustiveness or saturation. Pending access and identity cases are not negative evidence. Claims remain limited to the sections actually inspected in the source appraisal records. Advertised citation totals, retrieval occurrences, bibliographic report groups and independent samples are different quantities.
'''
    (output/'README.md').write_text(readme)
    own=Path(__file__).resolve();target=output/'aggregate_audit.py'
    if own!=target.resolve():shutil.copyfile(own,target)
    manifest=[]
    for f in sorted(output.rglob('*')):
        if f.is_file() and f.name!='MANIFEST-SHA256.json':manifest.append({'path':str(f.relative_to(output)),'bytes':f.stat().st_size,'sha256':digest_bytes(f.read_bytes())})
    write_json(output/'MANIFEST-SHA256.json',{'generated_at_utc':generated,'files':manifest})
    print(json.dumps({'output':str(output),'technical_status':validation['technical_status'],'errors':len(errors),'warnings':len(warnings),'counts':summary},ensure_ascii=False,indent=2))
    return 2 if errors else 0

if __name__=='__main__':sys.exit(main())
