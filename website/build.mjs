import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import crypto from 'node:crypto';
import { renderHome, renderLayout, renderSearch } from './layout.mjs';
import { buildAgentResources, rewritePublicationLinks } from './agents.mjs';
import { prepareBlogPosts, renderBlogIndex, renderBlogFeed } from './blog.mjs';
import { renderModel } from './model.mjs';
import { formatPropositionRegister } from './proposition-register.mjs';
import { buildBrutalistPreview } from './brutalist.mjs';
import { guideIndex, splitGuide } from './guide-chapters.mjs';
import { normalisePublicationName, normalisePublicationHtml } from './publication-name.mjs';
import { renderHome as renderPreviousHome, renderLayout as renderPreviousLayout, archiveMetadata } from './archives/homepage-previous.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const dist = path.join(root, 'dist');
const json = (name) => JSON.parse(fs.readFileSync(path.join(root, name), 'utf8'));
const config = json('website/config.json');
const diagrams = json('website/diagrams.json');
const basePath = (process.env.BASE_PATH ?? config.basePath).replace(/\/+$/, '');
if (basePath && !/^\/[A-Za-z0-9_/-]+$/.test(basePath)) throw new Error('BASE_PATH must be empty or a URL path beginning with /.');
const siteUrl = (process.env.SITE_URL || `${config.origin}${basePath}`).replace(/\/+$/, '');
if (!/^https?:\/\//.test(siteUrl)) throw new Error('SITE_URL must be an absolute HTTP(S) URL.');
const parsedSiteUrl = new URL(siteUrl);
if (parsedSiteUrl.search || parsedSiteUrl.hash || parsedSiteUrl.pathname.replace(/\/+$/, '') !== basePath) throw new Error('SITE_URL must have the same path as BASE_PATH and no query or fragment.');
const sourceRef = process.env.SOURCE_REF || process.env.GITHUB_HEAD_REF || 'main';
const blogPosts = prepareBlogPosts(json('website/blog-posts.json'));
const pages = [...json('website/imported-pages.json'), ...json('website/policy-pages.json'), ...json('website/extra-pages.json'), ...blogPosts];
if (!pages.some(page => page.path === '/blog/' && page.source === 'content/blog/index.md')) throw new Error('Register the blog index at /blog/.');
const escape = (value) => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const unescape = (value) => String(value).replace(/&#(x[\da-f]+|\d+);/gi, (_, n) => String.fromCodePoint(n[0].toLowerCase() === 'x' ? parseInt(n.slice(1),16) : Number(n))).replace(/&(?:amp|lt|gt|quot|apos|nbsp|#39);/g, c => ({'&amp;':'&','&lt;':'<','&gt;':'>','&quot;':'"','&apos;':"'",'&#39;':"'",'&nbsp;':' '}[c]));
const plain = (html) => unescape(html.replace(/<[^>]*>/g, ' ')).replace(/\s+/g, ' ').trim();
const routes = new Set(['/', '/homepage-previous/', '/search/', '/404.html']);
for (const page of pages) {
  if (!/^\/[a-z0-9/-]*\/$/.test(page.path) || routes.has(page.path)) throw new Error(`Invalid or duplicate page route: ${page.path}`);
  routes.add(page.path);
  const source = path.resolve(root, page.source);
  if (!source.startsWith(root + path.sep) || !fs.existsSync(source)) throw new Error(`Missing or unsafe source: ${page.source}`);
}
const pandocVersion = spawnSync('pandoc', ['--version'], {encoding:'utf8'});
if (pandocVersion.error || pandocVersion.status !== 0) throw new Error('Install Pandoc 3 (or later) to build the scholarly Markdown and footnotes.');
fs.rmSync(dist, { recursive: true, force: true });
fs.mkdirSync(dist, { recursive: true });
for (const folder of ['assets', 'downloads']) fs.cpSync(path.join(root, folder), path.join(dist, folder), { recursive: true });
fs.copyFileSync(path.join(root, 'CITATION.cff'), path.join(dist, 'CITATION.cff'));
const assetPaths = {};
for (const file of ['styles.css', 'editorial.css', 'client.js', 'model.css', 'model.js']) {
  const data = fs.readFileSync(path.join(root, 'website', file));
  const version = crypto.createHash('sha256').update(data).digest('hex').slice(0, 12);
  const extension = path.extname(file);
  const versioned = `${path.basename(file, extension)}.${version}${extension}`;
  fs.writeFileSync(path.join(dist, 'assets', versioned), data);
  // Retain the old URLs for readers with a previously cached HTML page.
  fs.writeFileSync(path.join(dist, 'assets', file), data);
  assetPaths[file] = `/assets/${versioned}`;
}
const search = [];
const pageRecords = [];
const chapterPages = pages.filter(page => /^content\/knowledge\/Project-OI-BOK-\d{3}-/.test(page.source) && page.kind !== 'working-research-chapter');
const readerForChapter = chapter => chapter && pages.find(page => page.kind === 'reader-chapter' && page.path === `${chapter.path}reader/`);
const workingResearchRoutes = new Map(pages
  .filter(page => ['working-research-chapter', 'working-research-register'].includes(page.kind) && page.path.endsWith('/working/'))
  .map(page => [page.path.replace(/working\/$/, ''), page]));
const evidenceWatch = '/research/evidence-watch-2026-11-27/';
const laterEvidence = {
  '/knowledge/organisational-context/': `Examine the common meaning needed for action while retaining useful specialist differences. [Read the compatible-understanding appraisal](${evidenceWatch}#ew-03-compatible-understanding) and [Guide practice checks](/guide/work-and-knowledge/#check-that-different-views-can-work-together).`,
  '/knowledge/knowledge-and-expertise/': `Distinguish access to information, represented meaning, usable knowledge and sustained capability. [Read the knowledge appraisal](${evidenceWatch}#ew-02-useful-knowledge) and [Guide evaluation checks](/guide/work-and-knowledge/#check-what-the-representation-actually-enables).`,
  '/knowledge/coordination-and-collective-action/': `Assess which coordination function an arrangement performs and the conditions it depends on. [Read the bounded explicit/implicit coordination finding](${evidenceWatch}#ew-01-coordination-mechanisms) and [Guide practice checks](/guide/decisions-and-handoffs/#choose-coordination-that-serves-the-work).`,
  '/knowledge/outcomes-feedback-and-evaluation/': `Compare knowledge representations through their contribution to the selected work, accuracy, repair and total effort. [Read the appraisal and its limits](${evidenceWatch}#ew-02-useful-knowledge).`,
  '/knowledge/organisational-memory-reflection-and-learning/': `Record restored service, retained learning and later adaptive response separately. [Read the supplementary resilience appraisal](${evidenceWatch}#ew-05-recovery-and-learning) and [Guide follow-up questions](/guide/retain-learning/#separate-recovery-learning-and-adaptation).`,
  '/knowledge/capability-development-and-adaptation/': `Examine what persists when people or conditions change, including the coordination support on which it depends. [Read the coordination and learning update](${evidenceWatch}) and [Guide follow-up questions](/guide/retain-learning/#separate-recovery-learning-and-adaptation).`,
  '/knowledge/integrated-and-responsible-organisational-intelligence/': `The [27 November evidence watch](${evidenceWatch}) adds bounded practice qualifications. The core definition, transformations, capabilities and provisional status of Connection Quality are retained. [Read the updated connection evidence note](/research/integrated-evidence-notes/#09--quality-of-the-connections).`,
};

const learningImplementation = '/research/evidence-watch-2026-12-04/#implementation-update-11-december-2026';
const learningPractice = {
  '/knowledge/organisational-context/': 'Ask which boundary to preserve, bridge or change, and distinguish a consistent representation from current evidence and legitimate action.',
  '/knowledge/knowledge-and-expertise/': 'Examine who receives consequential practice and feedback, and test the currency and authority of the knowledge used in a case.',
  '/knowledge/decision-and-authority/': 'The connected booking rehearsal observes permission and consultation separately from technical completion, acceptance and communication.',
  '/knowledge/coordination-and-collective-action/': 'Observe the five parts of the booking handoff separately and justify which boundaries the work needs.',
  '/knowledge/execution-and-operational-reliability/': 'The proposed booking rehearsal checks the actual external state when a rule and delegated permission change.',
  '/knowledge/outcomes-feedback-and-evaluation/': 'The prediction-study example distinguishes later measurement from a genuinely subsequent outcome; the workforce pilot retains competing explanations and pending observations.',
  '/knowledge/organisational-memory-reflection-and-learning/': 'A changed-rule rehearsal separates source applicability now from correction reuse in a later unfamiliar case.',
  '/knowledge/capability-development-and-adaptation/': 'The workforce pilot now records eligibility, actual practice and feedback, progression and later judgement alongside gains, losses and unchanged opportunities.',
  '/knowledge/integrated-and-responsible-organisational-intelligence/': 'The remaining editorial refinements are linked to current practice editions; the operational-legibility candidate remains deferred.'
};

const decemberEvidenceWatch = '/research/evidence-watch-2026-12-10/';
const decemberEvidence = {
  '/knowledge/knowledge-and-expertise/': `Test whether a representation supports cases withheld from its construction, including incorrect relations, repairs and maintenance. [Read the dated appraisal](${decemberEvidenceWatch}) and [Guide practice](/guide/work-and-knowledge/).`,
  '/knowledge/decision-and-authority/': `Examine who can change a delegation and how responsibility for unfinished work and existing promises continues. [Read the revision assessment](${decemberEvidenceWatch}#oibok-implications-and-revision-status) and [Guide handback practice](/guide/decisions-and-handoffs/).`,
  '/knowledge/coordination-and-collective-action/': `Trace accepted responsibility when work is handed back, and treat information visibility and revision timing as conditions to investigate. [Read the bounded evidence](${decemberEvidenceWatch}) and [Guide practice](/guide/decisions-and-handoffs/).`,
  '/knowledge/execution-and-operational-reliability/': `Distinguish stopping future actions, resolving work already underway and repairing consequences. [Read the delegation assessment](${decemberEvidenceWatch}) and [the worked handback discussion](/blog/taking-work-back-from-ai/).`,
  '/knowledge/outcomes-feedback-and-evaluation/': `Compare complete outcomes, human corrective effort and credible alternatives under stated resource assumptions. [Read the evaluation appraisal](${decemberEvidenceWatch}) and [Guide evaluation practice](/guide/evaluate/).`,
  '/knowledge/organisational-memory-reflection-and-learning/': `Check whether a retained correction helps another person or agent on later work; a saved note or restored service alone does not establish learning. [Read the dated assessment](${decemberEvidenceWatch}) and [Guide follow-up practice](/guide/retain-learning/).`,
  '/knowledge/capability-development-and-adaptation/': `Examine the expertise, capacity and authority retained for changing a delegation and continuing the work. [Read the handback discussion](/blog/taking-work-back-from-ai/) and [Guide practice](/guide/people-and-ai/).`,
  '/knowledge/integrated-and-responsible-organisational-intelligence/': `The [10 December revision assessment](${decemberEvidenceWatch}#oibok-implications-and-revision-status) connects evidence notes 0.7 with Guide 0.7.2 applications. The studies and proposed exercises do not validate the whole OIBOK model.`,
};

function writePage(pagePath, html) {
  const filename = pagePath.endsWith('/') ? path.join(dist, pagePath, 'index.html') : path.join(dist, pagePath);
  fs.mkdirSync(path.dirname(filename), { recursive: true });
  const canonical = `${siteUrl}${pagePath}`;
  const prepared = html.replace('</head>', `  <link rel="canonical" href="${escape(canonical)}">\n  <meta property="og:url" content="${escape(canonical)}">\n</head>`);
  fs.writeFileSync(filename, prepared);
  pageRecords.push({path:pagePath,file:path.relative(dist, filename)});
}

function renderMarkdown(source) {
  source = rewritePublicationLinks(source, siteUrl, [config.origin, ...config.legacySiteUrls]);
  // Remove the historical cover headings in the rendered copy only. Source bytes stay unchanged.
  let body = source.replace(/^(?:\uFEFF)?(?:\s*# [^\n]*\n)+\s*/, '');
  // Separate adjacent fields only in the opening metadata block before its rule.
  const metadata = body.match(/^((?:\*\*[^*\r\n]+:\*\*[^\r\n]*\r?\n)+)(?=(?:[ \t]*\r?\n)* {0,3}---[ \t]*(?:\r?\n|$))/);
  if (metadata) {
    const separated = metadata[1].replace(
      /^(\*\*[^*\r\n]+:\*\*[^\r\n]*?)[ \t]*\r?\n(?=\*\*[^*\r\n]+:\*\*)/gm,
      '$1  \n',
    );
    body = separated + body.slice(metadata[1].length);
  }
  const result = spawnSync('pandoc', ['--from=gfm+footnotes-raw_html', '--to=html5', '--wrap=none', '--email-obfuscation=none'], {input:body,encoding:'utf8',maxBuffer:20*1024*1024});
  if (result.error || result.status !== 0) throw new Error(result.stderr || String(result.error));
  return normalisePublicationHtml(result.stdout)
    .replace(/<p>(<img src="([^"]*\/assets\/diagrams\/[^\"]+\.svg)"[^>]*>)<\/p>/g, (_, img, src) => `<figure class="guide-figure"><a href="${src}" aria-label="Open full-size diagram">${img}</a><figcaption>Select the diagram to open the full-size SVG. A text explanation and PDF download follow.</figcaption></figure>`)
    .replace(/<table\b([^>]*)>/g, '<div class="table-scroll" tabindex="0" role="region" aria-label="Scrollable data table"><table$1>')
    .replace(/<\/table>/g, '</table></div>')
    .replace(/\b(href|src)="\/(?!\/)([^"]*)"/g, (_, attr, value) => `${attr}="${basePath}/${value}"`);
}

function indexPage(page, html) {
  const boundaries = [...html.matchAll(/<h([23])\b[^>]*id="([^"]+)"[^>]*>([\s\S]*?)<\/h\1>/g)];
  if (!boundaries.length) {
    search.push({title:page.title,url:`${basePath}${page.path}`,text:plain(html),section:page.section});
    return;
  }
  const intro = plain(html.slice(0, boundaries[0].index));
  search.push({title:page.title,url:`${basePath}${page.path}`,text:`${page.description || ''} ${intro}`,section:page.section});
  for (let i=0;i<boundaries.length;i++) {
    const match=boundaries[i];
    const text=plain(html.slice(match.index + match[0].length, boundaries[i+1]?.index ?? html.length));
    // Section-level results let the reader arrive at the evidence, even in long chapters.
    const chunks=text.match(/.{1,5000}(?:\s|$)/g) || [text];
    for (const chunk of chunks) search.push({title:`${page.title}: ${plain(match[3])}`,url:`${basePath}${page.path}#${match[2]}`,text:chunk.trim(),section:page.section});
  }
}

for (const page of pages) {
  const source = fs.readFileSync(path.join(root, page.source), 'utf8');
  const readingCopy = normalisePublicationName(source);
  const hasReadingCopy = readingCopy !== source;
  const sourceDownload = `/downloads/source/${page.source}`;
  const readingDownload = hasReadingCopy ? `/downloads/reading/${page.source}` : sourceDownload;
  const chapterIndex = chapterPages.findIndex(chapter => chapter.source === page.source);
  let readingSource = source;
  // The downloadable worksheet keeps portable canonical links. Its web view
  // follows the selected presentation and deployment base path.
  if (['companion-worksheet', 'review-worksheet'].includes(page.kind)) {
    readingSource = readingSource.replace(/\]\(https:\/\/oibok\.org\//g, '](/');
  }
  if (page.path === '/knowledge/signals-and-attention/') {
    readingSource = readingSource.replace('## 11A. Signals and Attention Quality', `## 11A. Signals and Attention Quality

> **Editorial clarification, 25 November 2026.** OIBOK proposed the eight qualities below. Joseph et al. provide background on organisational attention. [See the source check](/knowledge/signals-and-attention/reader/#where-the-evidence-ends).`);
  }
  if (['/knowledge/integrated-and-responsible-organisational-intelligence/', '/knowledge/integrated-and-responsible-organisational-intelligence/working/'].includes(page.path)) {
    readingSource = readingSource.replace('- 429 defined terms;', '- 429 defined terms in the original chapter. **Correction, 25 November 2026.** The [final consistency record](/research/consistency-record/) confirms **432 unique terms** in the released glossary.');
  }
  if (['/knowledge/integrated-and-responsible-organisational-intelligence/', '/knowledge/integrated-and-responsible-organisational-intelligence/working/'].includes(page.path)) {
    const noteSections = {
      '001': '01--persistent-organisational-capacity',
      '003': '03--evidence-bearing-orientation',
      '004': '04--authorised-commitment',
      '005': '05--mobilisation-and-execution',
      '006': '06--consequence-and-evaluative-feedback',
      '008': '08--capability-and-coherent-adaptation',
      '010': '10--responsible-exercise',
      '009': '09--quality-of-the-connections',
      '007': '07--persistent-learning',
      '002': '02--selective-attention',
      '011': '11--ai-within-organisational-work',
    };
    readingSource = readingSource.replace(/(^### OI-IP-(00[1-9]|01[01]) [^\n]+\n\n> [^\n]+)/gm,
      (claim, passage, id) => passage + '\n\n[Read the evidence note](/research/integrated-evidence-notes/#' + noteSections[id] + ')');
  }
  if (page.kind === 'practitioner-guide' && !readingSource.includes('### Worked decision: a booking handoff')) {
    const supplement = fs.readFileSync(path.join(root, 'content/guide/booking-decision-supplement.md'), 'utf8')
      .replace(/^# Worked decision: a booking handoff/, '### Worked decision: a booking handoff');
    readingSource = readingSource.replace('## 7 Turn experience into lasting capability',
      supplement + '\n## 7 Turn experience into lasting capability');
  }
  if (page.path === '/tools/practice-review/') {
    readingSource = readingSource.replace('## Improvement and handoff worksheet', '## Improvement and handoff worksheet\n\nTo compare a returned handoff with one that worked, [open the fillable A4 two-case worksheet](/tools/two-case-review/).');
  }
  if (page.path === '/knowledge/coordination-and-collective-action/') {
    readingSource = readingSource.replace('## 1. Purpose', '## 1. Purpose\n\nFor work that keeps coming back, [try the improvement and handoff worksheet](/tools/practice-review/#improvement-and-handoff-worksheet).');
  }
  if (laterEvidence[page.path]) {
    if (!readingSource.includes('## 1. Purpose')) throw new Error(`Missing editorial-note location: ${page.path}`);
    readingSource = readingSource.replace('## 1. Purpose', `## 1. Purpose\n\n> **Editorial evidence and practice update, 28 November 2026.** ${laterEvidence[page.path]} The reading copy below retains the released claims and evidence status, with the publication name updated to OIBOK.`);
  }
  if (decemberEvidence[page.path]) {
    if (!readingSource.includes('## 1. Purpose')) throw new Error(`Missing December editorial-note location: ${page.path}`);
    readingSource = readingSource.replace('## 1. Purpose', `## 1. Purpose\n\n> **Editorial evidence and practice update, 10 December 2026.** ${decemberEvidence[page.path]} This is a dated supplement; the released chapter claims and evidence status below remain part of OIBOK 1.0.`);
  }
  if (learningPractice[page.path]) {
    readingSource = readingSource.replace('## 1. Purpose', `## 1. Purpose\n\n> **Practice implementation, 11 December 2026.** ${learningPractice[page.path]} The [dated implementation record](${learningImplementation}) links Guide 0.7.3, evidence notes 0.8 and workforce pilot 0.2 to the earlier recommendations. These are applications to evaluate; the research-release claims below remain unchanged.`);
  }

  // RI-05 records keep their issued source bytes. Their reading pages link to
  // the named historical practitioner downloads after the current Guide moves on.
  if (page.path === '/research/ri-05/') {
    readingSource = readingSource.replace('[Guide and Companion 0.7.10](/guide/)', '[Guide 0.7.10 PDF (archived)](/downloads/guide/OIBOK-Guide-Draft-0.7.10.pdf) and [Working Companion 0.7.10 PDF (archived)](/downloads/guide/OIBOK-Working-Companion-Draft-0.7.10.pdf)');
  }
  if (page.path === '/research/ri-05/publication-record/') {
    readingSource = readingSource.replace('[Draft 0.7.10](/guide/)', '[Guide 0.7.10 PDF (archived)](/downloads/guide/OIBOK-Guide-Draft-0.7.10.pdf), [Working Companion 0.7.10 PDF (archived)](/downloads/guide/OIBOK-Working-Companion-Draft-0.7.10.pdf) and [Silvergum Case Pack 0.7.10 PDF (archived)](/downloads/guide/OIBOK-Silvergum-Case-Pack-Draft-0.7.10.pdf)');
  }
  let content = renderMarkdown(readingSource);
  if (workingResearchRoutes.has(page.path)) {
    const working = workingResearchRoutes.get(page.path);
    content = `<aside class="publication-note" aria-label="Later working edition"><strong>${escape(working.research_initiative)} update, ${escape(working.version.match(/\d{1,2} [A-Za-z]+ \d{4}/)?.[0] || 'date recorded in the publication record')}.</strong> <a href="${basePath}${working.path}">Read the updated working edition</a> and its <a href="${basePath}${working.publication_record}">editorial decision record</a>. The historical release 1.0 text remains below.</aside>` + content;
  }
  if (['working-research-chapter', 'working-research-register'].includes(page.kind)) {
    content = `<aside class="publication-note" aria-label="Working research edition"><strong>${escape(page.version)}</strong><p>This dated working edition incorporates the accepted ${escape(page.research_initiative)} amendments. The <a href="${basePath}${page.publication_record}">publication record</a> identifies its scope and preserved history. Independent specialist review and field validation remain pending; this is not a complete OIBOK 1.1 research release.</p></aside>` + content;
  }
  if (['/research/ri01-manuscript/', '/research/ri01-claims/', '/research/ri01-hypotheses/', '/research/ri01-corrections/'].includes(page.path)) {
    content = `<aside class="publication-note" aria-label="Review publication status"><strong>RI-01 review 0.1, published 28 December 2026.</strong> This page preserves the original review text and its preparation-stage labels. Read the <a href="${basePath}/research/ri01-publication-record/">editorial decisions and applied working updates</a> for subsequent implementation. Independent academic peer review remains pending.</aside>` + content;
  }
  if (page.kind === 'practice-tool-update') {
    const resourceTitle = page.title.replace(/: archived [\d.]+$/, '');
    const originalArchive = `${page.path.split('/archive/')[0].replace(/\/$/, '')}/archive/0-1/`;
    content = `<aside class="publication-note" aria-label="Practice resource edition"><strong>${escape(resourceTitle)} ${escape(page.component_version)}.</strong> This versioned practice resource complements Toolkit 0.1. The <a href="${basePath}${originalArchive}">archived version 0.1</a> and earlier issued downloads retain their original content. The resource has not been independently field-validated.</aside>` + content;
  }
  if (page.path === '/guide/chapter-six-review/') {
    content = `<p class="publication-note"><strong>Historical review copy.</strong> On 28 November 2026 this draft was accepted with editorial changes for <a href="${basePath}/downloads/guide/OIBOK-Guide-Draft-0.7.pdf">Guide 0.7 Chapter 6 (archived)</a>. The text and original review downloads below preserve the 25 November draft. This decision records no independent reviewer verdict or field result.</p>` + content;
  }
  if (page.path === '/research/propositions/') {
    content = `<p><strong>Editorial evidence supplements, updated 28 November 2026.</strong> Read the <a href="${basePath}/research/working-with-ai/">Working with AI source appraisal</a>, <a href="${basePath}${evidenceWatch}">27 November evidence watch</a> and <a href="${basePath}/research/integrated-evidence-notes/">integrated proposition notes</a> for later evidence and its limits. The released register below preserves its original claims and evidence status.</p>` + content;
  }
  if (['/research/diagnostic-index/', '/research/traceability/', '/research/open-questions/', '/knowledge/glossary/'].includes(page.path)) {
    content = `<p><strong>Later evidence and practice, 28 November 2026.</strong> The <a href="${basePath}${evidenceWatch}#change-map-and-disposition">evidence-watch change map</a> records the affected concepts, chapter mappings, qualifications and open questions. The historical research record below remains part of release 1.0.</p>` + content;
  }
  if (['/research/propositions/', '/research/diagnostic-index/', '/research/traceability/', '/research/open-questions/', '/knowledge/glossary/'].includes(page.path)) {
    content = `<p><strong>Editorial evidence and practice, 10 December 2026.</strong> The <a href="${basePath}${decemberEvidenceWatch}#oibok-implications-and-revision-status">dated revision assessment</a> records the chapter and proposition mappings, refinements, limits and implementation status for evidence notes 0.7 and Guide 0.7.2. The historical research record below retains its release 1.0 status.</p>` + content;
  }
  if (['/research/propositions/', '/research/diagnostic-index/', '/research/traceability/', '/research/open-questions/', '/knowledge/glossary/'].includes(page.path)) {
    content = `<p><strong>Practice implementation, 11 December 2026.</strong> The <a href="${basePath}${learningImplementation}">dated implementation record</a> maps Guide 0.7.3, evidence notes 0.8 and workforce pilot 0.2 to the earlier recommendations. Research release 1.0 and its claims retain their status; no field result is implied.</p>` + content;
  }
  if (chapterIndex !== -1) {
    content = content.replace(/^(<p><strong>Artefact ID:[\s\S]*?<\/p>)\s*<hr\s*\/?>/, '<details class="chapter-metadata"><summary>Release component metadata</summary>$1</details>');
  }
  if (page.kind === 'practitioner-guide') {
    for (const chapter of splitGuide(content, basePath)) {
      if (routes.has(chapter.path)) throw new Error(`Duplicate Guide chapter route: ${chapter.path}`);
      routes.add(chapter.path);
      const toc = [...chapter.sourceContent.matchAll(/<h([23])\b[^>]*id="([^"]+)"[^>]*>([\s\S]*?)<\/h\1>/g)].map(m=>({level:Number(m[1]),id:m[2],text:plain(m[3])}));
      writePage(chapter.path, renderLayout({...page,path:chapter.path,title:chapter.title,description:`A chapter from the OIBOK Guide (${page.version.split(' · ')[0].toLowerCase()}).`,content:chapter.content,toc,sourcePath:page.source,basePath,siteUrl,markdown:`${siteUrl}/downloads/source/${page.source}`,assetPaths}));
    }
  }
  if (page.path === '/guide/') {
    content = content.replace(/<h2 id="what-the-guide-covers">/, guideIndex(basePath) + '<h2 id="what-the-guide-covers">');
    content = content.replace(/<h2 id="chapter-6-review-decision">/, '<span id="chapter-under-review" aria-hidden="true"></span><h2 id="chapter-6-review-decision">');
  }
  if (page.kind === 'diagram-index') {
    const gallery = `<div class="diagram-gallery">${diagrams.figures.map(d => `<a class="diagram-card" href="${basePath}/diagrams/${escape(d.slug)}/"><img src="${basePath}/assets/diagrams/${escape(d.slug)}.svg" alt="${escape(d.title)}" width="1200" height="848" loading="lazy"><span class="diagram-card-kind">${escape(d.kind)}</span><strong>${escape(d.title)}</strong><span class="diagram-card-summary">${escape(d.summary)}</span></a>`).join('')}</div>`;
    content = content.replace(/(<h2 id="browse-the-collection">[\s\S]*?<\/h2>)\s*<ul>[\s\S]*?<\/ul>/, (_, heading) => heading + gallery);
  }
  if (page.path === '/blog/') content += renderBlogIndex({posts:blogPosts,basePath});
  indexPage(page, content);
  if (['/research/propositions/', '/research/propositions/working/'].includes(page.path)) content = formatPropositionRegister(content);
  const toc = [...content.matchAll(/<h([23])\b[^>]*id="([^"]+)"[^>]*>([\s\S]*?)<\/h\1>/g)].map(m=>({level:Number(m[1]),id:m[2],text:plain(m[3])}));
  if (page.kind === 'interactive-model') content += renderModel({basePath});
  const sourceTarget = path.join(dist, sourceDownload);
  fs.mkdirSync(path.dirname(sourceTarget), {recursive:true});
  fs.copyFileSync(path.join(root,page.source),sourceTarget);
  if (hasReadingCopy) {
    const readingTarget = path.join(dist, readingDownload);
    fs.mkdirSync(path.dirname(readingTarget), {recursive:true});
    fs.writeFileSync(readingTarget, readingCopy);
  }
  if (chapterIndex !== -1) {
    const reader = readerForChapter(page);
    const readerLink = reader ? ` <a href="${basePath}${reader.path}">Read the Chapter ${chapterIndex + 1} reader draft</a>.` : '';
    content = `<aside class="publication-note" aria-label="Edition note"><strong>OIBOK 1.0 · Released working synthesis · 15 August 2026</strong><p>The <a href="${basePath}/research/release-record/">completion record</a> adopted this chapter as component 0.3.${readerLink}</p></aside>` + content;
    const previous=chapterPages[chapterIndex-1], next=chapterPages[chapterIndex+1];
    content += `<nav class="chapter-pagination" aria-label="Chapter navigation">${previous ? `<a href="${basePath}${previous.path}"><small>Previous chapter</small>${escape(previous.title)}</a>` : `<a href="${basePath}/knowledge/"><small>Explore</small>All chapters</a>`}${next ? `<a href="${basePath}${next.path}"><small>Next chapter</small>${escape(next.title)}</a>` : `<a href="${basePath}/tools/"><small>Put it into practice</small>Explore the toolkit</a>`}</nav>`;
  }
  if (page.kind === 'reader-chapter') {
    const sourceIndex = chapterPages.findIndex(chapter => page.path === `${chapter.path}reader/`);
    if (sourceIndex === -1) throw new Error(`Reader has no corresponding research chapter: ${page.path}`);
    const previousChapter = chapterPages[sourceIndex - 1], nextChapter = chapterPages[sourceIndex + 1];
    const previous = readerForChapter(previousChapter) || previousChapter;
    const next = readerForChapter(nextChapter) || nextChapter;
    content += `<nav class="chapter-pagination" aria-label="Reader chapter navigation">${previous ? `<a href="${basePath}${previous.path}"><small>Previous chapter</small>${escape(previous.title)}</a>` : `<a href="${basePath}/knowledge/#reader-editions"><small>Explore</small>Reader editions</a>`}${next ? `<a href="${basePath}${next.path}"><small>${next.kind === 'reader-chapter' ? 'Next reader chapter' : 'Next research chapter'}</small>${escape(next.title)}</a>` : `<a href="${basePath}/tools/"><small>Put it into practice</small>Explore the toolkit</a>`}</nav>`;
  }
  content += hasReadingCopy
    ? `<p class="source-download"><a href="${basePath}${readingDownload}" download>Download the current OIBOK Markdown</a> · <a href="${basePath}${sourceDownload}" download>Archived original Markdown</a></p>`
    : `<p class="source-download"><a href="${basePath}${sourceDownload}" download>Download this page’s Markdown source</a></p>`;
  const markdown = `${siteUrl}${page.path === '/for-agents/' ? '/agents/instructions.md' : readingDownload}`;
  writePage(page.path, renderLayout({...page,content,toc,sourcePath:page.source,basePath,siteUrl,markdown,assetPaths,sourceRef}));
}
writePage('/',renderLayout({title:config.title,description:config.description,content:renderHome({basePath,blogPosts}),basePath,siteUrl,assetPaths,isHome:true}));
// Retain the previous homepage for comparison without indexing it as publication content.
const previousStyles = fs.readFileSync(path.join(root, 'website/archives/homepage-previous.css'));
const previousStylesVersion = crypto.createHash('sha256').update(previousStyles).digest('hex').slice(0, 12);
const previousStylesPath = `/assets/homepage-previous.${previousStylesVersion}.css`;
fs.writeFileSync(path.join(dist, previousStylesPath), previousStyles);
const previousHome = renderPreviousLayout({title:archiveMetadata.title,description:archiveMetadata.description,content:renderPreviousHome({basePath}),basePath,siteUrl,assetPaths:{...assetPaths,'styles.css':previousStylesPath},isHome:true});
writePage('/homepage-previous/',previousHome.replace('</head>', '  <meta name="robots" content="noindex,follow">\n</head>'));
writePage('/search/',renderLayout({title:'Search OIBOK',description:'Find a concept, question, chapter or practical resource.',content:renderSearch({basePath}),basePath,siteUrl,assetPaths,section:'search'}));
writePage('/404.html',renderLayout({title:'Page not found',description:'This address does not match a page in the current website.',content:`<p>Visit the <a href="${basePath}/knowledge/">body of knowledge</a>, browse the <a href="${basePath}/tools/">practical tools</a> or <a href="${basePath}/search/">search the publication</a>.</p>`,basePath,siteUrl,assetPaths}));
fs.writeFileSync(path.join(dist,'search-index.json'),JSON.stringify(search));
fs.writeFileSync(path.join(dist,'.nojekyll'),'');
fs.writeFileSync(path.join(dist,'robots.txt'),`User-agent: *\nAllow: /\nSitemap: ${siteUrl}/sitemap.xml\n`);
const sitemap=['/',...pages.map(page=>page.path),'/search/'].map(p=>`  <url><loc>${escape(siteUrl+p)}</loc></url>`).join('\n');
fs.writeFileSync(path.join(dist,'sitemap.xml'),`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${sitemap}\n</urlset>\n`);
fs.mkdirSync(path.join(dist,'blog'),{recursive:true});
fs.writeFileSync(path.join(dist,'blog/feed.xml'),renderBlogFeed({posts:blogPosts,siteUrl}));
const agents = buildAgentResources({root,dist,pages,config,siteUrl});
fs.writeFileSync(path.join(dist,'build-info.json'),JSON.stringify({basePath,siteUrl,pages:pageRecords.length,searchEntries:search.length,sourceCommit:agents.sourceCommit,agentDocuments:agents.documents,blogPosts:blogPosts.length},null,2)+'\n');
console.log(`Built ${pageRecords.length} pages and ${search.length} search sections at ${basePath || '/'}.`);
buildBrutalistPreview({root, dist, basePath, siteUrl, pageRecords});
