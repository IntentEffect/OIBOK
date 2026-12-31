# Build the readiness downloads

The canonical text is in `content/practice/`. The readiness pack combines the opening in `readiness-introduction.md` with the playbook, facilitation guide, worked example and worksheet. The website uses the same playbook and supporting source files. The current readiness pack and worksheet are edition 0.2; the Practice Library architecture and practitioner review record remain 0.1.

Document styling follows the established OIBOK identity in `website/styles.css` and `scripts/build_brand_assets.py`: cream paper, charcoal text, rust accents, serif headings and fine rules. Keep the document opening focused on the work problem, expected record and first action.

Requirements: Python 3, `python-docx` and Pandoc.

From the repository root:

```bash
python3 scripts/practice/build_readiness_pack.py
```

This rebuilds the edition 0.2 Word and portable Markdown files in `downloads/practice/readiness/`. Retain the previous 0.1 pack and worksheet files. The practitioner review record keeps its 0.1 filename. Render both current Word files to PDF with a compatible document renderer, keeping the corresponding 0.2 filenames in that directory. Regenerate the PDFs whenever their Word files change. Inspect every final page for clipping, table layout, reading order and intact links before release.

After rendering, or after editing a practice page that is outside the combined pack, refresh the manifest without changing the reviewed documents:

```bash
python3 scripts/practice/build_readiness_pack.py --manifest-only
npm run build
npm run check
```

The manifest identifies files by hash. It does not assert that a PDF was inspected or that the practice has been validated. Record actual verification in the implementation record and repository change. Keep temporary render images and diagnostics outside the repository.
