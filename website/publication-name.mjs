// Use the publication name in current reading copies. Historical source files,
// filenames and identifiers remain available for release provenance.
export function normalisePublicationName(text) {
  return text
    .replace(/\bProject\s+OI\s+(?:Body of Knowledge|BOK)\b/gi, 'OIBOK')
    .replace(/\bProject\s+OI\b/gi, 'OIBOK')
    .replace(/\b([Aa])([ \t]+(?:\*{1,2}|_{1,2})?)OIBOK\b/g,
      (_, article, spacing) => `${article === 'A' ? 'An' : 'an'}${spacing}OIBOK`);
}

export function normalisePublicationHtml(html) {
  // Adapt text after Pandoc so existing heading IDs and link targets survive.
  return html.split(/(<[^>]*>)/g)
    .map((part, index) => index % 2 ? part : normalisePublicationName(part))
    .join('');
}
