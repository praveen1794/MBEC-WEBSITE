# Image path validation report (after round 2)

| Check | Result |
|---|---|
| Local image references found in HTML and CSS | 269 |
| References to optimised JPG photographs | 146 |
| Remaining SVG placeholder references | 35 (no verified photo; see the summary report) |
| **Broken image references** | **0** |
| JPG files checked (opens, non-empty, JPEG, progressive, sRGB, no EXIF, no byte-identical copies) | 138, issues: **0** |
| Responsive check: every page at 1366, 1024 and 390 px, JS errors or sideways scrolling | **none** |

## Regression
- Files changed: 22.
- With image paths masked out, every changed HTML and CSS file is identical to the original, **except `about.html`**. There, six initials placeholders (`KM`, `KP`, `JS`, `SN`, `PS` in the management cards and `PS` in the Principal's message) were replaced by `<img>` portraits from mbec.ac.in, as requested to close the earlier "photo available but not placed" item. The image uses inline sizing only, and no CSS file changed for it.
- `_build/build.py`: only the lines that re-apply photo paths were appended. A full rebuild reproduces the updated pages byte for byte.
- JavaScript, layout, colours, fonts and the logo are unchanged.
