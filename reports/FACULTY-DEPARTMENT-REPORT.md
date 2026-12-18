# Department & Faculty Management – implementation report

Date: 17 Dec 2026 · Source data: `popup.rar` (13 faculty JSON files and 100 photographs, supplied by MBEC). Names, AICTE numbers, AU-FIN numbers and designations are copied verbatim; nothing was invented.

## 1. Departments (14)
| Department / programme | Page | Faculty data | Faculty | Photos | HOD | Designations |
|---|---|---|---|---|---|---|
| Computer Science and Engineering | `department-cse.html` | `data/faculty/cse.json` | 19 | 19 | SASIKUMAR P | Associate Professor 1, Assistant Professor 18 |
| Electronics and Communication Engineering | `department-ece.html` | `data/faculty/ece.json` | 9 | 9 | — | Assistant Professor 9 |
| Electrical and Electronics Engineering | `department-eee.html` | `data/faculty/eee.json` | 10 | 10 | ANANDHARAJA DURAISAMY | Assistant Professor 10 |
| Mechanical Engineering | `department-mech.html` | `data/faculty/mechanical.json` | 8 | 8 | SURESH BABU K | Assistant Professor 8 |
| Civil Engineering | `department-civil.html` | `data/faculty/civil.json` | 5 | 5 | Dr.SELVAKUMAR S | Assistant Professor 5 |
| Artificial Intelligence and Data Science | `department-aids.html` | `data/faculty/ai-ds.json` | 6 | 6 | DEVI D | Assistant Professor 6 |
| M.E. VLSI Design | `department-me-vlsi-design.html` | `data/faculty/vlsi-design.json` | 4 | 4 | — | Professor 1, Assistant Professor 3 |
| M.E. Manufacturing Engineering | `department-me-manufacturing-engineering.html` | `data/faculty/manufacturing-engineering.json` | 3 | 3 | — | Principal 1, Assistant Professor 2 |
| M.E. Structural Engineering | `department-me-structural-engineering.html` | `data/faculty/structural-engineering.json` | 4 | 4 | — | Associate Professor 1, Assistant Professor 3 |
| M.E. Power Systems Engineering | `department-me-power-systems-engineering.html` | `data/faculty/power-systems-engineering.json` | 4 | 4 | — | Associate Professor 1, Assistant Professor 3 |
| M.E. Computer Science and Engineering | `department-me-cse.html` | `data/faculty/me-cse.json` | 4 | 4 | SATHYAPRAKASH P | Associate Professor 1, Assistant Professor 3 |
| Master of Business Administration (MBA) | `department-mba.html` | `data/faculty/mba.json` | 0 | 0 | — | — |
| Science and Humanities | `department-science-humanities.html` | `data/faculty/science-humanities.json` | 17 | 17 | — | Assistant Professor 17 |
| General Engineering | `department-general-engineering.html` | `data/faculty/general-engineering.json` | 7 | 7 | — | Assistant Professor 7 |

- **New pages (8):** M.E. VLSI Design, M.E. Manufacturing Engineering, M.E. Structural Engineering, M.E. Power Systems Engineering, M.E. Computer Science and Engineering, MBA, Science and Humanities, General Engineering.
- **Existing pages updated (6):** CSE, ECE, EEE, Mechanical, Civil, AI & DS. Each gets a JSON-driven faculty section, the HOD name in the sidebar and a link to its faculty profile table.
- **Two programmes not in your list:** **M.E. Computer Science and Engineering** and **General Engineering** both have real faculty data in `popup.rar`, so they are included. Remove an entry from `data/departments.json` and rebuild if they shouldn't appear.
- **Programme name:** your data labels VLSI as "M.E. VLSI Engineering". The site uses "M.E. VLSI Design", as in your request.
- **Menu:** Departments → 6 UG departments, an M.E. Programmes submenu (5), MBA, Science and Humanities, General Engineering, Faculty Profiles, All Departments.
- **Departments page:** now grouped into Undergraduate, Postgraduate, and Science, Humanities & General Engineering.

## 2. JSON data layer (no faculty data in HTML)
```
data/departments.json             department list: slug, name, level, page, faculty file, photo, summary
data/faculty/<slug>.json          one file per department (14 files)
```
Each faculty record: `sno, aicte_no, au_fin, name, designation, role, department, photo`.
`role` is `"HOD"` for the head of the department (shown first, highlighted); leave it empty otherwise.
Cards are grouped automatically by designation: HOD → Professors (incl. Principal) → Associate Professors → Assistant Professors.
**Updating:** edit the JSON file and upload it. No HTML or JavaScript changes are needed. The original supplied files are kept in `backup/faculty-source/`.

## 3. Pages and interaction
- **Department page:** a large navy HOD feature card, a gold-topped Professors group, then Associate and Assistant Professor grids (5 per row on large screens, 2 on phones). Every card shows the photo, name, designation and department.
- **Clicking a card or name** opens `faculty-profile.html?dept=<slug>#f-<sno>` with that person's row highlighted.
- **Faculty Profile page:** a table with the columns S.No | AICTE No | AU-FIN | Name | Designation | Profile Picture. It has a department switcher, a search box, a count, and a "Back to <department>" button. On phones each row becomes a stacked card.
- **Empty departments** (MBA) show "Faculty details … will be published soon". A missing photo falls back to initials.

## 4. Images
| Item | Detail |
|---|---|
| Faculty photographs optimised | **99** files (5.64 MB → 1.72 MB, 69 % smaller) |
| Format | JPG, quality 86, 4:4:4, progressive, sRGB, metadata removed; PNGs flattened onto white |
| Consistent size | 4:5 portrait frame for every photo, max 480 × 600. Scanner white borders trimmed (≤12 % a side); side or bottom crop only to reach 4:5, faces kept. **Not upscaled.** |
| Folders | `assets/images/departments/<slug>/faculty/` for all 14 slugs (MBA has none yet) |
| Naming | descriptive, lower-case, from the faculty name, e.g. `cse/faculty/sasikumar-p.jpg` |
| Lazy loading | all faculty images use `loading="lazy"` |
| Department banners and cards for new pages | M.E. VLSI → electronics lab; M.E. Manufacturing → gear hobbing machine; M.E. Structural → strength of materials lab; M.E. Power Systems → electrical machines lab; M.E. CSE → computer lab; S&H → chemistry lab (gallery: physics and chemistry labs); MBA and General Engineering → campus photos, since no department photos exist |
| Duplicates removed | none. Nothing was deleted; old placeholders are still referenced or harmless. |
| Logo | unchanged |

## 5. Missing or questionable information (please check)
- **MBA:** no faculty data was supplied, so the page shows "will be published soon".
- **HOD not identified** for ECE, Science and Humanities, General Engineering, M.E. VLSI, M.E. Manufacturing, M.E. Structural and M.E. Power Systems. HODs were taken from your photo filenames (`*_hod.jpg`): CSE Sasikumar P, AI&DS Devi D, Civil Selvakumar S, EEE Anandharaja Duraisamy, Mechanical Suresh Babu K, M.E. CSE Sathyaprakash P. Their `designation` is kept exactly as supplied (e.g. "Assistant Professor"), so please confirm.
- **Pandiyan S** appears in both ECE and EEE with the same AICTE number and AU-FIN. One photo is shared.
- **Dr. Somu K (M.E. VLSI):** AICTE number `1-3714476934` is the same as Dr. Yoganantham C's (M.E. Structural), and the AU-FIN `1-445273091` looks like an AICTE number.
- **Vignesh S (S&H)** has the same AU-FIN (`2690101980`) as Sasikumar P (CSE).
- **Jayabarathi J (EEE):** AU-FIN `271449199` has 9 digits; the others have 10.
- **`SH/image008.jpg`** is not referenced by any faculty entry, so it was not used.
- **Low-resolution photos:** 19 are under 150 px wide (e.g. 77 × 96 px). They look soft on cards. Please supply better originals: ai-ds/deepa-s.jpg, ai-ds/devi-d.jpg, ai-ds/geetha-p.jpg, cse/khadirkumar-nallathambi.jpg, cse/m-r-shifa-begum.jpg, cse/praveenkumar-g.jpg, cse/sibiya-ilanchezhian.jpg, cse/swetha-gopal.jpg, ece/murugesan-s.jpg, ece/revathi-s.jpg, eee/sureshkumar-r.jpg, general-engineering/elakkiya-s.jpg, general-engineering/shanmugapriya-m.jpg, me-cse/sathyaprakash-p.jpg, power-systems-engineering/gomathi-s.jpg, power-systems-engineering/haritha-s.jpg, power-systems-engineering/suman-m.jpg, power-systems-engineering/vasanth-m.jpg, structural-engineering/ashok-ponnuvel.jpg.
- **AI & DS:** still uses the illustrated placeholder for its department image. No verified AI & DS photo exists.
- **Vision, mission, intake and years of starting** for the new departments are placeholders, marked with yellow notes.

## 6. Files
**Added:** `data/departments.json`, `data/faculty/*.json` (14), `js/faculty.js`, `faculty-profile.html`, 8 department pages, `assets/images/departments/*/faculty/*.jpg` (99), `backup/faculty-source/*.json`.
**Modified:**
- `css/components.css` and `css/responsive.css`: faculty styles appended; existing rules untouched.
- `_build/build.py`: departments menu, department pages, Departments overview, profile page.
- 6 existing department pages and `departments.html`.
- `academics.html`, `admissions.html`: PG programmes added to the programme table and enquiry form.
- `.htaccess`: JSON MIME type, compression and 10-minute cache.
- `sitemap.xml`.
- All other pages: only the Departments menu entry changed.

## 7. Testing (local web server)
- **Department pages:** all 14 load their JSON, and the number of cards drawn equals the JSON count (100 faculty).
- **Profile tables:** all 14 have the correct row count and correct "Back to department" link.
- **Card click:** opens the profile page and highlights the right row.
- **Paths:** 0 broken links, anchors or image paths among 3,602 local references; every JSON photo path exists.
- **Responsive:** all 31 pages tested at 1366, 1024, 768 and 390 px with no script errors and no sideways scrolling.
- **Note:** `fetch()` needs a web server. It works on HostGator and with `python -m http.server`, but not when an HTML file is double-clicked; the page then shows a clear message.
