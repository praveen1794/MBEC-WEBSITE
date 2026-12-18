# MBEC website – Maps, images, recruiter logos and hero particle animation

Version 4 (builds on MBEC_Website_Faculty_v3). No pages were rebuilt or redesigned. The MBEC logo, the colour theme and the navbar/footer layout are unchanged. The only text change is the campus address (see section 1).

## 1. Google Maps
- Location confirmed against Google Maps: place "Maha Barathi Engineering College Chinnasalem", pin 11.6023555, 78.825517 (NH 79, Salem Main Road, A. Vasudevanur, Tamil Nadu 606201).
- **contact.html**: the "Show Map" button has been replaced by a live, lazy-loaded Google Map with a pin on the college:
  - Clicking anywhere on the map opens the college in Google Maps (new tab): https://www.google.com/maps/search/?api=1&query=Maha+Barathi+Engineering+College+Chinnasalem
  - A **Get Directions** button opens driving directions from the visitor's location: https://www.google.com/maps/dir/?api=1&destination=Maha+Barathi+Engineering+College,+A.+Vasudevanur,+Chinnasalem,+Tamil+Nadu+606201&travelmode=driving (tested: it resolves to the same Google place ID as the college).
  - Hover effect: the card lifts, the map dims slightly and the "Open in Google Maps" pill turns gold. Keyboard focus ring included. The map is 380 px tall on desktop and 300 px on phones, and the button goes full width on phones.
- **Home page contact section**: added a "Get directions on Google Maps" link under the campus address.
- **Official address** now used across the site (footer, top contact block, contact page): *NH-79, Salem – Chennai National Highway, A. Vasudevanur (PO), Chinnasalem (Tk), Kallakurichi (Dt) – 606 201, Tamil Nadu, India.* This replaces the placeholder "Campus address to be confirmed". The verification note on the contact page now mentions only phone and email.
- Note: the whole map works as one link to Google Maps, so visitors cannot pan or zoom inside the small map. This was a deliberate choice so that a click always opens Google Maps.

## 2. Missing / placeholder images – 20 royalty-free photos added
All placeholder SVGs in content areas are gone (0 remaining). Genuine MBEC photos were not replaced, apart from the CSE banner you asked to change. Each stock file is named `stock-*.jpg` and listed with its source in `reports/IMAGE-CREDITS.md`. These are representative images and do not show MBEC.

| Slot (pages) | New image |
|---|---|
| AI&DS department card (index, departments) | stock-aids-ai-concept-01.jpg |
| AI&DS page banner (department-aids) | banner/stock-aids-banner-ai-concept-01.jpg |
| Classrooms (index bento, facilities) | facilities/classrooms/stock-classroom-lecture-hall-01.jpg (alt text changed to "Classroom (representative image)") |
| Project Expo news card (index, campus-life, news) | events/stock-event-project-expo-01.jpg |
| Industry guest lecture (news) | events/stock-event-guest-lecture-01.jpg |
| Pongal celebrations (news) | events/stock-event-pongal-01.jpg |
| NSS special camp (news) | events/stock-event-nss-tree-planting-01.jpg |
| AI&DS gallery ×4 | analytics, robotics, dashboard, AI chip |
| CSE gallery slots 2–4 (slot 1 keeps the real graduation photo) | source code, pair programming, computer lab |
| ECE gallery slots 2–4 (slot 1 keeps the real photo) | circuit board, components, PCB close-up |
| Civil gallery slots 3–4 (slots 1–2 keep the real photos) | site engineers, reinforcement work |

Optimisation: progressive JPEG with sRGB profile and metadata removed. Content images are 1200×800 (events 1200×900) at 99–272 KB, banners are 1920 px at 199–255 KB, and gallery thumbnails are 600×400 at 28–84 KB. Every `<img>` keeps `loading="lazy"`.

## 3. CSE department banner
`department-cse.html` banner now uses `assets/images/banner/stock-cse-banner-programming-01.jpg` (1920×1280, 199 KB, programmers at code screens). The banner height, overlay, breadcrumb, title and text are unchanged. The real CSE graduation photo is still used on the CSE department cards and in the CSE gallery.

## 4. Top recruiters – 6 logos in assets/images/recruiters/
tcs.svg, infosys.svg, wipro.svg, hcltech.svg, cognizant.svg, qspiders.svg (official vector logos, transparent background; sources are in IMAGE-CREDITS.md).
- Home page "Our Recruiters" marquee: 24 cards (the 6 logos repeated 4 times so the scroll loops seamlessly; the repeats are aria-hidden).
- Placement page #recruiters grid: 6 cards in one row on desktop, 3 on tablet, 2 on phones.
- Each logo has its own display height so all six look about the same size. The existing hover effect is kept (grey to full colour, gold border, shadow) and the logo now scales up slightly on hover.
- The placement page still shows the note "Add recruiter logos only for verified drives…". Remove it once the Placement Cell confirms these six companies.

## 5. Hero particle network (home page only)
- New file `js/hero-particles.js`, loaded only on index.html with `defer`. A `<canvas class="hero-particles" aria-hidden="true">` sits inside `.hero`. The only CSS added is one rule in style.css (`position:absolute; inset:0; z-index:2; pointer-events:none`).
- What it does: white and gold glowing dots drift, nearby dots join with thin blue-tinted lines, and the dots gather towards the cursor while gold lines connect it to nearby dots. A soft gold glow follows the cursor. On touch screens it reacts to taps.
- Performance: animation starts after page load, pauses when the hero is off-screen or the tab is hidden, caps device pixel ratio at 2 and keeps speed the same at any frame rate. Particle count by width: 105 (wide desktop), 85 (desktop), 55 (tablet), 34 (phone).
- `prefers-reduced-motion`: draws one still frame and does not animate.
- Banner images, slider, text, buttons, fonts and size are unchanged. Tested: the hero size and the text/button positions are pixel-identical to v3 at 1366, 1024, 768 and 390 px wide, and the hero buttons still receive clicks.

## 6. Testing
- 31 pages × 4 widths (1366/1024/768/390): no JavaScript errors, no horizontal overflow.
- Local image references: 0 broken. Placeholder SVGs left in content: 0.
- Faculty/department tests (28) still pass.
- Particles: canvas matches hero size, frames change over time, cursor network draws gold pixels at the pointer, reduced-motion frame is static.
- Map URLs were opened in a real browser: the embed shows the pin on the college, and directions resolve to the college's Google place ID.

## Files modified / added
Modified: `_build/build.py` (address, map, recruiters, canvas + script tag), `_build/image_map.json` (new image slots), `css/style.css` (1 rule), `css/components.css` (logo image, map card, directions link), `css/responsive.css` (logo size on mobile, map on phones). All HTML pages were regenerated; non-target pages differ only in the footer address line.
Added: `js/hero-particles.js`, `assets/images/recruiters/*.svg` (6), 20 `stock-*.jpg` + 12 gallery thumbnails, `reports/IMAGE-CREDITS.md`, this report.

## Still to confirm
1. Phone (+91 00000 00000) and email (info@mbec.ac.in) are still placeholders. Public listings show 04151-256333 / 94868 77333 and mbec123@gmail.com. Confirm with the college before using them.
2. Confirm that TCS, Infosys, Wipro, HCLTech, Cognizant and QSpiders actually recruited MBEC students, then remove the placement note.
3. Replace stock photos with real MBEC photos when they are available (keep the same file names).
