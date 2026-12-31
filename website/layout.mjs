export { renderHome } from './home.mjs';
import { renderCitation } from './citation.mjs';
import { publicationCreatorLink } from './publication-credit.mjs';

const escape = (value = '') => String(value).replace(/[&<>"']/g, (character) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[character]);

const links = [
  ['guide', 'Guide', '/guide/'],
  ['practice', 'Practice', '/practice/'],
  ['evidence', 'Evidence', '/research/'],
  ['contribute', 'Contribute', '/contribute/'],
  ['about', 'About', '/about/'],
];

const arrow = '<span aria-hidden="true"><svg viewBox="0 0 20 20" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M4 16 16 4M5 4h11v11"/></svg></span>';
const repositoryUrl = 'https://github.com/IntentEffect/OIBOK';
const publicationDate = (value) => {
  const date = /^\d{4}-\d{2}-\d{2}$/.test(value) ? new Date(`${value}T12:00:00Z`) : new Date(NaN);
  return Number.isNaN(date.getTime()) ? String(value) : new Intl.DateTimeFormat('en-AU', {day:'numeric', month:'long', year:'numeric', timeZone:'UTC'}).format(date);
};
// GitHub mark from Primer Octicons. See assets/octicons-LICENSE.txt.
const githubIcon = '<svg class="github-icon" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true" focusable="false"><path d="M6.766 11.328c-2.063-.25-3.516-1.734-3.516-3.656 0-.781.281-1.625.75-2.188-.203-.515-.172-1.609.063-2.062.625-.078 1.468.25 1.968.703.594-.187 1.219-.281 1.985-.281.765 0 1.39.094 1.953.265.484-.437 1.344-.765 1.969-.687.218.422.25 1.515.046 2.047.5.593.766 1.39.766 2.203 0 1.922-1.453 3.375-3.547 3.64.531.344.89 1.094.89 1.954v1.625c0 .468.391.734.86.547C13.781 14.359 16 11.53 16 8.03 16 3.61 12.406 0 7.984 0 3.563 0 0 3.61 0 8.031a7.88 7.88 0 0 0 5.172 7.422c.422.156.828-.125.828-.547v-1.25c-.219.094-.5.156-.75.156-1.031 0-1.64-.562-2.078-1.609-.172-.422-.36-.672-.719-.719-.187-.015-.25-.093-.25-.187 0-.188.313-.328.625-.328.453 0 .844.281 1.25.86.313.452.64.655 1.031.655s.641-.14 1-.5c.266-.265.47-.5.657-.656"/></svg>';

export function renderSearch({ basePath = '' } = {}) {
  return `<section class="search-panel" data-search-root aria-label="Search the publication"><form class="site-search" role="search"><label for="search-query">Search OIBOK</label><div class="search-field"><input id="search-query" type="search" name="q" autocomplete="off" placeholder="Search a concept, question or chapter"><button class="button" type="submit">Search</button></div></form><p class="search-status" role="status" aria-live="polite">Enter a word or phrase to search the publication.</p><ol class="search-results"></ol><noscript><p>Search requires JavaScript. You can also browse the <a href="${basePath}/knowledge/">body of knowledge</a>.</p></noscript></section>`;
}

export function renderLayout({ title, description = '', content, basePath = '', section = '', toc = [], sourcePath = '', version = '', isHome = false, markdown = '', siteUrl = '', assetPaths = {}, kind = '', author = '', published = '', published_at = '', category = '', status = '', sourceRef = 'main', resource_links = [], path: pagePath = '' }) {
  const url = (path) => `${basePath}${path}`;
  const isBlogPost = kind === 'blog-post';
  const isModel = kind === 'interactive-model';
  const isDiagram = kind === 'practice-diagram' || kind === 'diagram-index';
  const isReader = kind === 'reader-chapter';
  const isPlaybook = ['practice-index', 'practice-playbook', 'practice-facilitation', 'practice-example'].includes(kind);
  const isPractice = kind === 'companion-practice' || isPlaybook;
  const isReviewWorksheet = kind === 'review-worksheet' || kind === 'practice-review-worksheet';
  const isWorksheet = kind === 'companion-worksheet' || kind === 'practice-worksheet' || isReviewWorksheet;
  const isDraft = status === 'draft-for-practitioner-review';
  const sectionKey = String(section).toLowerCase().replace(/\s+/g, '-');
  const navigationKey = kind === 'working-companion' ? 'practice' : ({knowledge:'guide', companion:'practice', tools:'practice', research:'evidence', blog:'evidence'})[sectionKey] || sectionKey;
  const sectionLabel = links.find(([key]) => key === sectionKey)?.[1] || ({methodology:'Research methodology', governance:'Governance', licensing:'Licensing', releases:'Versions and corrections', search:'Search', agents:'For agents', 'for-agents':'For agents'})[sectionKey] || section;
  const markdownPath = String(markdown);
  const markdownHref = /^https?:\/\//.test(markdownPath) || (basePath && markdownPath.startsWith(`${basePath}/`)) ? markdownPath : url(markdownPath.startsWith('/') ? markdownPath : `/${markdownPath}`);
  const llmsHref = /^https?:\/\//.test(siteUrl) ? `${siteUrl.replace(/\/+$/, '')}/llms.txt` : url('/llms.txt');
  const feedHref = /^https?:\/\//.test(siteUrl) ? `${siteUrl.replace(/\/+$/, '')}/blog/feed.xml` : url('/blog/feed.xml');
  const navigation = links.map(([key, label, path]) => `<a href="${url(path)}"${navigationKey === key ? ' aria-current="page"' : ''}>${label}</a>`).join('');
  const contents = isBlogPost || isModel || isDiagram || isWorksheet ? [] : toc.filter((item) => item.level === 2 || item.level === 3);
  const tocHtml = contents.length > 1 ? `<aside class="page-aside"><details class="contents" open><summary>On this page</summary><nav aria-label="On this page"><ol>${contents.map((item) => `<li class="toc-level-${item.level}"><a href="#${encodeURIComponent(item.id)}">${escape(item.text)}</a></li>`).join('')}</ol></nav></details></aside>` : '';
  const sourceUrl = sourcePath ? `https://github.com/IntentEffect/OIBOK/blob/${sourceRef.split('/').map(encodeURIComponent).join('/')}/${sourcePath.split('/').map(encodeURIComponent).join('/')}` : '';
  const blogMetadata = isBlogPost ? [
    author ? `<span class="blog-author">By ${escape(author)}</span>` : '',
    published ? `<time datetime="${escape(published)}">${escape(publicationDate(published))}</time>` : '',
    category ? `<span class="blog-category">${escape(category)}</span>` : '',
  ].join('') : '';
  const editorialByline = (isReader || isPractice || isWorksheet) && author ? `<span>By ${escape(author)}</span>` : '';
  const configuredActions = resource_links.map(({path, label, primary = false, download = false}) => `<a${primary ? ' class="button"' : ''} href="${escape(url(path))}"${download ? ' download' : ''}>${escape(label)}</a>`).join('');
  const resourceActions = isReader ? `<nav class="resource-actions" aria-label="Read and apply this chapter"><a href="${url('/knowledge/#reader-editions')}">All reader chapters</a>${configuredActions}</nav>` : isPractice && configuredActions ? `<nav class="resource-actions" aria-label="Activity resources">${configuredActions}</nav>` : isWorksheet ? `<div class="resource-actions"><button type="button" class="button" data-print-worksheet hidden>${isReviewWorksheet ? 'Print record' : 'Print worksheet'}</button>${configuredActions}</div>` : '';
  const kindLabel = isReader ? 'Research chapter · Reader edition' : isPlaybook ? 'Practice Library' : isPractice ? 'Companion · Practical activity' : isReviewWorksheet ? (sectionKey === 'practice' ? 'Practice Library · Blank review record' : 'Research · Blank review record') : isWorksheet ? (sectionKey === 'practice' ? 'Practice Library · Blank worksheet' : 'Companion · Blank worksheet') : '';
  const metadata = (!isBlogPost && version) || sourceUrl || blogMetadata ? `<div class="page-meta${isBlogPost ? ' blog-post-meta' : ''}">${blogMetadata}${editorialByline}${!isBlogPost && version ? `<span>${escape(version)}</span>` : ''}${sourceUrl ? `<a href="${escape(sourceUrl)}">View source ${arrow}</a>` : ''}</div>` : '';
  const breadcrumb = isBlogPost ? `<a href="${url('/')}">OIBOK</a><span aria-hidden="true">/</span><a href="${url('/blog/')}">Blog</a><span aria-hidden="true">/</span><span aria-current="page">Article</span>` : `<a href="${url('/')}">OIBOK</a><span aria-hidden="true">/</span><span>${escape(sectionLabel || 'Publication')}</span>`;
  const blogFooter = isBlogPost ? `<nav class="blog-post-footer" aria-label="More from OIBOK"><a class="blog-all-link" href="${url('/blog/')}">All articles</a><div><a href="${url('/methodology/')}">Research methodology</a><a href="${url('/licensing/')}">Licensing and attribution</a></div></nav>` : '';
  const searchPanel = sectionKey === 'search' && !String(content).includes('data-search-root') ? renderSearch({ basePath }) : '';
  const draftNote = isDraft && (isReader || isPractice) ? `<aside class="publication-note draft-note" aria-label="Draft publication status"><strong>DRAFT · For practitioner review</strong><p>Based on OIBOK 1.0. Independent review and field validation are pending. <a href="${url('/research/')}">Evidence and limitations</a> · <a href="${url('/contribute/')}">Give feedback</a>.</p></aside>` : isDraft ? `<aside class="publication-note draft-note" aria-label="Draft publication status"><strong>DRAFT · For practitioner review</strong><p>This resource is an evolving draft based on OIBOK 1.0. External practitioner review and field validation remain pending. <a href="${url('/contribute/')}">Feedback and corrections are welcome</a>, or email <a href="mailto:info@oibok.org">info@oibok.org</a> with the resource name and version.</p></aside>` : '';
  const citation = renderCitation({title, version, author, published, pagePath, siteUrl, sourcePath});
  return `<!doctype html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="${escape(description || 'An open body of knowledge and practical toolkit for organisational intelligence.')}"/>
  <meta name="theme-color" content="#f6f5f0">
  <meta property="og:type" content="${isBlogPost ? 'article' : 'website'}">
  <meta property="og:title" content="${escape(title)} | OIBOK">
  <meta property="og:description" content="${escape(description)}">
  <meta property="og:image" content="${escape(siteUrl)}/assets/social-preview.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="OIBOK. Understand the situation. Act together. Learn and improve.">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="${escape(siteUrl)}/assets/social-preview.png">
  <link rel="icon" href="${url('/assets/favicon.svg')}" type="image/svg+xml">
  <link rel="icon" href="${url('/assets/favicon-32.png')}" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="${url('/assets/apple-touch-icon.png')}" sizes="180x180">
  ${isBlogPost && author ? `<meta name="author" content="${escape(author)}">` : ''}
  ${isBlogPost && published_at ? `<meta property="article:published_time" content="${escape(published_at)}">` : ''}
  ${isBlogPost && category ? `<meta property="article:section" content="${escape(category)}">` : ''}
  <title>${escape(title)} | OIBOK</title>
  ${markdown ? `<link rel="alternate" type="text/markdown" href="${escape(markdownHref)}" title="Markdown source">` : ''}
  <link rel="describedby" type="text/plain" href="${escape(llmsHref)}" title="OIBOK guide for AI agents">
  <link rel="alternate" type="application/rss+xml" href="${escape(feedHref)}" title="OIBOK Blog">
  <link rel="stylesheet" href="${url(assetPaths['styles.css'] || '/assets/styles.css')}">
  <link rel="stylesheet" href="${url(assetPaths['editorial.css'] || '/assets/editorial.css')}">
  <script src="${url(assetPaths['client.js'] || '/assets/client.js')}" defer></script>
  ${isModel ? `<link rel="stylesheet" href="${url(assetPaths['model.css'] || '/assets/model.css')}"><script src="${url(assetPaths['model.js'] || '/assets/model.js')}" defer></script>` : ''}
</head>
<body data-base-path="${escape(basePath)}" class="${isHome ? 'home' : 'reading-page'}${isBlogPost ? ' blog-post-page' : sectionKey === 'blog' ? ' blog-index-page' : ''}${isModel ? ' model-page' : ''}${isDiagram ? ' diagram-page' : ''}${isReader ? ' reader-page' : ''}${isPractice ? ' companion-practice-page' : ''}${isWorksheet ? ' worksheet-page' : ''}">
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="${url('/')}" aria-label="OIBOK home">OIBOK<span class="brand-dot" aria-hidden="true">.</span></a>
      <button class="menu-toggle" aria-controls="primary-navigation" aria-expanded="false" type="button">Menu <span aria-hidden="true">+</span></button>
      <nav id="primary-navigation" class="primary-navigation" aria-label="Main navigation">${navigation}<a class="search-link" href="${url('/search/')}"${sectionKey === 'search' ? ' aria-current="page"' : ''}><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="10.8" cy="10.8" r="6.5"></circle><path d="m16 16 4.5 4.5"></path></svg><span>Search</span></a>${isHome ? '' : `<a class="github-link" href="${repositoryUrl}" aria-label="OIBOK repository on GitHub" title="OIBOK repository on GitHub">${githubIcon}<span class="github-label">GitHub</span></a>`}</nav>
    </div>
  </header>
  <main id="main" class="main-content" tabindex="-1">
    ${isHome ? content : `<div class="page-header"><nav class="breadcrumb" aria-label="Breadcrumb">${breadcrumb}</nav>${kindLabel ? `<p class="page-kind-label">${kindLabel}</p>` : ''}<h1>${escape(title)}</h1>${description ? `<p class="page-introduction">${escape(description)}</p>` : ''}${metadata}${resourceActions}</div><div class="reading-layout${tocHtml ? ' has-toc' : ''}">${tocHtml}<article class="prose">${draftNote}${searchPanel}${content}${blogFooter}${citation}</article></div>`}
  </main>
  <footer class="site-footer">
    <div class="footer-top"><div><a class="brand footer-brand" href="${url('/')}">OIBOK<span class="brand-dot" aria-hidden="true">.</span></a><p class="footer-title">Organisation Intelligence<br>Body of Knowledge<br><a href="mailto:info@oibok.org">info@oibok.org</a></p></div><nav aria-label="Publication information"><a href="${url('/about/')}">About OIBOK</a><a href="${url('/knowledge/')}">Research chapters</a><a href="${url('/practice/')}">Practice Library</a><a href="${url('/companion/')}">Companion activities</a><a href="${url('/tools/')}">Tools and downloads</a><a href="${url('/blog/')}">Blog</a><a href="${url('/methodology/#how-ai-was-used-to-develop-oibok')}">Research methods and AI use</a><a href="${url('/governance/')}">Governance</a><a href="${url('/releases/')}">Versions and corrections</a><a href="${url('/licensing/')}">Licensing and attribution</a><a href="${url('/for-agents/')}">For agents</a>${isHome ? '' : `<a class="github-link footer-github-link" href="${repositoryUrl}">${githubIcon}<span>GitHub</span> ${arrow}</a>`}</nav></div>
    <div class="footer-bottom">
      <div class="community-credit"><p>Created by ${publicationCreatorLink}. <a href="${url('/contribute/')}">Contributions welcome.</a></p></div>
      <div class="licence-credit"><a class="licence-badge" rel="license" href="https://creativecommons.org/licenses/by-sa/4.0/" title="Creative Commons Attribution-ShareAlike 4.0 International"><img src="${url('/assets/cc-by-sa.svg')}" alt="Creative Commons Attribution-ShareAlike 4.0" width="88" height="31"></a></div>
      <p class="licence-scope">Publication content. <a href="${url('/licensing/')}">See licence scope and exceptions.</a></p>
    </div>
  </footer>
</body>
</html>`;
}
