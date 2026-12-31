import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { normalisePublicationName } from './publication-name.mjs';
import { publicationCreator, publicationCreatorCredit } from './publication-credit.mjs';

const researchRelease = { version: '1.0', date: '2026-08-15' };
const toolkitRelease = { version: '0.1', date: '2026-11-22' };
const agentGuide = { version: '0.5', date: '2027-01-01' };

// Adapt publication links in served copies without changing the authored or imported sources.
export function rewritePublicationLinks(text, siteUrl, legacySiteUrls = []) {
  const boundaries = new Set(['/', '?', '#', ' ', '\t', '\r', '\n', '"', "'", '<', '>', ')', ']', '`']);
  let result = text;
  for (const previous of legacySiteUrls) {
    const legacy = previous.replace(/\/+$/, '');
    if (!/^https?:\/\//.test(legacy)) throw new Error('Legacy publication URLs must be absolute HTTP(S) URLs.');
    result = result.replaceAll(legacy, (match, offset, source) => {
      const next = source[offset + match.length];
      return next === undefined || boundaries.has(next) ? siteUrl : match;
    });
  }
  return result;
}

function sourceCommit(root) {
  const status = spawnSync('git', ['status', '--porcelain', '--untracked-files=normal'], { cwd: root, encoding: 'utf8' });
  if (status.status !== 0 || status.stdout.trim()) return null;
  const head = spawnSync('git', ['rev-parse', 'HEAD'], { cwd: root, encoding: 'utf8' });
  const sha = head.stdout?.trim() || '';
  const supplied = process.env.GITHUB_SHA || '';
  if (supplied && supplied !== sha) throw new Error('The deployment commit does not match the checked-out publication.');
  return head.status === 0 && /^[a-f0-9]{40}$/i.test(sha) ? sha : null;
}

function describeDocument(page) {
  const chapter = page.source.match(/^content\/knowledge\/Project-(OI-BOK-(\d{3}))-/);
  const research = page.source.match(/^content\/research\/Project-(OI-BOK-[A-Z]+-\d{3})-/);
  const component = page.source.match(/-v(\d+(?:\.\d+)*)\.md$/)?.[1] || null;
  const tool = /^content\/tools\/\d{2}-/.test(page.source);
  const workingResearch = ['working-research-chapter', 'working-research-register'].includes(page.kind);
  const toolUpdate = page.kind === 'practice-tool-update';
  const agent = page.path === '/for-agents/';
  const index = page.source.endsWith('/index.md');
  const blogPost = page.kind === 'blog-post';
  const blogIndex = page.path === '/blog/';
  const editorialResearch = ['editorial-evidence-update', 'editorial-source-check'].includes(page.kind);
  const researchIndex = page.path === '/knowledge/' || page.path === '/research/';
  const draft = page.status === 'draft-for-practitioner-review';
  return {
    id: workingResearch ? `${chapter?.[1] || research?.[1]}-working-${component}` : chapter?.[1] || research?.[1] || page.path.replace(/^\/|\/$/g, '').replaceAll('/', '-'),
    kind: workingResearch || toolUpdate ? page.kind : chapter ? 'chapter' : research ? (page.path === '/research/release-record/' ? 'release-record' : 'research-register') : tool ? 'tool' : agent ? 'agent-guide' : blogPost ? 'blog-post' : blogIndex ? 'blog-index' : draft || editorialResearch ? page.kind : index ? 'index' : page.path === '/releases/' ? 'release-notes' : 'policy',
    ...(chapter ? { chapter: Number(chapter[2]) } : {}),
    ...(blogPost ? { author: page.author, published: page.published, published_at: page.published_at, category: page.category } : {}),
    publication_edition: workingResearch ? null : chapter || research || researchIndex ? researchRelease.version : null,
    toolkit_version: toolUpdate ? null : tool || page.path === '/tools/' ? toolkitRelease.version : null,
    component_version: component || page.component_version || (agent ? agentGuide.version : null),
    version_label: page.version,
    status: workingResearch ? 'working-research-edition' : draft ? 'draft-for-practitioner-review' : chapter || research ? 'released-working-synthesis' : tool ? 'practice-resource-for-piloting' : editorialResearch ? 'editorial-evidence-supplement' : blogPost || blogIndex ? 'editorial-commentary' : 'current-editorial-guidance',
    ...(draft ? { based_on_research_edition: researchRelease.version, review_status: 'External practitioner review and field validation pending.' } : {}),
    ...(workingResearch ? { based_on_research_edition: researchRelease.version, review_status: 'Published working research; independent specialist review and field validation pending.' } : {}),
    ...(toolUpdate ? { based_on_toolkit_edition: toolkitRelease.version, review_status: 'Practice resource; independent validation pending.' } : {}),
  };
}

export function buildAgentResources({ root, dist, pages, config, siteUrl }) {
  const guide = pages.find(page => page.path === '/for-agents/');
  if (!guide) throw new Error('The agent guide must be registered at /for-agents/.');
  const commit = sourceCommit(root);
  const draftEditions = [['/guide/', 'Guide'], ['/guide/companion/', 'Working Companion'], ['/model/', 'Visual Model'], ['/diagrams/', 'Visual set']]
    .map(([route, label]) => {
      const page = pages.find(item => item.path === route);
      if (!page?.component_version) throw new Error(`Missing draft component version for ${route}`);
      return `${label} ${page.component_version}`;
    }).join(', ');
  const absolute = route => `${siteUrl}${route}`;
  const guideSource = fs.readFileSync(path.join(root, guide.source));
  const guideCopy = Buffer.from(normalisePublicationName(rewritePublicationLinks(guideSource.toString('utf8'), siteUrl, config.legacySiteUrls)));
  const licence = {
    identifier: 'CC-BY-SA-4.0',
    url: 'https://creativecommons.org/licenses/by-sa/4.0/',
    scope_url: absolute('/licensing/'),
  };
  const documents = pages.map(page => {
    const isGuide = page.path === guide.path;
    const source = isGuide ? guideSource : fs.readFileSync(path.join(root, page.source));
    const reading = Buffer.from(normalisePublicationName(source.toString('utf8')));
    const renamed = !reading.equals(source);
    const data = isGuide ? guideCopy : reading;
    const transforms = [];
    if (isGuide && rewritePublicationLinks(source.toString('utf8'), siteUrl, config.legacySiteUrls) !== source.toString('utf8')) transforms.push('canonical-publication-links');
    if (renamed) transforms.push('publication-name');
    return {
      ...describeDocument(page),
      title: page.title,
      description: page.description,
      html_url: absolute(page.path),
      markdown_url: absolute(isGuide ? '/agents/instructions.md' : `/downloads/${renamed ? 'reading' : 'source'}/${page.source}`),
      repository_path: page.source,
      repository_url: `${config.repository}/blob/${commit || 'main'}/${page.source}`,
      bytes: data.length,
      sha256: crypto.createHash('sha256').update(data).digest('hex'),
      ...(isGuide || renamed ? {
        source_markdown_url: absolute(`/downloads/source/${page.source}`),
        source_bytes: source.length,
        source_sha256: crypto.createHash('sha256').update(source).digest('hex'),
        content_transform: transforms.join('+') || null,
      } : {}),
      preserved_import: Boolean(page.preserve),
      licence: licence.identifier,
    };
  });
  const manifest = {
    schema_version: '1.0',
    title: 'OIBOK agent source catalogue',
    catalogue_scope: 'Published Markdown documents. Download archives, PDFs and CSV registers are linked from the relevant documents.',
    site_url: siteUrl,
    repository_url: config.repository,
    source_commit: commit,
    source_revision: commit ? 'commit' : 'uncommitted-or-unavailable',
    instructions_url: absolute('/agents/instructions.md'),
    guide_url: absolute('/for-agents/'),
    discovery_url: absolute('/llms.txt'),
    research_release: { ...researchRelease, record_url: absolute('/research/release-record/') },
    toolkit_release: { ...toolkitRelease, guide_url: absolute('/tools/guide/') },
    agent_guide: agentGuide,
    licence,
    attribution: publicationCreatorCredit,
    creator: publicationCreator,
    interpretation_notes: [
      'OIBOK 1.0 promotes unchanged v0.3 chapter components. Publication edition and component version are different.',
      'OIBOK is a literature-grounded working synthesis. The whole model has not been independently field validated.',
      'Toolkit 0.1 and agent guidance are practice resources, not validated maturity measures or certification.',
      'The proposed 1.1 editorial amendment has not been applied to the research release.',
      'Blog articles are editorial commentary and practical interpretation, not components or amendments of the research release.',
      'Dated evidence watches and source checks are editorial supplements. Their component versions do not replace research release 1.0; consult their revision assessments for the scope and implementation status.',
      `${draftEditions} are drafts for practitioner review. Their publication does not amend the research release or establish field validation.`,
      'Retrieve the linked document before relying on a search excerpt. Cite sources actually consulted.',
      'Current reading copies use OIBOK consistently as the publication name. Original Markdown downloads preserve authored source bytes, including historical names and website links. For transformed copies, markdown_url, bytes and sha256 identify the served text; source_markdown_url, source_bytes and source_sha256 identify the original source. content_transform records the naming change and, for agent instructions, canonical publication links. preserved_import describes the original source.',
      'Publication content is subject to the licensing policy, including third-party material and brand exceptions.',
    ],
    documents,
  };
  const agentDirectory = path.join(dist, 'agents');
  fs.mkdirSync(agentDirectory, { recursive: true });
  fs.writeFileSync(path.join(agentDirectory, 'instructions.md'), guideCopy);
  fs.writeFileSync(path.join(agentDirectory, 'manifest.json'), JSON.stringify(manifest, null, 2) + '\n');

  const entry = doc => `- [${doc.title}](${doc.markdown_url}): ${doc.description}`;
  const byRoute = route => documents.find(doc => doc.html_url === absolute(route));
  const startRoutes = [guide.path, '/research/release-record/', '/methodology/', '/research/open-questions/'];
  const startIds = new Set(startRoutes.map(route => byRoute(route).id));
  const groups = [
    ['Start here', startRoutes.map(byRoute)],
    ['Knowledge', documents.filter(doc => ['chapter', 'working-research-chapter'].includes(doc.kind) || doc.html_url === absolute('/knowledge/') || doc.html_url === absolute('/knowledge/glossary/'))],
    ['Practical tools', documents.filter(doc => ['tool', 'practice-tool-update'].includes(doc.kind) || doc.html_url === absolute('/tools/') || doc.html_url === absolute('/companion/'))],
    ['Draft readers, Guide and visual resources', documents.filter(doc => doc.status === 'draft-for-practitioner-review')],
    ['Research and evidence', documents.filter(doc => (['research-register', 'working-research-register', 'editorial-evidence-update', 'editorial-source-check'].includes(doc.kind) || doc.html_url === absolute('/research/')) && !startIds.has(doc.id) && doc.html_url !== absolute('/knowledge/glossary/'))],
    ['Blog', documents.filter(doc => doc.kind === 'blog-post' || doc.kind === 'blog-index')],
    ['Project and reuse', documents.filter(doc => (doc.kind === 'policy' || doc.kind === 'release-notes') && !startIds.has(doc.id))],
  ];
  const discovery = [
    '# Organisation Intelligence Body of Knowledge (OIBOK)',
    '',
    '> An open body of knowledge and practical toolkit for examining how organisations orient, coordinate and improve, including work involving AI.',
    '',
    'Use the agent guide to establish the organisational question, select relevant sources, distinguish evidence from interpretation, consider alternatives and produce a practical review, canvas or evaluation plan.',
    '',
    `Research edition: OIBOK ${researchRelease.version} (${researchRelease.date}). Its chapters retain component version 0.3. Practical Toolkit ${toolkitRelease.version} (${toolkitRelease.date}). Agent guide ${agentGuide.version} (${agentGuide.date}). The proposed 1.1 editorial amendment is not a released research edition.`,
    '',
    `RI-01, published 28 December 2026, adds working Chapters 3, 7 and 10 at component 0.4 and working proposition/open-question registers at 0.3. These have distinct document IDs and do not replace research release 1.0. Outcome and Learning Record 0.2 is a separate practice update based on Toolkit 0.1. Read the editorial dispositions at ${absolute('/research/ri01-publication-record/')}.`,
    '',
    `RI-02 and RI-03, published 28 December 2026, added bounded assessment and decision-effectiveness research. The historical working editions introduced at that publication included Chapter 4 at 0.4, Chapter 10 at 0.6, proposition and traceability registers at 0.4, and open questions at 0.5. RI-03 supplies five candidate criteria and a comparative study proposal. Added predictive value and causal contribution remain open; read ${absolute('/research/ri03-publication-record/')}.`,
    '',
    `RI-09 research working editions, dated 31 December 2026: Chapter 4 at 0.6, Chapter 5 at 0.5 and Chapter 10 at 0.12; PROP and TRACE at 0.10, OPEN at 0.11 and DIAG at 0.9. The earlier Guide, Working Companion and Silvergum editions issued with RI-09 were 0.7.14; consult the current source catalogue for later practitioner editions. Decision-artefact records are optional and unvalidated. Distinguish claimed use, actual evidence and versions, criteria, authority, acceptance, continuing ownership and later outcomes. These distinctions are not a mandatory sequence or maturity ladder. Outcome and Learning Record 0.4 is reused. Independent human review and empirical evaluation remain open. Read the publication record at ${absolute('/research/ri-09/publication-record/')}.`,
    `The subsequent opportunity-selection practice update, dated 31 December 2026, adds the application and blank templates at draft 0.1, AI Opportunity and Work Design Canvas 0.2, and Guide, Working Companion and Silvergum 0.7.15. It reuses existing RI-08 and RI-09 material without changing the research chapters or registers. The application remains optional and unvalidated. Read the application at ${absolute('/tools/opportunity-selection/')}, templates at ${absolute('/tools/opportunity-selection/templates/')} and publication record at ${absolute('/tools/opportunity-selection/publication-record/')}.`,
    `Earlier RI-08 working editions, dated 31 December 2026: Chapter 3 at 0.7, Chapters 6 and 9 at 0.5 and Chapter 10 at 0.11; PROP and TRACE at 0.9, OPEN at 0.10 and DIAG at 0.8; Guide, Working Companion and Silvergum at 0.7.13. Capability evidence and gap records are optional and unvalidated. Outcome and Learning Record 0.4 is reused. Independent human review and empirical evaluation remain open. Read the publication record at ${absolute('/research/ri-08/publication-record/')}.`,
    `Earlier RI-07 working editions, dated 31 December 2026: Chapter 1 at 0.4, Chapter 2 at 0.5, Chapter 5 at 0.4 and Chapter 10 at 0.10; PROP and TRACE registers at 0.8, OPEN at 0.9 and DIAG at 0.7; Guide, Working Companion and Silvergum at 0.7.12. Outcome and Learning Record 0.4 is reused. Independent human review and empirical evaluation remain open. Read the publication record at ${absolute('/research/ri-07/publication-record/')}.`,
    '',
    'The research is a working synthesis; the whole model has not been independently field validated. Tools do not provide a validated maturity score or certification. Search results help locate sources; retrieve the relevant Markdown before making evidence claims. Keep organisational evidence separate from OIBOK propositions and agent inference. Access to OIBOK grants no organisational action authority.',
    '',
    'Blog articles provide editorial commentary and practical interpretation. They do not amend the research release or establish new empirical findings.',
    '',
    `${draftEditions} are DRAFT resources for practitioner review, based on OIBOK 1.0. External practitioner review and field validation remain pending. Preserve this draft status when quoting, adapting or recommending them.`,
    '',
    `Original publication content: CC BY-SA 4.0, subject to the licensing policy and third-party exceptions. ${publicationCreatorCredit} Creator profile: ${publicationCreator.url}`,
    '',
    '## Source catalogue',
    '',
    `- [Versioned source catalogue](${absolute('/agents/manifest.json')}): Exact document URLs, publication/component versions, SHA-256 hashes and source commit when available.`,
    '',
    ...groups.flatMap(([heading, docs]) => [`## ${heading}`, '', ...docs.map(entry), '']),
  ].join('\n');
  fs.writeFileSync(path.join(dist, 'llms.txt'), discovery);
  return { sourceCommit: commit, documents: documents.length };
}
