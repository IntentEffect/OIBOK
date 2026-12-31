"""Read-only RI-06 publication-integrity verification.

Checks recorded inputs, blank candidate records, source/claim references,
preserved registers, output copies and review fingerprints. These checks do
not establish empirical validity, independent review or publication approval.
Use --skip-package before packaging; all other checks still run.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'downloads/research/ri06'
DATE = '2026-12-28'


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fingerprint(record, base=ROOT):
    path = base / record['path']
    require(path.is_file(), f'Missing fingerprinted file: {path}')
    require(digest(path) == record['sha256'], f'SHA256 mismatch: {path}')
    if 'bytes' in record:
        require(path.stat().st_size == record['bytes'], f'Length mismatch: {path}')


def rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))


def same_rows(old, new, label):
    require(len(old) == len(new), f'Changed row count: {label}')
    for index, (before, after) in enumerate(zip(old, new)):
        for key, value in before.items():
            require(key in after and after[key] == value,
                    f'Changed inherited field: {label}, row {index + 1}, {key}')


def leaves(value):
    if isinstance(value, dict):
        for item in value.values():
            yield from leaves(item)
    elif isinstance(value, list):
        for item in value:
            yield from leaves(item)
    else:
        yield value


def named(stem, extension='json'):
    return OUT / f'OIBOK-RI06-{stem}-v0.1-{DATE}.{extension}'


def verify(skip_package=False):
    result = {'initiative': 'RI-06', 'date': DATE,
              'scope': 'Publication integrity; not empirical validation or independent human review'}
    baseline = read(named('Baseline-and-Protocol-Manifest'))
    require(len(baseline['baseline_files']) == 32, 'Expected 32 baseline files')
    require(len({x['path'] for x in baseline['baseline_files']}) == 32,
            'Duplicate baseline paths')
    for item in baseline['baseline_files']:
        fingerprint(item)
    fingerprint(baseline['protocol'])
    protocol = ROOT / baseline['protocol']['path']
    require(protocol.read_bytes() == named('Research-Protocol', 'md').read_bytes(),
            'Frozen protocol download differs from source')
    result['baseline_files_verified'] = 32
    result['frozen_protocol_sha256'] = baseline['protocol']['sha256']

    appraisal = read(named('Source-Appraisals'))
    sources = appraisal['sources']
    ids = {item['source_id'] for item in sources}
    require(len(ids) == len(sources) == 18, 'Expected 18 unique appraised source IDs')
    require(len(appraisal['unresolved_leads']) == 2, 'Expected two unresolved leads')
    claims = read(named('Claim-Ledger'))['claims']
    require(len({x['claim_id'] for x in claims}) == len(claims) == 12,
            'Expected 12 unique claims')
    for claim in claims:
        references = {x.strip() for x in claim['source_ids'].split(';') if x.strip()}
        require(references <= ids, f'Unknown source IDs in {claim["claim_id"]}')
    result.update(appraised_sources=18, unresolved_leads=2, claims=12)

    template = read(named('Representation-Evaluation-Template'))
    values = list(leaves(template['record']))
    require(len(template['record']) == 16, 'Expected 16 optional record groups')
    require(len(values) == 105 and all(value is None for value in values),
            'Expected 105 null record leaf values')
    worksheet = rows(named('Competency-Question-Worksheet', 'csv'))
    require(len(worksheet) == 1 and all(value == '' for value in worksheet[0].values()),
            'Competency worksheet must contain exactly one entirely blank data row')
    scenarios = rows(named('Illustrative-Test-Scenarios', 'csv'))
    require(len(scenarios) == len({x['scenario_id'] for x in scenarios}) == 10,
            'Expected 10 unique illustrative scenarios')
    require(all(x['execution_status'] == 'Not executed; illustrative test design'
                and x['observed_result'] == '' for x in scenarios),
            'Scenarios must remain unexecuted with blank observed results')
    result.update(optional_record_groups=16, null_record_values=105,
                  blank_worksheet_rows=1, unexecuted_scenarios=10)

    foundation = read(OUT / 'audit/foundations-search-and-access.json')
    empirical = read(OUT / 'audit/empirical-search-and-access.json')
    root_log = read(OUT / 'audit/root-search-and-access.json')
    declared = read(OUT / 'audit/search-counts.json')
    foundation_batches = [x for x in foundation['events'] if 'queries' in x]
    empirical_batches = empirical['search_batches']
    counts = {
        'foundation_query_strings': sum(len(x['queries']) for x in foundation_batches),
        'foundation_search_calls': len(foundation_batches),
        'empirical_query_strings': sum(len(x['queries']) for x in empirical_batches),
        'empirical_search_calls': len(empirical_batches),
        'empirical_access_events': len(empirical['primary_access_events']),
        'root_query_strings': len(root_log['queries']),
        'root_search_calls': declared['root_search_calls'],
    }
    expected = {'foundation_query_strings': 13, 'foundation_search_calls': 5,
                'empirical_query_strings': 23, 'empirical_search_calls': 7,
                'empirical_access_events': 26, 'root_query_strings': 2,
                'root_search_calls': 1}
    require(counts == expected, f'Unexpected actual search-log counts: {counts}')
    for key, value in counts.items():
        require(declared[key] == value, f'Search-count summary mismatch: {key}')
    require(declared['logged_query_strings'] == 38 and declared['logged_search_calls'] == 13,
            'Search totals must be 38 query strings and 13 calls')
    result['search_log_counts'] = counts
    result['search_count_scope'] = ('38 query strings verified in three logs; 12 foundation/'
                                    'empirical calls derived from logged batches. The root log '
                                    'has two queries without batch IDs; its one call is recorded '
                                    'in search-counts.json, not independently derivable.')

    research_copies = []
    for kind in ['Critical-Review', 'Representation-Specification', 'Study-and-Integration-Plan']:
        target = named(kind, 'md')
        source = ROOT / f'content/research/ri06-review-{DATE}' / target.name
        require(source.read_bytes() == target.read_bytes(), f'Research Markdown mismatch: {kind}')
        require(target.with_suffix('.pdf').is_file(), f'Missing research PDF: {kind}')
        research_copies.append(target.name)
    result['research_markdown_copies'] = research_copies

    for stem, book in [('guide', 'Guide'), ('working-companion', 'Working-Companion'),
                       ('silvergum-case-pack', 'Silvergum-Case-Pack')]:
        source = ROOT / f'content/guide/{stem}-draft-0.7.11.md'
        target = ROOT / f'downloads/guide/OIBOK-{book}-Draft-0.7.11.md'
        require(source.read_bytes() == target.read_bytes(), f'Practitioner Markdown mismatch: {book}')
    practitioner = read(OUT / 'audit/practitioner-publication-qa.json')
    require(practitioner['version'] == '0.7.11' and practitioner['status'].startswith('passed'),
            'Practitioner QA has no passing current-edition status')
    require({x['book'] for x in practitioner['books']} ==
            {'Guide', 'Working-Companion', 'Silvergum-Case-Pack'}, 'Unexpected practitioner books')
    practitioner_outputs = 0
    for book in practitioner['books']:
        require(len(book['outputs']) == 4, f'Expected four output records for {book["book"]}')
        for item in book['outputs']:
            fingerprint(item)
            practitioner_outputs += 1
        for path, sha in book['input_sha256'].items():
            fingerprint({'path': path, 'sha256': sha})
    result['practitioner_output_fingerprints'] = practitioner_outputs
    result['practitioner_qa_sha256'] = digest(OUT / 'audit/practitioner-publication-qa.json')

    register_root = ROOT / 'downloads/research'
    row_counts, csv_counts = {}, {}
    for name, old_version, new_version in [('OPEN', '0.7', '0.8'),
                                          ('TRACE', '0.6', '0.7'), ('DIAG', '0.5', '0.6')]:
        prefix = f'Project-OI-BOK-{name}-001-'
        old = read(register_root / f'{prefix}Complete-Register-v{old_version}.json')
        new = read(register_root / f'{prefix}Complete-Register-v{new_version}.json')
        for key, records in old.items():
            if isinstance(records, list) and records and all(isinstance(x, dict) for x in records):
                same_rows(records, new[key], f'{name}:{key}')
                row_counts[f'{name}:{key}'] = len(records)
        previous_csvs = sorted(register_root.glob(f'{prefix}*-v{old_version}.csv'))
        csv_counts[name] = len(previous_csvs)
        for previous in previous_csvs:
            current = previous.with_name(previous.name.replace(f'-v{old_version}.csv', f'-v{new_version}.csv'))
            require(current.is_file(), f'Missing successor CSV: {current}')
            same_rows(rows(previous), rows(current), previous.name)
    require(csv_counts == {'OPEN': 2, 'TRACE': 6, 'DIAG': 4}, 'Unexpected register CSV inventory')
    result['inherited_json_row_fields_verified'] = row_counts
    result['inherited_csv_files_verified'] = csv_counts
    prop = ROOT / 'content/research/Project-OI-BOK-PROP-001-Consolidated-Proposition-and-Evidence-Register-v0.6.md'
    current_prop = prop.with_name(prop.name.replace('v0.6', 'v0.7'))
    pattern = r'^\| OI-PROP-[A-Z]+-\d+ \|.*$'
    prior_rows = re.findall(pattern, prop.read_text(), flags=re.M)
    current_rows = re.findall(pattern, current_prop.read_text(), flags=re.M)
    require(len(prior_rows) == 182 and prior_rows == current_rows,
            'Original 182 proposition rows changed')
    result['original_proposition_rows_verified'] = 182

    final_review_path = OUT / 'audit/final-consistency-review.json'
    review = read(final_review_path)
    require(review['status'] == 'pass' and not review['unresolved_findings'],
            'Final consistency review is not clear')
    require(len(review['reviewed_artifacts']) == review['reviewed_artifact_count'],
            'Final review artifact count mismatch')
    for item in review['reviewed_artifacts']:
        fingerprint(item)
    result['final_review_artifact_fingerprints'] = len(review['reviewed_artifacts'])
    result['final_review_sha256'] = digest(final_review_path)

    pdf_review_path = OUT / 'audit/research-pdf-visual-review.json'
    pdf_review = read(pdf_review_path)
    require(pdf_review['status'] == 'pass' and not pdf_review['blocking_findings'],
            'Research PDF visual QA is not clear')
    expected_pdfs = {Path(name).with_suffix('.pdf').name for name in research_copies}
    require(len(pdf_review['documents']) == 3 and
            {item['file'] for item in pdf_review['documents']} == expected_pdfs,
            'Research PDF QA document inventory mismatch')
    for item in pdf_review['documents']:
        fingerprint({'path': item['file'], 'sha256': item['sha256']}, OUT)
        require(item['status'] == 'pass', f'PDF QA not passed: {item["file"]}')
        require(item['individually_inspected_pages'] == list(range(1, item['page_count'] + 1)),
                f'Incomplete recorded PDF inspection: {item["file"]}')
    require(sum(item['page_count'] for item in pdf_review['documents']) ==
            pdf_review['scope']['total_pages'] == 18, 'Research PDF QA page count mismatch')
    result['research_pdf_qa'] = {'documents': 3, 'recorded_pages_reviewed': 18,
                               'sha256': digest(pdf_review_path),
                               'scope': 'Current PDF fingerprints and recorded QA scope checked; '
                                        'visual inspection is not re-performed by this verifier.'}

    if skip_package:
        result['package'] = {'status': 'not checked', 'reason': '--skip-package requested'}
    else:
        manifest_path = OUT / 'MANIFEST-SHA256.json'
        manifest = read(manifest_path)['files']
        paths = {x['path'] for x in manifest}
        require(len(paths) == len(manifest), 'Duplicate manifest paths')
        actual = {p.relative_to(OUT).as_posix() for p in OUT.rglob('*')
                  if p.is_file() and p.suffix != '.zip' and p.name != 'MANIFEST-SHA256.json'}
        require(paths == actual, 'Manifest membership differs from current publication files')
        archive = OUT / f'OIBOK-RI06-Review-Package-v0.1-{DATE}.zip'
        with zipfile.ZipFile(archive) as package:
            require(package.testzip() is None, 'Archive CRC verification failed')
            require(len(package.namelist()) == len(set(package.namelist())), 'Duplicate ZIP paths')
            require(set(package.namelist()) == paths | {'MANIFEST-SHA256.json'},
                    'Archive membership differs from manifest')
            for item in manifest:
                fingerprint(item, OUT)
                require(package.read(item['path']) == (OUT / item['path']).read_bytes(),
                        f'Archive content mismatch: {item["path"]}')
            require(package.read('MANIFEST-SHA256.json') == manifest_path.read_bytes(),
                    'Archive manifest differs from current manifest')
        result['package'] = {'status': 'pass', 'manifest_files': len(manifest),
                             'archive_entries': len(manifest) + 1, 'sha256': digest(archive)}
    result['status'] = 'pass'
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skip-package', action='store_true')
    args = parser.parse_args()
    try:
        result = verify(args.skip_package)
    except (AssertionError, OSError, KeyError, ValueError, zipfile.BadZipFile) as error:
        print(json.dumps({'status': 'fail', 'initiative': 'RI-06', 'error': str(error)}, indent=2))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
