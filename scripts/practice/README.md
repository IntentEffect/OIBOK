# Build the readiness downloads

The canonical text is in `content/practice/`. The readiness pack combines the playbook, facilitation guide, worked example and worksheet. The website uses those same source files.

Requirements: Python 3, `python-docx` and Pandoc.

From the repository root:

```bash
python3 scripts/practice/build_readiness_pack.py
```

This rebuilds the Word and portable Markdown files in `downloads/practice/readiness/`. Render both final Word files to PDF with a compatible document renderer, keeping the corresponding filenames in that directory. Regenerate the PDFs whenever their Word files change. Inspect every final page for clipping, table layout, reading order and intact links before release.

After rendering, or after editing a practice page that is outside the combined pack, refresh the manifest without changing the reviewed documents:

```bash
python3 scripts/practice/build_readiness_pack.py --manifest-only
npm run build
npm run check
```

The manifest identifies files by hash. It does not assert that a PDF was inspected or that the practice has been validated. Record actual verification in the implementation record and repository change. Keep temporary render images and diagnostics outside the repository.
