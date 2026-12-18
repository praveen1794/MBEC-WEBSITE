# v6 – Contact map, MBA → M.E. CSE, page loader and favicon

## 1. Contact page Google Map (responsiveness)
The map location, pin, address, phone, email and the rest of the page are unchanged.
- The map frame is `width: 100%` and keeps its shape with `aspect-ratio`: 4:3 on desktop, 16:9 on tablets (576–991 px, map below the form) and square on phones (capped at 420 px tall), so the college pin stays clear of Google's info card.
- On desktop and laptop (≥992 px) the map sits beside the message form and grows to the form's height, so both columns line up.
- The iframe has `display: block`, no border, and fills the frame exactly. The card keeps its existing 24 px rounded corners.
- The contact section now has `overflow-x: clip`, so the form and map slide-in animations can never cause sideways scrolling on phones.
- Measured at 1920, 1366, 1024, 768, 430, 390 and 360 px: iframe equals frame at every width, no horizontal overflow, a 24 px gap between form and map when stacked, and no overlap with nearby content.

| Width | Map size (px) |
|---|---|
| 1920 | 636 × 520 (beside form) |
| 1366 | 546 × 542 (beside form) |
| 1024 | 456 × 496 (beside form) |
| 768 | 696 × 392 (16:9) |
| 430 | 406 × 406 |
| 390 | 366 × 366 |
| 360 | 336 × 336 |

## 2. MBA removed, M.E. CSE in its place
- M.E. Computer Science and Engineering already had its page (`department-me-cse.html`), its card (MBEC computer-lab photo), its faculty file (`data/faculty/me-cse.json`) and its menu entry, all from the faculty update. Nothing about it needed creating.
- MBA was removed from the Departments menu (desktop and mobile share the same menu), the Departments page card, the Academics programme table, the Admissions programme list (and "PG (M.E. / MBA)" became "PG (M.E.)"), the Faculty Profiles department list, the Departments page description and the sitemap.
- `data/departments.json`: the MBA entry was removed. The entry and `data/faculty/mba.json` were moved (not deleted) to `backup/removed-mba/`.
- Old MBA address: `department-mba.html` now forwards visitors to the M.E. CSE page, and `.htaccess` sends a permanent (301) redirect on HostGator, so old links and bookmarks don't break.
- The homepage department section only ever listed the six UG departments, never MBA, so it is unchanged. The footer never listed MBA.
- Check: no page contains "MBA" or a link to `department-mba.html` any more (except the forwarding page itself).

## 3. Page loader
- Official logo in the centre, with a rotating gold arc on a faint navy ring, three small orbiting dots (two gold with a soft glow) and a gentle gold halo.
- Below it: "MAHA BARATHI ENGINEERING COLLEGE", the tagline "Excellence in Engineering Education", and a thin navy-to-gold progress bar that completes before the loader fades out.
- When it shows: on the first page of a visit and when the visitor presses refresh. It does not show again when moving between pages in the same visit or when using Back/Forward.
- When it hides: once the page has loaded, no sooner than about 0.7 s (so it never flickers) and no later than 4 s. If the site's JavaScript fails it still fades out by itself after 6 s, and with JavaScript turned off it never appears.
- Pure CSS animations. Motion stops for visitors who prefer reduced motion. Smaller emblem on phones.
- Measured: first page view hidden after about 1.1 s; Back/Forward and in-site navigation show no loader; no console errors.

## 4. Favicon set (assets/logo/)
The design is the centrepiece of the official logo (the tower with its globe, the college building with windows, the book and the lamp) inside a gold ring on a navy disc. The 16/32 px version is simplified to just the tower and building so it stays clear in a browser tab.

| File | Use |
|---|---|
| favicon.ico (16, 32, 48 in one file) | all browsers, also copied to the site root as `/favicon.ico` |
| favicon-mbec.svg | modern browsers (sharp at any size) |
| favicon-16x16.png, favicon-32x32.png, favicon-48x48.png | PNG tab icons |
| apple-touch-icon.png (180×180, navy background) | iPhone/iPad home screen |
| android-chrome-192x192.png, android-chrome-512x512.png, maskable-icon-512x512.png | Android / install-as-app |
| site.webmanifest | app name "MBEC", navy theme colour |

Every page's `<head>` now has one consistent set of icon links (ico, svg, 32/16 png, apple-touch, manifest), which replaces the old single graduation-cap `favicon.svg` link. The old `favicon.svg` and `mbec-logo.svg` files are kept but no longer referenced.

## Files modified
- `_build/build.py`: shared `<head>` (icons, manifest, loader script), shared loader markup, removal of the MBA entries and options, the `department-mba.html` forwarding page, the `.htaccess` redirect, and the `contact-main` class on the contact section
- `css/style.css`: loader styles (replace the old 3-line preloader rules)
- `css/components.css`: map frame aspect ratio, iframe display, contact section overflow guard
- `css/responsive.css`: map aspect ratio on tablet and phone
- `js/main.js`: loader show/hide logic (replaces the old 3-line preloader code)
- `data/departments.json`: MBA entry removed
- All generated pages, `sitemap.xml` and `.htaccess` (rebuilt)

## Files added
`assets/logo/`: favicon.ico, favicon-mbec.svg, favicon-16x16.png, favicon-32x32.png, favicon-48x48.png, apple-touch-icon.png, android-chrome-192x192.png, android-chrome-512x512.png, maskable-icon-512x512.png, site.webmanifest. Also `/favicon.ico`, `backup/removed-mba/` (MBA data kept for reference) and this report.

## Tests
- 30 pages × 4 widths: no JavaScript errors, no sideways scrolling.
- 3,589 internal links and anchors checked: 0 broken.
- Faculty: 13 department pages and 13 profile tables pass (MBA no longer listed).
- Loader scenarios: first visit, in-site navigation, reload, Back, failed JavaScript, JavaScript disabled, reduced motion, mobile.
