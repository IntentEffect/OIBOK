import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { guideVersion } from './guide-edition.mjs';
import { guideChapters } from './guide-chapters.mjs';
import { prepareBlogPosts } from './blog.mjs';
import { rewritePublicationLinks } from './agents.mjs';
import { normalisePublicationName, normalisePublicationHtml } from './publication-name.mjs';
import { renderModelReference, modelMetadata } from './model.mjs';
import { publicationCreator, publicationCreatorCredit } from './publication-credit.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const dist=path.join(root,'dist');
const info=JSON.parse(fs.readFileSync(path.join(dist,'build-info.json'),'utf8'));
const config=JSON.parse(fs.readFileSync(path.join(root,'website/config.json'),'utf8'));
const base=info.basePath;
const errors=[];
if(new URL(info.siteUrl).pathname.replace(/\/+$/,'')!==base)errors.push('Publication URL does not match its deployment base path');
const all=[];
function walk(dir){for(const item of fs.readdirSync(dir,{withFileTypes:true})){const name=path.join(dir,item.name);if(item.isDirectory())walk(name);else all.push(name);}}
walk(dist);
const htmlFiles=all.filter(file=>file.endsWith('.html'));
const previewPrefix='/brutalist';
const previewBase=base+previewPrefix;
const relativeHtmlPath=file=>path.relative(dist,file).split(path.sep).join('/');
const htmlRoute=relative=>relative==='index.html'?'/':relative.endsWith('/index.html')?`/${relative.slice(0,-10)}`:`/${relative}`;
const standardRoute=route=>route.startsWith(previewPrefix+'/')?route.slice(previewPrefix.length):route;
const previewFiles=htmlFiles.filter(file=>relativeHtmlPath(file).startsWith('brutalist/'));
const standardFiles=htmlFiles.filter(file=>!relativeHtmlPath(file).startsWith('brutalist/'));
const mirroredFiles=standardFiles.filter(file=>!['homepage-previous/index.html','404.html'].includes(relativeHtmlPath(file)));
const mirroredRoutes=new Set(mirroredFiles.map(file=>htmlRoute(relativeHtmlPath(file))));
const ids=new Map();
for(const file of htmlFiles){
 const html=fs.readFileSync(file,'utf8');
 const found=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
 if(new Set(found).size!==found.length)errors.push(`${path.relative(dist,file)}: duplicate HTML IDs`);
 ids.set(file,new Set(found));
 if((html.match(/<h1\b/g)||[]).length!==1)errors.push(`${path.relative(dist,file)}: expected one page h1`);
 if(!html.includes('lang="en-AU"'))errors.push(`${file}: missing page language`);
 const communityCredit=html.match(/<div class="community-credit">([\s\S]*?)<\/div>/)?.[1] || '';
 const archivedHome=file===path.join(dist,'homepage-previous','index.html');
 // Apply the 10 December creator-credit decision; retain the archived homepage.
 const expectedCredit=archivedHome?'Developed by the OIBOK community.':publicationCreatorCredit;
 const creditText=communityCredit.replace(/<[^>]*>/g,'').replace(/\s+/g,' ').trim();
 if(!creditText.includes(expectedCredit))errors.push(`${file}: missing publication attribution`);
 if(!archivedHome){
  const creatorLinks=[...html.matchAll(/<a\b([^>]*?)>([\s\S]*?)<\/a>/g)].filter(([,attributes])=>attributes.match(/\bhref="([^"]+)"/)?.[1]?.replaceAll('&amp;','&')===publicationCreator.url);
  if(!creatorLinks.some(([link])=>communityCredit.includes(link)))errors.push(`${file}: footer creator name must link to the LinkedIn profile`);
  for(const [,attributes,label] of creatorLinks){
   const rel=(attributes.match(/\brel="([^"]+)"/)?.[1]||'').split(/\s+/);
   if(!/\btarget="_blank"/.test(attributes)||!rel.includes('noopener')||!rel.includes('noreferrer')||label.replace(/<[^>]*>/g,'').trim()!==publicationCreator.name)errors.push(`${file}: creator link must name Clayton Read and open safely in a new tab`);
  }
 }
 const footer=html.match(/<footer class="site-footer">([\s\S]*?)<\/footer>/)?.[1] || '';
 const founderBranding=/\bfounded\b|Intent\s*(?:&amp;|&)\s*Effect|intent-effect-mark\.svg|ie-brand/i;
 if(founderBranding.test(footer))errors.push(`${file}: founder branding is excluded from the shared footer`);
 if(/sandbox:|oai-library:|chatgpt\.com\/api\/library|turn\d+(?:search|view)\d/.test(html))errors.push(`${file}: internal-only source reference`);
 if(rewritePublicationLinks(html,info.siteUrl,config.legacySiteUrls)!==html)errors.push(`${file}: historical publication URL remains in rendered content`);
 if(normalisePublicationHtml(html)!==html)errors.push(`${file}: publication name is inconsistent in visible text`);
 const relative=relativeHtmlPath(file);
 const route=htmlRoute(relative);
 // The alternate presentation refers to the same publication, not a new edition.
 const canonicalRoute=relative.startsWith('brutalist/')?standardRoute(route):route;
 if(canonicalRoute==='/' && founderBranding.test(html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1] || ''))errors.push(`${relative}: founder branding is excluded from the homepage`);
 if(html.match(/<link rel="canonical" href="([^"]+)"/)?.[1]!==info.siteUrl+canonicalRoute)errors.push(`${relative}: incorrect canonical URL`);
 if(!archivedHome){
  if(!html.includes(`content="${info.siteUrl}/assets/social-preview.png"`) || !html.includes('name="twitter:card" content="summary_large_image"'))errors.push(`${relative}: missing sharing image metadata`);
  if(!html.includes('rel="icon"') || !html.includes('/assets/favicon.svg'))errors.push(`${relative}: missing browser icon`);
 }
 const citation=html.match(/<textarea id="page-citation-text"[^>]*>([\s\S]*?)<\/textarea>/)?.[1];
 if(citation && !citation.includes(info.siteUrl+canonicalRoute))errors.push(`${relative}: citation points to the wrong publication page`);
}
const sharingImage=fs.readFileSync(path.join(dist,'assets/social-preview.png'));
if(sharingImage.subarray(1,4).toString()!=='PNG' || sharingImage.readUInt32BE(16)!==1200 || sharingImage.readUInt32BE(20)!==630)errors.push('Sharing image: expected a 1200x630 PNG');
if(!fs.readFileSync(path.join(root,'CITATION.cff')).equals(fs.readFileSync(path.join(dist,'CITATION.cff'))))errors.push('Citation metadata: published file differs from source');
let checked=0;
function checkLink(file,ref){
 if(/^(?:mailto:|tel:|data:)/i.test(ref))return;
 if(/^(?:https?:|\/\/)/i.test(ref)){
  try{if(new URL(ref,info.siteUrl).origin!==new URL(info.siteUrl).origin)return;}
  catch{errors.push(`${file}: malformed absolute link ${ref}`);return;}
 }
 if(/^(?:javascript|vbscript):/i.test(ref)){errors.push(`${file}: unsafe link`);return;}
 const rel=path.relative(dist,file).split(path.sep).join('/');
 let url;
 try{url=new URL(ref.replace(/&amp;/g,'&'),`https://local.invalid${base}/${rel}`);}catch{errors.push(`${rel}: malformed link ${ref}`);return;}
 let pathname;
 try{pathname=decodeURIComponent(url.pathname);}catch{errors.push(`${rel}: invalid URL encoding ${ref}`);return;}
 if(base && !(pathname===base || pathname.startsWith(base+'/'))){errors.push(`${rel}: link escapes project path ${ref}`);return;}
 pathname=pathname.slice(base.length);
 let target=path.join(dist,pathname);
 if(pathname.endsWith('/'))target=path.join(target,'index.html');
 if(!fs.existsSync(target)){errors.push(`${rel}: missing ${ref}`);return;}
 if(url.hash && ids.has(target)){
  const anchor=decodeURIComponent(url.hash.slice(1));
  if(!ids.get(target).has(anchor))errors.push(`${rel}: missing anchor ${ref}`);
 }
 checked++;
}
for(const file of htmlFiles){const html=fs.readFileSync(file,'utf8');for(const match of html.matchAll(/\b(?:href|src)="([^"]+)"/g))checkLink(file,match[1]);}
const currentGuideRoutes = new Map([
  ['/guide/', 'Guide'],
  ['/guide/read/', 'Guide'],
  ['/guide/companion/', 'Working Companion'],
  ['/guide/silvergum/', 'Silvergum Case Pack'],
]);
const hubDownloads = new Map([
  ['guide/index.html', new Set()],
  ['brutalist/guide/index.html', new Set()],
]);
const publicationOrigin = new URL(info.siteUrl).origin;
for (const file of htmlFiles) {
  const page = relativeHtmlPath(file);
  const publicationPage = page.startsWith('brutalist/') ? page.slice('brutalist/'.length) : page;
  const html = fs.readFileSync(file, 'utf8');
  for (const [, href, body] of html.matchAll(/<a\b[^>]*?\bhref="([^"]+)"[^>]*>([\s\S]*?)<\/a>/g)) {
    const url = new URL(href, info.siteUrl + '/' + page);
    if (url.origin !== publicationOrigin || !url.pathname.startsWith(base + '/')) continue;
    const route = standardRoute(url.pathname.slice(base.length));
    const download = route.match(/^\/downloads\/guide\/OIBOK-(Guide|Working-Companion|Silvergum-Case-Pack)-Draft-([\d.]+)\.(pdf|docx|md)$/);
    const book = download ? download[1].replaceAll('-', ' ') : currentGuideRoutes.get(route);
    const label = body.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
    const namedVersion = label.match(/\b\d+\.\d+(?:\.\d+)*\b/)?.[0];
    if (!book) {
      if (namedVersion && /\b(?:OIBOK Guide|Working Companion)\b/i.test(label) && !href.startsWith('#'))
        errors.push(`${page}: "${label}" links outside the practitioner editions: ${href}`);
      continue;
    }
    const targetVersion = download ? download[2] : guideVersion;
    if (namedVersion && namedVersion !== targetVersion)
      errors.push(`${page}: Guide edition in "${label}" does not match ${href}`);
    if ((/\bWorking Companion\b/i.test(label) && book === 'Guide') || (/\bOIBOK Guide\b/i.test(label) && book === 'Working Companion'))
      errors.push(`${page}: publication name in "${label}" does not match ${href}`);
    if (!download) continue;
    if (download[2] !== guideVersion && (namedVersion !== download[2] || !(publicationPage === 'releases/index.html' || /\barchived\b/i.test(label))))
      errors.push(`${page}: previous edition needs an explicit archive reference for ${href}`);
    if (publicationPage === 'guide/index.html') {
      const format = {pdf: 'PDF', docx: 'Word', md: 'Markdown'}[download[3]];
      if (namedVersion !== guideVersion || !label.toLowerCase().includes(book.toLowerCase()) || !label.includes(format))
        errors.push(`${page}: download label must identify ${book}, draft ${guideVersion} and ${format}`);
      hubDownloads.get(page)?.add(download[1] + '.' + download[3]);
    }
  }
}
for (const [hub, downloads] of hubDownloads) {
  for (const book of ['Guide', 'Working-Companion', 'Silvergum-Case-Pack']) {
    for (const format of ['pdf', 'docx', 'md']) {
      if (!downloads.has(book + '.' + format)) errors.push(`${hub}: missing ${book} ${format} download`);
    }
  }
}

const manifest=JSON.parse(fs.readFileSync(path.join(root,'sources/import-checksums.json'),'utf8'));
for(const source of manifest.files){const data=fs.readFileSync(path.join(root,source.path));if(data.length!==source.bytes || crypto.createHash('sha256').update(data).digest('hex')!==source.sha256)errors.push(`Imported source changed: ${source.path}`);}
const search=JSON.parse(fs.readFileSync(path.join(dist,'search-index.json'),'utf8'));
for(const result of search){
 if(!result.title || typeof result.text!=='string' || !result.url)errors.push('Invalid search entry');
 else{
  checkLink(path.join(dist,'index.html'),result.url);
  if(normalisePublicationName(result.title)!==result.title || normalisePublicationName(result.text)!==result.text)errors.push(`Search: inconsistent publication name in ${result.url}`);
 }
}

// The alternate presentation must cover the actual publication and preserve its prose.
const expectedPreviewPaths=new Set(mirroredFiles.map(file=>'brutalist/'+relativeHtmlPath(file)));
const actualPreviewPaths=new Set(previewFiles.map(relativeHtmlPath));
for(const relative of expectedPreviewPaths)if(!actualPreviewPaths.has(relative))errors.push(`Brutalist preview: missing ${relative}`);
for(const relative of actualPreviewPaths)if(!expectedPreviewPaths.has(relative))errors.push(`Brutalist preview: unexpected page ${relative}`);
if(!previewFiles.length)errors.push('Brutalist preview: no alternate pages were generated');
const attribute=(tag,name)=>tag?.match(new RegExp(`\\b${name}="([^"]*)"`))?.[1];
const tagWith=(html,name,key,value)=>[...html.matchAll(new RegExp(`<${name}\\b[^>]*>`,'g'))].map(match=>match[0]).find(tag=>attribute(tag,key)===value);
const previewStyles=new Set();
for(const file of previewFiles){
 const relative=relativeHtmlPath(file);
 const html=fs.readFileSync(file,'utf8');
 const body=html.match(/<body\b[^>]*>/)?.[0];
 if(!attribute(body,'class')?.split(/\s+/).includes('brutalist-preview'))errors.push(`${relative}: missing scoped brutalist body class`);
 if(attribute(body,'data-base-path')!==previewBase)errors.push(`${relative}: incorrect alternate navigation base path`);
 const robots=attribute(tagWith(html,'meta','name','robots'),'content')?.split(',').map(value=>value.trim().toLowerCase());
 if(!robots?.includes('noindex') || !robots.includes('follow'))errors.push(`${relative}: alternate presentation must be noindex,follow`);
 const ogUrl=attribute(tagWith(html,'meta','property','og:url'),'content');
 if(ogUrl!==info.siteUrl+htmlRoute(relative))errors.push(`${relative}: incorrect alternate sharing URL`);
 const styles=[...html.matchAll(/<link\b[^>]*>/g)].map(match=>match[0]).filter(tag=>attribute(tag,'rel')==='stylesheet').map(tag=>attribute(tag,'href')).filter(href=>href?.startsWith(previewBase+'/assets/brutalist.'));
 if(styles.length!==1 || !/\/brutalist\.[a-f0-9]{12}\.css$/.test(styles[0]))errors.push(`${relative}: missing versioned brutalist stylesheet`);
 else previewStyles.add(styles[0]);
 const model=tagWith(html,'div','id','oibok-detailed-model');
 if(model && attribute(model,'data-base-path')!==previewBase)errors.push(`${relative}: model links do not use the alternate presentation`);
}
for(const file of standardFiles){
 const html=fs.readFileSync(file,'utf8');
 const body=html.match(/<body\b[^>]*>/)?.[0];
 if(attribute(body,'class')?.split(/\s+/).includes('brutalist-preview') || html.includes(`${previewBase}/assets/brutalist.`))errors.push(`${relativeHtmlPath(file)}: alternate styling leaked into the standard publication`);
}
if(previewStyles.size!==1)errors.push('Brutalist preview: pages must share one versioned stylesheet');
for(const href of previewStyles){
 const file=path.join(dist,href.slice(base.length));
 if(!fs.existsSync(file))continue; // The general link check reports a missing asset.
 const css=fs.readFileSync(file);
 const version=crypto.createHash('sha256').update(css).digest('hex').slice(0,12);
 if(!href.endsWith(`/brutalist.${version}.css`))errors.push('Brutalist preview: stylesheet filename does not match its contents');
 if(!css.toString('utf8').includes('.brutalist-preview'))errors.push('Brutalist preview: stylesheet lacks the scoped presentation selector');
}
function articleMarkup(html){
 const opening=html.match(/<article\b[^>]*\bclass="[^"]*\bprose\b[^"]*"[^>]*>/);
 if(!opening)return null;
 const tags=html.slice(opening.index).matchAll(/<\/?article\b[^>]*>/g);
 let depth=0;
 for(const tag of tags){
  depth+=tag[0].startsWith('</')?-1:1;
  if(depth===0)return html.slice(opening.index,opening.index+tag.index+tag[0].length);
 }
 return null;
}
function standardArticleReferences(markup){
 return markup.replace(/\b(href|src|data-base-path)="([^"]*)"/g,(match,name,value)=>{
  if(name==='data-base-path')return value===previewBase?`${name}="${base}"`:match;
  for(const prefix of [previewBase,publicationOrigin+previewBase,'//'+new URL(info.siteUrl).host+previewBase]){
   if(!value.startsWith(prefix+'/'))continue;
   const rest=value.slice(prefix.length);
   if(mirroredRoutes.has(rest.split(/[?#]/)[0]))return `${name}="${prefix.slice(0,-previewPrefix.length)}${rest}"`;
  }
  return match;
 });
}
for(const file of mirroredFiles){
 const relative=relativeHtmlPath(file);
 if(relative==='index.html')continue; // The homepage is the only presentation-specific composition.
 const alternate=path.join(dist,'brutalist',relative);
 if(!fs.existsSync(alternate))continue;
 const original=articleMarkup(fs.readFileSync(file,'utf8'));
 const rendered=articleMarkup(fs.readFileSync(alternate,'utf8'));
 if(!original || !rendered || original!==standardArticleReferences(rendered))errors.push(`${relative}: alternate article differs from the publication beyond route references`);
}
const previewSearchPath=path.join(dist,'brutalist/search-index.json');
if(!fs.existsSync(previewSearchPath))errors.push('Brutalist preview: missing alternate search index');
else{
 let previewSearch;
 try{previewSearch=JSON.parse(fs.readFileSync(previewSearchPath,'utf8'));}
 catch{errors.push('Brutalist preview: malformed alternate search index');}
 if(!Array.isArray(previewSearch))errors.push('Brutalist preview: alternate search index must be an array');
 else{
  if(previewSearch.length!==search.length)errors.push('Brutalist preview: search coverage differs from the publication');
  for(let index=0;index<previewSearch.length;index++){
   const actual=previewSearch[index],source=search[index];
   if(!actual || typeof actual!=='object'){errors.push(`Brutalist preview: invalid search entry ${index+1}`);continue;}
   if(!source)continue;
   const expectedUrl=previewBase+source.url.slice(base.length);
   const expected={...source,url:expectedUrl};
   if(Object.keys(actual).length!==Object.keys(expected).length || Object.entries(expected).some(([key,value])=>actual[key]!==value))errors.push(`Brutalist preview: search entry ${index+1} changed beyond its destination`);
   if(typeof actual.url!=='string' || !actual.url.startsWith(previewBase+'/'))errors.push(`Brutalist preview: search entry ${index+1} leaves the alternate presentation`);
   else checkLink(path.join(dist,'brutalist/index.html'),actual.url);
  }
 }
}

// Check the independently consumable agent sources, not just their HTML links.
const cataloguePath=path.join(dist,'agents/manifest.json');
const catalogue=JSON.parse(fs.readFileSync(cataloguePath,'utf8'));
const expectedPages=['website/imported-pages.json','website/policy-pages.json','website/extra-pages.json','website/blog-posts.json'].flatMap(file=>JSON.parse(fs.readFileSync(path.join(root,file),'utf8')));
const expectedSources=new Set(expectedPages.map(page=>page.source));

// Every source chapter and stable ID must remain available in the formatted register.
const registerPage = expectedPages.find(page => page.path === '/research/propositions/');
const registerSource = fs.readFileSync(path.join(root, registerPage.source), 'utf8');
const registerHtml = fs.readFileSync(path.join(dist, registerPage.path, 'index.html'), 'utf8');
const sourceIds = [...registerSource.matchAll(/^\| (OI-PROP-[A-Z]+-\d+) \|/gm)].map(match => match[1]);
const renderedIds = [...registerHtml.matchAll(/class="proposition-id" id="([^"]+)"/g)].map(match => match[1]);
const chapters = [...registerSource.matchAll(/^### 8\.\d+ /gm)];
if (!sourceIds.length || sourceIds.join('|') !== renderedIds.join('|') ||
    (registerHtml.match(/<table class="proposition-register"/g) || []).length !== chapters.length)
  errors.push('Proposition register: chapter tables or ordered proposition IDs differ from the source');

for (const [route, book] of currentGuideRoutes) {
  const record = expectedPages.find(page => page.path === route);
  const stem = book.toLowerCase().replaceAll(' ', '-');
  const source = route === '/guide/' ? 'content/guide/index.md' : `content/guide/${stem}-draft-${guideVersion}.md`;
  if (record?.source !== source || record?.component_version !== guideVersion || !record.title.includes(`(draft ${guideVersion})`))
    errors.push(`Guide catalogue: expected draft ${guideVersion} from ${source} at ${route}`);
}
const documentIds=new Set();
const documentSources=new Set();
// Working editions must remain distinct from the preserved release and toolkit.
const workingResearchPages = expectedPages.filter(page => ['working-research-chapter', 'working-research-register'].includes(page.kind));
for (const page of workingResearchPages) {
 const doc = catalogue.documents.find(item => item.repository_path === page.source);
 if (!doc || doc.kind !== page.kind || doc.status !== 'working-research-edition' || doc.publication_edition !== null || doc.toolkit_version !== null || doc.based_on_research_edition !== '1.0' || doc.component_version !== page.component_version || !doc.id.endsWith(`-working-${page.component_version}`))
  errors.push(`Working research: incorrect edition boundary at ${page.path}`);
 const html = fs.readFileSync(path.join(dist, page.path, 'index.html'), 'utf8');
 if (!html.includes('aria-label="Working research edition"') || html.includes('<strong>OIBOK 1.0 · Released working synthesis'))
  errors.push(`Working research: incorrect visible release label at ${page.path}`);
}
for (const route of ['/tools/outcome-and-learning/', '/tools/ai-opportunity-and-work-design/']) {
 const update = catalogue.documents.find(doc => doc.html_url === info.siteUrl + route);
 const page = expectedPages.find(page => page.path === route);
 if (!update || update.kind !== 'practice-tool-update' || update.component_version !== page?.component_version || update.repository_path !== page?.source || update.toolkit_version !== null || update.based_on_toolkit_edition !== '0.1')
  errors.push(`Practice tool: update must not masquerade as a complete toolkit edition at ${route}`);
 const html = fs.readFileSync(path.join(dist, route, 'index.html'), 'utf8');
 if (!html.includes(`<strong>${page.title} ${page.component_version}.</strong>`) || !html.includes(`${base}${route}archive/0-1/`))
  errors.push(`Practice tool: edition notice must name this resource and link its original archive at ${route}`);
}
const workingRegisterPage = expectedPages.find(page => page.path === '/research/propositions/working/');
const workingRegisterText = fs.readFileSync(path.join(root, workingRegisterPage.source), 'utf8');
const workingSourceRows = [...workingRegisterText.matchAll(/^\| OI-PROP-[A-Z]+-\d+ \|[^\n]+/gm)].map(match => match[0]);
const releaseSourceRows = [...registerSource.matchAll(/^\| OI-PROP-[A-Z]+-\d+ \|[^\n]+/gm)].map(match => match[0]);
if (workingSourceRows.length !== 182 || workingSourceRows.join('\n') !== releaseSourceRows.join('\n'))
 errors.push('Working proposition register: original 182 source rows changed');
function localSource(url){
 let parsed;
 try{parsed=new URL(url);}catch{errors.push(`Agent catalogue: invalid absolute URL ${url}`);return null;}
 const canonical=new URL(info.siteUrl);
 if(parsed.origin!==canonical.origin || (base && !parsed.pathname.startsWith(base+'/'))){errors.push(`Agent catalogue: URL outside publication ${url}`);return null;}
 checkLink(cataloguePath,url);
 let name=path.join(dist,decodeURIComponent(parsed.pathname.slice(base.length)));
 if(parsed.pathname.endsWith('/'))name=path.join(name,'index.html');
 return fs.existsSync(name)?name:null;
}
if(catalogue.site_url!==info.siteUrl || catalogue.schema_version!=='1.0')errors.push('Agent catalogue: invalid site or schema version');
if(catalogue.attribution!==publicationCreatorCredit || catalogue.creator?.name!==publicationCreator.name || catalogue.creator?.url!==publicationCreator.url)errors.push('Agent catalogue: creator credit differs from the current publication');
if(catalogue.source_commit!==info.sourceCommit)errors.push('Agent catalogue: build and source commits differ');
if(catalogue.source_commit!==null && !/^[a-f0-9]{40}$/i.test(catalogue.source_commit))errors.push('Agent catalogue: invalid source commit');
if(process.env.GITHUB_ACTIONS==='true' && catalogue.source_commit!==process.env.GITHUB_SHA)errors.push('Agent catalogue: missing or incorrect deployment commit');
if(catalogue.research_release.version!=='1.0' || catalogue.toolkit_release.version!=='0.1')errors.push('Agent catalogue: research and toolkit editions are incorrect');
for(const doc of catalogue.documents){
 if(!doc.id || documentIds.has(doc.id))errors.push(`Agent catalogue: missing or duplicate document ID ${doc.id}`);
 documentIds.add(doc.id);
 if(!expectedSources.has(doc.repository_path) || documentSources.has(doc.repository_path))errors.push(`Agent catalogue: unexpected or repeated source ${doc.repository_path}`);
 documentSources.add(doc.repository_path);
 localSource(doc.html_url);
 const markdown=localSource(doc.markdown_url);
 const original=path.join(root,doc.repository_path);
 if(markdown && fs.existsSync(original)){
  const bytes=fs.readFileSync(markdown);
  const source=fs.readFileSync(original);
  const isGuide=doc.repository_path===expectedPages.find(page=>page.path==='/for-agents/')?.source;
  const reading=Buffer.from(normalisePublicationName(source.toString('utf8')));
  const renamed=!reading.equals(source);
  const linked=isGuide?rewritePublicationLinks(source.toString('utf8'),info.siteUrl,config.legacySiteUrls):source.toString('utf8');
  const expected=isGuide?Buffer.from(normalisePublicationName(linked)):reading;
  const expectedUrl=`${info.siteUrl}${isGuide?'/agents/instructions.md':`/downloads/${renamed?'reading':'source'}/${doc.repository_path}`}`;
  if(doc.markdown_url!==expectedUrl)errors.push(`Agent catalogue: incorrect reading URL for ${doc.id}`);
  if(!bytes.equals(expected) || bytes.length!==doc.bytes || crypto.createHash('sha256').update(bytes).digest('hex')!==doc.sha256)errors.push(`Agent catalogue: served bytes or hash mismatch for ${doc.id}`);
  if(normalisePublicationName(bytes.toString('utf8'))!==bytes.toString('utf8'))errors.push(`Agent catalogue: inconsistent publication name in ${doc.id}`);
  const originalUrl=`${info.siteUrl}/downloads/source/${doc.repository_path}`;
  const originalCopy=localSource(originalUrl);
  if(!originalCopy || !fs.readFileSync(originalCopy).equals(source))errors.push(`Original Markdown download changed: ${doc.id}`);
  if(isGuide || renamed){
   const transforms=[];
   if(isGuide && linked!==source.toString('utf8'))transforms.push('canonical-publication-links');
   if(renamed)transforms.push('publication-name');
   if(doc.source_markdown_url!==originalUrl || doc.source_bytes!==source.length || doc.source_sha256!==crypto.createHash('sha256').update(source).digest('hex') || doc.content_transform!==(transforms.join('+')||null))errors.push(`Agent catalogue: original source provenance is incorrect for ${doc.id}`);
  }
 }
 if(doc.kind==='chapter' && (doc.publication_edition!=='1.0' || doc.component_version!=='0.3' || doc.toolkit_version!==null))errors.push(`Agent catalogue: incorrect chapter versions for ${doc.id}`);
 if(doc.kind==='tool' && (doc.toolkit_version!=='0.1' || doc.component_version!=='0.1' || doc.publication_edition!==null))errors.push(`Agent catalogue: incorrect toolkit versions for ${doc.id}`);
 const expectedRepositoryUrl=`${catalogue.repository_url}/blob/${catalogue.source_commit || 'main'}/${doc.repository_path}`;
 if(doc.repository_url!==expectedRepositoryUrl)errors.push(`Agent catalogue: incorrect repository revision for ${doc.id}`);
}
if(documentSources.size!==expectedSources.size || catalogue.documents.length!==info.agentDocuments)errors.push('Agent catalogue: document coverage does not match registered pages');
const registeredAgentGuide=expectedPages.find(page=>page.path==='/for-agents/');
if(!registeredAgentGuide)throw new Error('The agent guide must be registered at /for-agents/.');
const guideSource=fs.readFileSync(path.join(root,registeredAgentGuide.source));
const guideAlias=fs.readFileSync(path.join(dist,'agents/instructions.md'));
const expectedGuide=Buffer.from(normalisePublicationName(rewritePublicationLinks(guideSource.toString('utf8'),info.siteUrl,config.legacySiteUrls)));
if(!expectedGuide.equals(guideAlias))errors.push('Agent instructions differ from the source with the current publication name and canonical links');
const discovery=fs.readFileSync(path.join(dist,'llms.txt'),'utf8');
const discoveryLinks=[...discovery.matchAll(/\]\((https?:\/\/[^)]+)\)/g)].map(match=>match[1]);
for(const url of discoveryLinks)localSource(url);
for(const doc of catalogue.documents)if(!discoveryLinks.includes(doc.markdown_url))errors.push(`Agent discovery: missing source ${doc.id}`);
if(!discoveryLinks.includes(`${info.siteUrl}/agents/manifest.json`))errors.push('Agent discovery: missing source catalogue');
if(!discovery.startsWith('# Organisation Intelligence Body of Knowledge (OIBOK)\n'))errors.push('Agent discovery: missing project title');

// Draft practice resources must retain their status in every published representation.
const draftPages=expectedPages.filter(page=>page.status==='draft-for-practitioner-review');
const diagramFigures=JSON.parse(fs.readFileSync(path.join(root,'website/diagrams.json'),'utf8')).figures;
const expectedDraftRoutes=['/practice/','/practice/editorial-standard/','/practice/programme/','/practice/readiness/','/practice/readiness/facilitation/','/practice/readiness/worked-example/','/practice/readiness/worksheet/','/practice/readiness/evidence/','/practice/review/','/practice/implementation-record/','/knowledge/decision-and-authority/reader/','/knowledge/coordination-and-collective-action/reader/','/companion/clarify-decision-authority/','/companion/clarify-decision-authority/worksheet/','/companion/trace-a-claim/','/companion/trace-a-claim/worksheet/','/research/focused-review/','/research/focused-review/return-record/','/knowledge/signals-and-attention/reader/','/knowledge/organisational-context/reader/','/knowledge/knowledge-and-expertise/reader/','/tools/two-case-review/','/research/chapter-one-pilot/','/research/workforce-development-pilot/','/tools/workforce-development-review/','/tools/opportunity-selection/','/tools/opportunity-selection/templates/','/guide/','/guide/read/','/guide/companion/','/guide/silvergum/','/model/','/model/reference/','/diagrams/',...diagramFigures.map(d=>`/diagrams/${d.slug}/`)];
if(draftPages.length!==expectedDraftRoutes.length || expectedDraftRoutes.some(route=>!draftPages.some(page=>page.path===route)))errors.push('Draft publication: missing or unexpected draft route');
for(const page of draftPages){
 const file=path.join(dist,page.path,'index.html');
 const html=fs.readFileSync(file,'utf8');
 const doc=catalogue.documents.find(item=>item.repository_path===page.source);
 if(!html.includes('aria-label="Draft publication status"') || !html.includes('DRAFT · For practitioner review'))errors.push(`Draft publication: missing visible status for ${page.path}`);
 if(!/draft/i.test(page.version) || !/\bdraft\b/i.test(fs.readFileSync(path.join(root,page.source),'utf8')))errors.push(`Draft publication: missing source/version status for ${page.path}`);
 if(!doc || doc.status!=='draft-for-practitioner-review' || doc.kind!==page.kind || doc.component_version!==page.component_version || doc.publication_edition!==null || doc.toolkit_version!==null || doc.based_on_research_edition!=='1.0')errors.push(`Draft publication: incorrect agent metadata for ${page.path}`);
 if(!search.some(entry=>entry.url===base+page.path || entry.url.startsWith(base+page.path+'#')))errors.push(`Draft publication: missing search entry for ${page.path}`);
}

// The practical entry must remain discoverable without adding a competing record system.
for (const prefix of ['', 'brutalist/']) {
 const practiceHome=fs.readFileSync(path.join(dist,prefix,'practice/index.html'),'utf8');
 const readinessPage=fs.readFileSync(path.join(dist,prefix,'practice/readiness/index.html'),'utf8');
 const readinessWorksheet=fs.readFileSync(path.join(dist,prefix,'practice/readiness/worksheet/index.html'),'utf8');
 const reviewPage=fs.readFileSync(path.join(dist,prefix,'practice/review/index.html'),'utf8');
 const routeBase=base+(prefix ? '/brutalist' : '');
 if(!practiceHome.includes(`href="${routeBase}/practice/" aria-current="page">Practice</a>`))errors.push(`${prefix}Practice Library: active navigation missing`);
 for(const route of ['/practice/readiness/', '/practice/readiness/facilitation/', '/practice/readiness/worked-example/', '/practice/readiness/worksheet/', '/practice/readiness/evidence/', '/companion/', '/tools/']) {
  if(!practiceHome.includes(`href="${routeBase}${route}"`))errors.push(`${prefix}Practice Library: missing usable starting route ${route}`);
 }
 if(!readinessPage.includes('aria-label="Activity resources"'))errors.push(`${prefix}Readiness playbook: resource actions missing`);
 for(const [name,html] of [['Readiness worksheet',readinessWorksheet],['Practice review',reviewPage]]) {
  if(!html.includes('worksheet-page') || !html.includes('data-print-worksheet'))errors.push(`${prefix}${name}: print control or layout missing`);
 }
}

if(!discovery.includes('## Draft readers, Guide and visual resources\n') || !discovery.includes('DRAFT resources for practitioner review'))errors.push('Draft publication: missing agent discovery status');
const modelReferenceSource=expectedPages.find(page=>page.path==='/model/reference/')?.source;
if(!modelReferenceSource || fs.readFileSync(path.join(root,modelReferenceSource),'utf8')!==renderModelReference())errors.push('Model reference: readable content differs from interactive source');
if(modelMetadata.version!=='0.2' || modelMetadata.researchEdition!=='1.0' || modelMetadata.areas.length!==13)errors.push('Model reference: unexpected version, research edition or area count');
const modelPage=fs.readFileSync(path.join(dist,'model/index.html'),'utf8');
if(!/src="[^\"]*model\.[a-f0-9]+\.js"/.test(modelPage) || !/href="[^\"]*model\.[a-f0-9]+\.css"/.test(modelPage))errors.push('Interactive model: missing versioned assets');
if(modelPage.includes('class="page-aside"') || (modelPage.match(/data-key="/g)||[]).length!==13)errors.push('Interactive model: unusable navigation or missing selectable area');
for(const name of ['OIBOK-Guide-Draft-0.2','OIBOK-Working-Companion-Draft-0.2','OIBOK-Guide-Draft-0.3','OIBOK-Working-Companion-Draft-0.3','OIBOK-Guide-Draft-0.4','OIBOK-Working-Companion-Draft-0.4','OIBOK-Guide-Draft-0.5','OIBOK-Working-Companion-Draft-0.5','OIBOK-Silvergum-Case-Pack-Draft-0.5',...['Guide','Working-Companion','Silvergum-Case-Pack'].map(book=>`OIBOK-${book}-Draft-${guideVersion}`)]){
 for(const extension of ['pdf','docx','md']){
  const file=path.join(dist,'downloads/guide',`${name}.${extension}`);
  if(!fs.existsSync(file))errors.push(`Draft download: missing ${name}.${extension}`);
  else if(extension==='pdf' && fs.readFileSync(file).subarray(0,5).toString()!=='%PDF-')errors.push(`Draft download: invalid PDF ${name}`);
  else if(extension==='md' && !fs.readFileSync(file,'utf8').includes('DRAFT · For practitioner review'))errors.push(`Draft download: missing explicit status ${name}`);
 }
}

// Chapter views keep the full Guide available and preserve its headings and navigation.
const guideHtml=fs.readFileSync(path.join(dist,'guide/read/index.html'),'utf8');
const notesSource=fs.readFileSync(path.join(root,'content/research/integrated-evidence-notes.md'),'utf8');
const chapterTen=expectedPages.find(page=>page.path==='/knowledge/integrated-and-responsible-organisational-intelligence/');
const releasedClaims=fs.readFileSync(path.join(root,chapterTen.source),'utf8');
for(let number=1;number<=11;number++){
 const id=String(number).padStart(3,'0');
 const released=releasedClaims.match(new RegExp(`^### OI-IP-${id} [^\\n]+\\n\\n> ([^\\n]+)`,'m'))?.[1]?.replace(/^\*\*|\*\*$/g,'');
 const quoted=notesSource.match(new RegExp(`\\*\\*Released claim · OI-IP-${id}\\*\\*\\n\\n> ([^\\n]+)`))?.[1];
 if(!released || normalisePublicationName(released)!==quoted)errors.push(`Evidence note ${id}: released proposition quotation missing or changed beyond the publication name`);
}
if((guideHtml.match(/id="worked-decision-a-booking-handoff"/g)||[]).length!==1)errors.push('Guide booking decision: expected one complete worked example');
for (const [i, chapter] of guideChapters.entries()) {
 const file=path.join(dist,chapter.path,'index.html');
 if(!fs.existsSync(file)){errors.push(`Guide chapter missing: ${chapter.path}`);continue;}
 const html=fs.readFileSync(file,'utf8');
 const following=guideChapters[i+1];
 if(!html.includes('aria-label="Draft publication status"') || !html.includes('aria-label="Guide chapter navigation"') || !html.includes(`OIBOK-Guide-Draft-${guideVersion}.pdf`))errors.push(`Guide chapter: status or navigation missing at ${chapter.path}`);
 if(following && !html.includes(`rel="next" href="${base}${following.path}"`))errors.push(`Guide chapter: wrong next page at ${chapter.path}`);
 const start=chapter.id ? guideHtml.indexOf(`<h2 id="${chapter.id}">`) : guideHtml.indexOf('<h2 id="purpose-and-publication-status">');
 const end=following?.id ? guideHtml.indexOf(`<h2 id="${following.id}">`) : guideHtml.indexOf('<p class="source-download">');
 const section=guideHtml.slice(start,end);
 const sectionIds=[...section.matchAll(/<h[234]\b[^>]*id="([^"]+)"/g)].map(m=>m[1]);
 if(start<0 || end<=start || sectionIds.some(id=>!ids.get(file).has(id)))errors.push(`Guide chapter: source headings missing at ${chapter.path}`);
}
for (const [stem,book] of [['guide','Guide'],['working-companion','Working-Companion'],['silvergum-case-pack','Silvergum-Case-Pack']]) {
 const source=fs.readFileSync(path.join(root,`content/guide/${stem}-draft-${guideVersion}.md`));
 const download=fs.readFileSync(path.join(dist,`downloads/guide/OIBOK-${book}-Draft-${guideVersion}.md`));
 if(!source.equals(download))errors.push(`Guide download differs from canonical source: ${book}`);
}

// Published figures must remain available as vectors, print files and readable sources.
if(diagramFigures.length!==9)errors.push('Diagram collection: expected nine figures');
for(const figure of diagramFigures){
 const svg=path.join(dist,'assets/diagrams',figure.slug+'.svg');
 const pdf=path.join(dist,'downloads/diagrams',figure.slug+'.pdf');
 if(!fs.existsSync(svg) || !fs.readFileSync(svg,'utf8').includes('FOR PRACTITIONER REVIEW'))errors.push(`Diagram: missing vector or draft status for ${figure.slug}`);
 if(!fs.existsSync(pdf) || fs.readFileSync(pdf).subarray(0,5).toString()!=='%PDF-')errors.push(`Diagram: missing PDF for ${figure.slug}`);
 const source=fs.readFileSync(path.join(root,'content/diagrams',figure.slug+'.md'),'utf8');
 if(!source.includes('## Read the diagram') || !source.includes('CC BY-SA 4.0'))errors.push(`Diagram: missing readable explanation or licence for ${figure.slug}`);
}
const illustratedGuide=fs.readFileSync(path.join(dist,'guide/read/index.html'),'utf8');
if((illustratedGuide.match(/<figure class="guide-figure">/g)||[]).length!==9)errors.push('Illustrated Guide: expected nine embedded figures');

// Blog output must retain editorial status and agree with the one post catalogue.
const posts=prepareBlogPosts(JSON.parse(fs.readFileSync(path.join(root,'website/blog-posts.json'),'utf8')));
const blogIndexPath=path.join(dist,'blog/index.html');
const blogIndex=fs.readFileSync(blogIndexPath,'utf8');
const blogCatalogue=catalogue.documents.filter(doc=>doc.kind==='blog-post');
const blogOverview=catalogue.documents.find(doc=>doc.repository_path==='content/blog/index.md');
if(!blogOverview || blogOverview.kind!=='blog-index' || blogOverview.status!=='editorial-commentary' || blogOverview.publication_edition!==null || blogOverview.toolkit_version!==null)errors.push('Blog index: incorrectly classified as research or toolkit content');
if(blogCatalogue.length!==posts.length || info.blogPosts!==posts.length)errors.push('Blog catalogue: post count does not match metadata');
const blogDiscovery=discovery.match(/(?:^|\n)## Blog\n([\s\S]*?)(?=\n## |$)/)?.[1] || '';
if(blogOverview && !blogDiscovery.includes(blogOverview.markdown_url))errors.push('Blog discovery: missing index in Blog section');
const xmlDecode=value=>String(value).replace(/&(amp|lt|gt|quot|apos);/g,(_,entity)=>({amp:'&',lt:'<',gt:'>',quot:'"',apos:"'"}[entity]));
const sitemap=fs.readFileSync(path.join(dist,'sitemap.xml'),'utf8');
const sitemapUrls=new Set([...sitemap.matchAll(/<loc>([^<]*)<\/loc>/g)].map(match=>xmlDecode(match[1])));
for(const url of sitemapUrls)localSource(url);
if(!fs.readFileSync(path.join(dist,'robots.txt'),'utf8').includes(`Sitemap: ${info.siteUrl}/sitemap.xml\n`))errors.push('Robots file: incorrect sitemap URL');
if(!sitemapUrls.has(`${info.siteUrl}/blog/`))errors.push('Blog index: missing from sitemap');
for(const post of posts){
 const doc=blogCatalogue.find(entry=>entry.repository_path===post.source);
 if(!doc || doc.publication_edition!==null || doc.toolkit_version!==null || doc.status!=='editorial-commentary' || doc.component_version!==post.component_version || doc.version_label!==post.version || doc.author!==post.author || doc.published!==post.published || doc.published_at!==post.published_at || doc.category!==post.category)errors.push(`Blog catalogue: incorrect editorial metadata for ${post.path}`);
 if(doc && !blogDiscovery.includes(doc.markdown_url))errors.push(`Blog discovery: missing article in Blog section ${post.path}`);
 if(!blogIndex.includes(`href="${base}${post.path}"`))errors.push(`Blog index: missing article ${post.path}`);
 if(!search.some(entry=>entry.section==='Blog' && (entry.url===base+post.path || entry.url.startsWith(base+post.path+'#'))))errors.push(`Blog search: missing article ${post.path}`);
 if(!sitemapUrls.has(info.siteUrl+post.path))errors.push(`Blog sitemap: missing article ${post.path}`);
}
const feedPath=path.join(dist,'blog/feed.xml');
const feed=fs.readFileSync(feedPath,'utf8');
if(!/<rss\b[^>]*version="2\.0"/.test(feed) || !feed.includes('xmlns:atom="http://www.w3.org/2005/Atom"') || !feed.includes('xmlns:dc="http://purl.org/dc/elements/1.1/"') || /&(?!amp;|lt;|gt;|quot;|apos;)/.test(feed))errors.push('Blog feed: invalid RSS declarations or unescaped text');
const self=xmlDecode(feed.match(/<atom:link\b[^>]*href="([^"]+)"[^>]*rel="self"/)?.[1] || '');
if(self!==`${info.siteUrl}/blog/feed.xml`)errors.push('Blog feed: incorrect canonical feed URL');
else checkLink(feedPath,self);
const itemBlocks=[...feed.matchAll(/<item>([\s\S]*?)<\/item>/g)].map(match=>match[1]);
if(itemBlocks.length!==posts.length)errors.push('Blog feed: item count does not match published posts');
const xmlTag=(block,tag)=>{
 const value=block.match(new RegExp(`<${tag}(?:\\s[^>]*)?>([\\s\\S]*?)<\\/${tag}>`))?.[1];
 if(value===undefined || value.includes('<'))return null;
 return xmlDecode(value);
};
const channel=feed.split('<item>')[0];
if(xmlTag(channel,'link')!==`${info.siteUrl}/blog/`)errors.push('Blog feed: incorrect channel URL');
if(posts.length && Date.parse(xmlTag(channel,'lastBuildDate'))!==Date.parse(posts[0].published_at))errors.push('Blog feed: incorrect latest publication timestamp');
const feedIds=new Set();
for(let index=0;index<itemBlocks.length;index++){
 const item=itemBlocks[index],post=posts[index];
 if(!post)continue;
 const url=xmlTag(item,'link'),guid=xmlTag(item,'guid');
 if(url!==info.siteUrl+post.path || guid!==url || feedIds.has(guid))errors.push(`Blog feed: incorrect or duplicate article URL at item ${index+1}`);
 else checkLink(feedPath,url);
 feedIds.add(guid);
 if(xmlTag(item,'title')!==post.title || xmlTag(item,'description')!==post.description || xmlTag(item,'dc:creator')!==post.author || xmlTag(item,'category')!==post.category)errors.push(`Blog feed: incorrect article metadata for ${post.path}`);
 if(Date.parse(xmlTag(item,'pubDate'))!==Date.parse(post.published_at))errors.push(`Blog feed: incorrect publication timestamp for ${post.path}`);
}
if(errors.length){console.error(errors.slice(0,50).join('\n'));console.error(`${errors.length} checks failed.`);process.exit(1);}
console.log(`Verified ${htmlFiles.length} HTML pages, ${checked} internal links and anchors, ${manifest.files.length} unchanged source files, ${search.length} searchable sections, ${catalogue.documents.length} agent source records, and ${posts.length} blog posts with RSS.`);
