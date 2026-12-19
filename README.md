# The KYC — Netlify edition

Indexable Netlify edition of The KYC verified accounts catalog
(https://thekyc.netlify.app), differentiated from the Surge edition:
Midnight Signal theme, own logo/favicon, rewritten copy.

- `site/` — all text source (HTML/CSS/JS/SVG/TXT/XML)
- `images.tar.gz.b64.part01…part06` — binary assets (WebP/PNG/font), base64-packed in parts; build script joins them
- `build_netlify.py` — assembles `dist/` for Netlify publish
- Production deploys are batched (15 Netlify credits each); use Deploy
  Previews / branch deploys (0 credits) for testing.
- `site-text.zip` — the `site/` text source packed (234 files); unzip to `site/`
  before running `build_netlify.py`.
