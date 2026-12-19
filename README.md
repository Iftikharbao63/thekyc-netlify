# The KYC — Netlify edition

Indexable Netlify edition of The KYC verified accounts catalog
(https://thekyc.netlify.app), differentiated from the Surge edition:
Midnight Signal theme, own logo/favicon, rewritten copy.

- `site/` — all text source (HTML/CSS/JS/SVG/TXT/XML), 234 files
- `images.tar.gz.b64.part01…part06` — binary assets (WebP/PNG/font, 403 files), base64-packed in parts; build script joins them
- `build_netlify.py` — assembles `dist/` for Netlify publish (637 files, matches the live v4 UI/UX audit deploy of 2026-12-19)
- Production deploys are batched (15 Netlify credits each); use Deploy
  Previews / branch deploys (0 credits) for testing.
- `site-text.zip` — the `site/` text source packed (234 files); `build_netlify.py`
  unpacks it to `site/` automatically when `site/` is absent.
- Do not connect Netlify to this repo until a batched update is intended:
  connecting/pushing triggers a 15-credit production deploy.
