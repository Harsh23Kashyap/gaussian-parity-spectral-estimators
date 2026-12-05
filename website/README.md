# website

Static Vite and TypeScript page for this study. build/project_data.py writes public/data.json from claims.json and results/extension/trials.jsonl; build/check_projection.py compares the built data back to those sources; tools/check_export.py checks an exported seed record. Design notes in UI-SPEC.md and UNSLOP_REVIEW.md.

```
npm ci
npm run build
npm run check
npm run preview
```

SITE_BASE sets the base path (default "./").
