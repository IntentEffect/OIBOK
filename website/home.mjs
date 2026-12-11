import { guideVersion } from './guide-edition.mjs';
import { publicationCreatorLink } from './publication-credit.mjs';

const escape = (value = '') => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/** A short editorial front door to the existing publication. */
export function renderHome({basePath = '', blogPosts = []} = {}) {
  const url = path => `${basePath}${path}`;
  const latest = [...blogPosts].sort((a, b) => b.published.localeCompare(a.published)).slice(0, 2);
  const date = value => new Intl.DateTimeFormat('en-AU', {day:'numeric', month:'long', year:'numeric', timeZone:'UTC'}).format(new Date(`${value}T12:00:00Z`));
  return `<section class="hero" aria-labelledby="home-title">
  <p class="eyebrow"><span class="small-square" aria-hidden="true"></span>Organisation Intelligence Body of Knowledge</p>
  <div class="hero-grid">
    <h1 id="home-title">Start with<br>the <em>work.</em></h1>
    <div class="hero-intro">
      <p class="hero-summary">How does an organisation turn what it knows into useful action?</p>
      <p>OIBOK connects research on knowledge, decisions, coordination and learning with practical ways to examine everyday work.</p>
      <p>It began with a question about using AI effectively, and grew into an inquiry into how organisations understand situations, act together and improve.</p>
    </div>
    <div class="hero-actions">
      <a class="button" href="${url('/guide/')}">Read the Guide</a>
      <a class="text-link" href="${url('/companion/')}">Try a practical activity</a>
    </div>
    <p class="hero-access">Free to read, use and question.<br><a href="${url('/research/')}">A working synthesis</a> · Guide draft ${escape(guideVersion)}</p>
  </div>
</section>

<section class="home-questions" aria-labelledby="questions-title">
  <div class="home-section-heading"><p class="eyebrow">Find your starting point</p><h2 id="questions-title">What is happening in your work?</h2></div>
  <div class="question-columns">
    <div><span class="home-index">01</span><h3>We have the information.<br> Can we use it?</h3><p>Follow how signals, context and expertise become available to the people who need them.</p><a href="${url('/knowledge/knowledge-and-expertise/reader/')}">Read about knowledge and expertise</a></div>
    <div><span class="home-index">02</span><h3>We see the problem.<br> Who can decide?</h3><p>Clarify the commitment, the authority to make it and the conditions still to resolve.</p><a href="${url('/knowledge/decision-and-authority/reader/')}">Read about decision and authority</a></div>
    <div><span class="home-index">03</span><h3>We changed the process.<br> Did it help?</h3><p>Examine the effects, compare other explanations and decide what to retain or change.</p><a href="${url('/guide/evaluate/')}">Evaluate a change</a></div>
  </div>
</section>

<section class="home-feature" aria-labelledby="feature-title">
  <div class="feature-copy"><p class="eyebrow">Follow one piece of work</p><h2 id="feature-title">A customer says yes.<br>What can you promise?</h2><p>The quote is accepted. Access is available only after 10 am. Building approval is still outstanding. The appointment remains unconfirmed.</p><p>Follow this fictional booking through the reader chapters, then use the Companion to examine a decision in your own work.</p><div class="feature-links"><a class="button" href="${url('/knowledge/decision-and-authority/reader/')}">Read Decision and Authority</a><a class="text-link" href="${url('/companion/clarify-decision-authority/')}">Work through the activity</a></div></div>
  <aside class="booking-note" aria-label="Fictional booking example">
    <p class="eyebrow">The booking, at this point</p>
    <dl><div><dt>Known</dt><dd>The customer has accepted the quote and restricted access to after 10 am.</dd></div><div><dt>Unresolved</dt><dd>Building approval and relevant technical advice are still needed.</dd></div><div><dt>Next question</dt><dd>Who can authorise the next step, within what limits?</dd></div></dl>
    <p class="example-caption">Illustrative case. No completed booking or measured improvement is claimed.</p>
  </aside>
</section>

<section class="home-model" aria-labelledby="model-title">
  <div class="home-section-heading"><p class="eyebrow">The OIBOK working model</p><h2 id="model-title">Understand. Act together. Improve.</h2><p>Three recurring transformations connect six capabilities. Use them as questions to investigate how work happens.</p></div>
  <div class="model-columns">
    <div><span class="home-index">01 / Orient</span><h3>Understand the situation</h3><p>Notice what matters and bring relevant context, knowledge and expertise into view.</p><p class="capability-pair">Sense <span aria-hidden="true">·</span> Know</p></div>
    <div><span class="home-index">02 / Coordinate</span><h3>Act together</h3><p>Make a decision with appropriate authority and organise the contributions needed to carry it through.</p><p class="capability-pair">Choose <span aria-hidden="true">·</span> Mobilise</p></div>
    <div><span class="home-index">03 / Improve</span><h3>Learn from what happens</h3><p>Examine the effects, retain useful learning and adjust when conditions change.</p><p class="capability-pair">Learn <span aria-hidden="true">·</span> Adapt</p></div>
  </div>
  <div class="home-inline-links"><a href="${url('/model/')}">Explore the model</a><a href="${url('/knowledge/')}">Browse the ten research chapters</a></div>
</section>

<section class="home-evidence" aria-labelledby="evidence-title">
  <div class="home-section-heading"><p class="eyebrow">Evidence and interpretation</p><h2 id="evidence-title">Keep the reasoning open.</h2><p>Read what the sources support, where OIBOK adds interpretation and which questions need further testing.</p><a class="text-link" href="${url('/research/')}">Explore the evidence</a></div>
  <div class="home-articles">${latest.map(post => `<article><p class="article-label">${escape(post.category)} · <time datetime="${escape(post.published)}">${escape(date(post.published))}</time></p><h3><a href="${url(post.path)}">${escape(post.title)}</a></h3><p>${escape(post.description)}</p></article>`).join('')}<a class="text-link" href="${url('/blog/')}">All articles and perspectives</a></div>
</section>

<section class="open-section" aria-labelledby="open-title">
  <p class="eyebrow">An open community project</p>
  <div><h2 id="open-title">Read it. Try it. Help improve it.</h2><p>Created by ${publicationCreatorLink}. OIBOK welcomes questions, source corrections, practitioner feedback and contributions.</p><p>The body of knowledge is a literature-grounded working synthesis. The Guide, reader editions and new activity are drafts for review. Independent field validation of the complete model remains pending.</p><div class="inline-links"><a class="text-link" href="${url('/contribute/')}">Contribute to OIBOK</a><a class="text-link" href="${url('/licensing/')}">Publication content: CC BY-SA 4.0</a></div></div>
</section>`;
}
