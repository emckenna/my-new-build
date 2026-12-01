---
name: build-tracker
description: Work efficiently in the my-new-build PC price tracker without rereading generated data or inventing a build system.
---

# Build tracker workflow

This repository is plain HTML, CSS, vanilla JavaScript, and Python. Do not add Node, npm, a bundler, a backend, or a build system.

Before answering price or build-total questions, run:

```bash
python3 scripts/build_status.py
```

Use `python3 scripts/build_status.py --json` when another script or agent needs structured output. Treat `parts.json` as the editable source of truth; do not hand-edit `prices.json` or `price_history.json`.

For price-source changes, use `scripts/fetch_prices.py --dry-run` first. For GPU selection, use `scripts/set_gpu.py` through the authenticated GitHub Actions workflow. Pull before editing because the scheduled price workflow commits to `main`.
