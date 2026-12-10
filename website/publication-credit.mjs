export const publicationCreator = Object.freeze({
  name: 'Clayton Read',
  url: 'https://www.linkedin.com/in/claytonread?utm_source=share_via&utm_content=profile&utm_medium=member_ios',
});

export const publicationCreatorCredit = `Created by ${publicationCreator.name}.`;
export const publicationCreatorLink = `<a href="${publicationCreator.url.replaceAll('&', '&amp;')}" target="_blank" rel="noopener noreferrer" aria-label="Clayton Read on LinkedIn (opens in a new tab)">${publicationCreator.name}</a>`;
