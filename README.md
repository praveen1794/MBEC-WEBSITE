# MBEC Website – Maha Barathi Engineering College

A complete, responsive website built with HTML5, CSS3, Bootstrap 5.3.8, JavaScript, Font Awesome 6.7.2, Google Fonts (Poppins + Inter), AOS, Swiper and GLightbox. All libraries load from HTTPS CDNs. No build step is needed to host it.

Brand: Navy `#203A72` · Gold `#F5B01F` · White `#FFFFFF`

## Pages (22)

| Page | File |
|---|---|
| Home | `index.html` |
| About Us (Institution, Vision & Mission, Management, Principal's Message) | `about.html` |
| Academics (Overview, Programmes, Regulations, Calendar) | `academics.html` |
| Departments overview | `departments.html` |
| CSE · AI&DS · ECE · EEE · Mechanical · Civil | `department-cse.html` … `department-civil.html` |
| Admissions (Overview, Eligibility, Procedure, Apply Now) | `admissions.html` |
| Placement (Overview, Training, Recruiters, Achievements) | `placement.html` |
| Infrastructure & Facilities (Library, Labs, Classrooms, Hostel, Transport, Sports) | `facilities.html` |
| Campus Life (Events, Clubs, Activities, Photos) | `campus-life.html` |
| Photo Gallery | `gallery.html` |
| Research & Innovation | `research.html` |
| IQAC | `iqac.html` |
| NAAC | `naac.html` |
| Mandatory Disclosure | `mandatory-disclosure.html` |
| News & Events | `news.html` |
| Contact Us (with Privacy Policy) | `contact.html` |
| Page not found | `404.html` |

## Folder structure

```
mbec-website/
├── *.html
├── css/
│   ├── style.css         tokens, base, header, hero, banners, footer
│   ├── components.css    buttons, cards, gallery, tables, forms, etc.
│   └── responsive.css    breakpoints for laptop, tablet and phone
├── js/
│   ├── main.js           header, navigation, forms, filters, map
│   ├── animations.js     AOS, counters, hero and testimonial sliders
│   └── gallery.js        GLightbox and gallery filters
├── assets/
│   ├── images/{campus,departments,facilities,events,gallery}/
│   ├── logo/             mbec-logo.svg, favicon.svg (placeholders)
│   └── documents/        put PDFs here (approvals, disclosures, NAAC)
├── sitemap.xml, robots.txt, .htaccess
└── _build/               generator scripts (not needed on the server)
```

## Uploading to HostGator (cPanel)
1. In cPanel, open **File Manager → public_html**.
2. Upload the contents of `mbec-website/` (or upload the zip and choose **Extract**).
3. `_build/` is optional on the server. `.htaccess` blocks public access to it and sets the 404 page, compression and caching.
4. After SSL is active, uncomment the two HTTPS lines in `.htaccess`.

## Editing
The header, menus and footer are shared by every page. Change them once in `_build/build.py` and run:
```
python3 _build/build.py
```
This rewrites all pages, `sitemap.xml`, `robots.txt` and `.htaccess`. If you edit an HTML file by hand, that change is overwritten the next time the generator runs.

Contact details, the TNEA code and the department list are at the top of `_build/build.py`.

## Before going live
- **Facts to verify:** NAAC accreditation, UGC 2(f) recognition and TNEA code 1430 are shown as supplied. The current mbec.ac.in homepage doesn't mention them, so check each against its certificate.
- **Contact details:** replace the phone, email and address placeholders.
- **Images:** replace every SVG placeholder in `assets/images/` and `assets/logo/` with approved photos and the official logo. Keep the same file names, or update the paths in `_build/build.py`.
- **Content:** replace every yellow "verify" note with approved content, then remove the note. This covers the vision and mission, the Principal's message, HOD details, faculty, intake, placement figures and testimonials.
- **Documents:** add PDFs to `assets/documents/` and link them in place of the `#` links on the IQAC, NAAC and Mandatory Disclosure pages.
- **Forms:** connect them to a mail handler (for example a PHP script on cPanel) by setting each form's `action`. They currently validate input and show a thank-you message only.
- **Social links:** add the real social media URLs.

## Departments & faculty (JSON data)
- Department list: `data/departments.json`. Faculty: `data/faculty/<slug>.json` (one file per department).
- To add or edit a faculty member, change the JSON file, put the photo in `assets/images/departments/<slug>/faculty/` (JPG, 4:5, about 480 × 600) and upload both. No HTML or JS changes are needed.
- Mark the head of department with `"role": "HOD"`.
- To add a new department, add it to `data/departments.json`, create `data/faculty/<slug>.json`, then run `python3 _build/build.py` to generate its page and menu entry.
- Faculty pages load JSON with `fetch()`, so preview them through a web server (`python -m http.server`), not by double-clicking the HTML.

## v4 – Maps, stock images, recruiter logos, hero particles
See `reports/MAPS-IMAGES-RECRUITERS-PARTICLES-REPORT.md` and `reports/IMAGE-CREDITS.md`.
- Google Map + directions: `MAP_*` constants and `ADDRESS` in `_build/build.py`.
- Recruiters: edit the `RECRUITERS` list in `_build/build.py` (logo file, name, display height).
- Hero particles: `js/hero-particles.js` (home page only). To switch it off, delete the `<canvas class="hero-particles">` line in build.py or remove the script tag.
- Stock images are named `stock-*.jpg`. Replace a file with a real MBEC photo of the same name and size, and no code changes are needed.

## v5 – Official logo and contact details
Logo: `assets/logo/mbec-logo-official*.png` (`LOGO` constant). Contact details: `PHONES`, `EMAIL`, `ADDRESS`, `WEBSITE` at the top of `_build/build.py`. See `reports/HEADER-FOOTER-CONTACT-REPORT.md`.

## v6 – Contact map, MBA removed, loader, favicon
See `reports/MAP-MECSE-LOADER-FAVICON-REPORT.md`. Loader: `.preloader` markup in `header()`, styles in style.css ("Page loader"), logic at the top of js/main.js. Favicons: `assets/logo/` (+ `/favicon.ico`). MBA data kept in `backup/removed-mba/`.
