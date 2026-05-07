# Govt Primary Sindhi School, Khanpur — Website

A simple, fast, accessible, multilingual (English / Urdu / Sindhi) website for
**Govt Primary Sindhi School, Khanpur**, Sindh, Pakistan. Built as a static site
with plain HTML, CSS and JavaScript so it loads quickly on slow internet and
runs on low-end mobile devices.

## Features

- 8 pages: Home, About, Admissions, Teachers & Staff, Activities, Announcements, Gallery, Contact
- Mobile-first responsive design (single CSS file, ~6 KB)
- Multilingual: English, اردو, سنڌي with one-click switcher (with proper RTL support)
- Accessibility: skip link, semantic landmarks, large readable text, keyboard-friendly nav, `aria-*` attributes
- Built-in SEO: meta description / keywords / Open Graph, `sitemap.xml`, `robots.txt`, semantic headings
- Contact form (client-side, stores submissions in `localStorage` — easy to wire up to Formspree/Netlify Forms later)
- Embedded Google Maps location (Khanpur, Sindh)
- Printable admission form (`assets/docs/admission-form.html` — Print → Save as PDF)
- Pure static — no build step, no dependencies

## Folder Structure

```
.
├── index.html              # Home
├── about.html              # About school
├── admissions.html         # Admissions process
├── teachers.html           # Teachers & staff list
├── activities.html         # Co-curricular activities
├── announcements.html      # News / notices
├── gallery.html            # Photo gallery
├── contact.html            # Contact form + map
├── 404.html                # Custom 404
├── robots.txt              # SEO
├── sitemap.xml             # SEO
├── netlify.toml            # Netlify config (optional)
├── build_pages.py          # Helper script to regenerate sub-pages from chrome (dev only)
└── assets/
    ├── css/style.css
    ├── js/main.js
    ├── i18n/translations.js
    ├── images/             # Logo + gallery placeholders (SVG)
    └── docs/
        └── admission-form.html  # Printable admission form
```

## Local Preview

No build step is needed.

```bash
# Option 1: Python
python3 -m http.server 8000

# Option 2: Node
npx serve .
```

Then open <http://localhost:8000>.

## Deployment

### Netlify (recommended)

1. Push this repo to GitHub.
2. In Netlify, click **Add new site → Import from Git** and pick the repo.
3. Build command: *(leave empty)*. Publish directory: `.`
4. Done — Netlify will give you a URL like `gpss-khanpur.netlify.app`.

### GitHub Pages

1. Push to GitHub.
2. Go to **Settings → Pages**.
3. Source: `main` branch, root (`/`).
4. Site will be published at `https://<username>.github.io/<repo>/`.

### Cloudflare Pages / Vercel / any static host

Just point the host at the repo root — no build command required.

## Customising the Content

- **Text and translations** live in `assets/i18n/translations.js`. Edit the `en`, `ur`, and `sd` blocks to update copy in any language.
- **Static text in pages** uses `data-i18n="key"` attributes; the JS swaps them at runtime.
- **Photos**: replace files in `assets/images/g1.svg`…`g8.svg` with real JPG/WebP images (keep filenames or update `gallery.html`). Aim for &lt;200 KB per image and width ~1200 px max.
- **Stats on Home page** (students / teachers / classes / years): edit the numbers directly in `index.html`.
- **Teachers list**: edit the `<tbody>` in `teachers.html`.
- **Announcements**: edit the `<ul class="ann-list">` in `announcements.html` (and the short list on `index.html`).
- **Phone / email / address**: edit the `con.*` keys in `assets/i18n/translations.js`.
- **Map location**: edit the iframe `src` in `contact.html` once exact GPS coordinates of the school are available, e.g.
  `https://www.google.com/maps?q=<latitude>,<longitude>&output=embed`.

## Wiring up the Contact Form

By default the form stores submissions in the browser's `localStorage`. To
deliver real messages, swap `<form id="contact-form" novalidate>` in
`contact.html` for one of:

- **Formspree** — `<form action="https://formspree.io/f/<your-id>" method="POST">`
- **Netlify Forms** — add `data-netlify="true"` to the form (works automatically when hosted on Netlify)
- **Google Forms / WhatsApp link** — replace the form with a button.

## Performance Notes

- All assets are inlined or static, no external JS/CSS frameworks.
- SVG logo + gallery placeholders → tiny payload.
- `loading="lazy"` on gallery images.
- No tracking scripts.

## License

Content © Govt Primary Sindhi School, Khanpur. Code is provided as-is for the school's use.
