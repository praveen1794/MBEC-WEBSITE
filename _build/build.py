#!/usr/bin/env python3
"""
MBEC website generator.
Shared header, navigation and footer live here once; every page is written from them.
Usage:  python3 _build/build.py          (run from the mbec-website folder)
Text marked VERIFY must be confirmed by MBEC before go-live.
"""
import pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE_URL = "https://mbec.ac.in/"
YEAR_FOUNDED_TRUST = 2007

# ---------------------------------------------------------------- facts
COLLEGE = "Maha Barathi Engineering College"
MOTTO = "Fostering Knowledge, Shaping Future"
# Official contact details (supplied by MBEC, Dec 2026)
PHONES = ["04151-256333", "04151-257333"]
PHONE = PHONES[0]
def tel(n):  # 04151-256333 -> tel:+914151256333
    return "tel:+91" + "".join(ch for ch in n if ch.isdigit()).lstrip("0")
WEBSITE = "https://www.mbec.ac.in/"
LOGO = "assets/logo/mbec-logo-official-192.png"   # official MBEC logo (assets/logo/mbec-logo-official.png = original upload)
EMAIL = "mbec123@gmail.com"
ADDRESS = "NH-79, Salem–Chennai National Highway, A. Vasudevanur, Chinnasalem (TK), Kallakurichi (DT), Tamil Nadu – 606201"
# Google Maps place: "Maha Barathi Engineering College Chinnasalem" (pin 11.6023555, 78.825517)
MAP_LAT, MAP_LNG = "11.6023555", "78.825517"
MAP_PLACE = "Maha Barathi Engineering College, A. Vasudevanur, Chinnasalem, Tamil Nadu 606201"
MAP_EMBED = f"https://maps.google.com/maps?q=Maha%20Barathi%20Engineering%20College%20Chinnasalem&amp;ll={MAP_LAT},{MAP_LNG}&amp;z=16&amp;hl=en&amp;output=embed"
MAP_OPEN = "https://www.google.com/maps/search/?api=1&amp;query=Maha+Barathi+Engineering+College+Chinnasalem"
MAP_DIR = "https://www.google.com/maps/dir/?api=1&amp;destination=Maha+Barathi+Engineering+College,+A.+Vasudevanur,+Chinnasalem,+Tamil+Nadu+606201&amp;travelmode=driving"
# Top recruiters: (logo file in assets/images/recruiters/, company name, display height px)
RECRUITERS = [("tcs.svg", "Tata Consultancy Services (TCS)", 48), ("infosys.svg", "Infosys", 34), ("wipro.svg", "Wipro", 50),
              ("hcltech.svg", "HCLTech", 24), ("cognizant.svg", "Cognizant", 28), ("qspiders.svg", "QSpiders", 50)]
def recruiter_logo(f, name, h):
    return f'<img src="assets/images/recruiters/{f}" alt="{name} logo" title="{name}" loading="lazy" decoding="async" style="--rl-h:{h}px">'
TNEA = "1430"                      # supplied by MBEC – VERIFY against TNEA list
SOCIAL = [("facebook-f", "Facebook"), ("instagram", "Instagram"), ("youtube", "YouTube"), ("linkedin-in", "LinkedIn"), ("x-twitter", "X")]

DEPTS = [
    # slug, short, full name, degree, icon, one-liner
    ("cse", "CSE", "Computer Science and Engineering", "B.E.", "fa-laptop-code",
     "Programming, algorithms, systems and software engineering for the digital economy."),
    ("aids", "AI&DS", "Artificial Intelligence and Data Science", "B.Tech.", "fa-brain",
     "Machine learning, analytics and intelligent systems built on strong mathematics."),
    ("ece", "ECE", "Electronics and Communication Engineering", "B.E.", "fa-tower-broadcast",
     "Electronics, communication systems, VLSI and embedded design."),
    ("eee", "EEE", "Electrical and Electronics Engineering", "B.E.", "fa-bolt",
     "Power systems, machines, power electronics and renewable energy."),
    ("mech", "MECH", "Mechanical Engineering", "B.E.", "fa-gears",
     "Design, thermal sciences, manufacturing and automation."),
    ("civil", "CIVIL", "Civil Engineering", "B.E.", "fa-helmet-safety",
     "Structures, surveying, geotechnics and sustainable construction."),
]

# ---------------------------------------------------------------- all departments (single source: data/departments.json)
import json as _json
DEPTDATA = _json.loads((ROOT / "data" / "departments.json").read_text(encoding="utf-8"))["departments"]
LEVELS = {"UG": "Undergraduate Programmes", "PG": "Postgraduate Programmes", "Basic": "Science, Humanities & General Engineering"}
SLUG_OF = {"cse": "cse", "aids": "ai-ds", "ece": "ece", "eee": "eee", "mech": "mechanical", "civil": "civil"}  # page slug -> data slug
PG = [d for d in DEPTDATA if d["level"] == "PG"]
OTHER = [d for d in DEPTDATA if d["level"] == "Basic"]
NEW_DEPTS = [d for d in DEPTDATA if d["slug"] not in SLUG_OF.values()]

FACILITIES = [
    ("library", "Library", "fa-book-open", "Books, journals, e-resources and quiet reading spaces."),
    ("laboratories", "Laboratories", "fa-flask", "Department laboratories for every programme."),
    ("classrooms", "Classrooms", "fa-chalkboard-user", "Spacious, well-lit classrooms and seminar halls."),
    ("hostel", "Hostel", "fa-bed", "Residential facilities for students."),
    ("transport", "Transport", "fa-bus", "College buses connecting nearby towns."),
    ("sports", "Sports", "fa-futbol", "Indoor and outdoor sports facilities."),
]

LEADERS = [  # from the current mbec.ac.in homepage
    ("Dr. Lion K. Mohan", "Chairman", "KM"),
    ("Mr. K. Palaniappan", "Vice Chairman", "KP"),
    ("Dr. J. V. Sezhiyan", "Secretary", "JS"),
    ("Mr. S. Nalliyappan", "Treasurer", "SN"),
    ("Dr. P. Saravanan", "Principal", "PS"),
]

# ---------------------------------------------------------------- navigation
NAV = [
    ("About", "about.html", [
        ("about.html#institution", "About the Institution", "fa-building-columns"),
        ("about.html#vision", "Vision and Mission", "fa-eye"),
        ("about.html#management", "Management", "fa-users"),
        ("about.html#principal", "Principal's Message", "fa-user-tie")]),
    ("Academics", "academics.html", [
        ("academics.html#overview", "Academic Overview", "fa-graduation-cap"),
        ("academics.html#regulations", "Academic Regulations", "fa-scale-balanced"),
        ("academics.html#calendar", "Academic Calendar", "fa-calendar-days"),
        ("research.html", "Research and Innovation", "fa-lightbulb")]),
    ("Departments", "departments.html",
        [(f"department-{d[0]}.html", d[2], d[4]) for d in DEPTS]
        + [("SUB:M.E. Programmes", "departments.html#pg", [(d["page"], d["name"], d["icon"]) for d in PG], "fa-graduation-cap")]
        + [(d["page"], d["name"], d["icon"]) for d in OTHER]
        + [("faculty-profile.html", "Faculty Profiles", "fa-id-card"), ("departments.html", "All Departments", "fa-table-cells-large")]),
    ("Admissions", "admissions.html", [
        ("admissions.html#overview", "Admission Overview", "fa-door-open"),
        ("admissions.html#eligibility", "Eligibility Criteria", "fa-list-check"),
        ("admissions.html#procedure", "Admission Procedure", "fa-route"),
        ("admissions.html#apply", "Apply Now", "fa-pen-to-square")]),
    ("Placement", "placement.html", [
        ("placement.html#overview", "Placement Overview", "fa-briefcase"),
        ("placement.html#training", "Training and Development", "fa-person-chalkboard"),
        ("placement.html#recruiters", "Recruiters", "fa-handshake"),
        ("placement.html#achievements", "Placement Achievements", "fa-trophy")]),
    ("Facilities", "facilities.html", [(f"facilities.html#{f[0]}", f[1], f[2]) for f in FACILITIES]),
    ("Campus Life", "campus-life.html", [
        ("campus-life.html#events", "Events", "fa-calendar-check"),
        ("campus-life.html#clubs", "Clubs", "fa-people-group"),
        ("campus-life.html#activities", "Student Activities", "fa-person-running"),
        ("gallery.html", "Photo Gallery", "fa-images"),
        ("news.html", "News and Events", "fa-newspaper")]),
    ("IQAC", "iqac.html", [
        ("iqac.html", "IQAC", "fa-award"),
        ("naac.html", "NAAC", "fa-certificate"),
        ("SUB:Mandatory Disclosure", "mandatory-disclosure.html", [
            ("mandatory-disclosure.html#aicte", "AICTE Disclosure", "fa-file-shield"),
            ("mandatory-disclosure.html#approvals", "Approval Letters", "fa-file-signature"),
            ("mandatory-disclosure.html#affiliation", "Affiliation Orders", "fa-file-contract")])]),
    ("Contact", "contact.html", None),
]

def nav_html():
    out = []
    for label, href, items in NAV:
        if not items:
            out.append(f'<li class="nav-item"><a class="nav-link" href="{href}">{label}</a></li>')
            continue
        li = []
        for it in items:
            if it[0].startswith("SUB:"):
                sub = "".join(f'<li><a class="dropdown-item" href="{h}"><i class="fa-solid {ic}"></i>{t}</a></li>' for h, t, ic in it[2])
                sub_icon = it[3] if len(it) > 3 else "fa-file-lines"
                li.append(f'<li class="dropdown-submenu"><a class="dropdown-item dropdown-toggle" href="{it[1]}" aria-expanded="false"><i class="fa-solid {sub_icon}"></i>{it[0][4:]}</a><ul class="dropdown-menu">{sub}</ul></li>')
            else:
                h, t, ic = it
                li.append(f'<li><a class="dropdown-item" href="{h}"><i class="fa-solid {ic}"></i>{t}</a></li>')
        out.append(f'''<li class="nav-item dropdown">
            <a class="nav-link dropdown-toggle" href="{href}" data-href="{href}" role="button" data-bs-toggle="dropdown" aria-expanded="false">{label}</a>
            <ul class="dropdown-menu">{"".join(li)}</ul>
          </li>''')
    return "\n          ".join(out)

# ---------------------------------------------------------------- page shell
CDN_CSS = '''  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet">
  <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css" rel="stylesheet">
  <link href="https://unpkg.com/aos@2.3.4/dist/aos.css" rel="stylesheet">'''
SWIPER_CSS = '\n  <link href="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.css" rel="stylesheet">'
GLB_CSS = '\n  <link href="https://cdn.jsdelivr.net/npm/glightbox@3.3.0/dist/css/glightbox.min.css" rel="stylesheet">'
LOCAL_CSS = '''
  <link href="css/style.css" rel="stylesheet">
  <link href="css/components.css" rel="stylesheet">
  <link href="css/responsive.css" rel="stylesheet">'''

def head(title, desc, slug, swiper=False, glb=False, extra=""):
    url = SITE_URL + ("" if slug == "index.html" else slug)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta name="theme-color" content="#203A72">
  <link rel="icon" href="assets/logo/favicon.ico" sizes="any">
  <link rel="icon" href="assets/logo/favicon-mbec.svg" type="image/svg+xml">
  <link rel="icon" href="assets/logo/favicon-32x32.png" type="image/png" sizes="32x32">
  <link rel="icon" href="assets/logo/favicon-16x16.png" type="image/png" sizes="16x16">
  <link rel="apple-touch-icon" href="assets/logo/apple-touch-icon.png" sizes="180x180">
  <link rel="manifest" href="assets/logo/site.webmanifest">
  {LOADER_HEAD_JS}
{CDN_CSS}{SWIPER_CSS if swiper else ""}{GLB_CSS if glb else ""}{LOCAL_CSS}{extra}
</head>'''

LOADER_HEAD_JS = '<script>/* MBEC loader: show on the first page of a visit and on reload only */(function(){try{var d=document.documentElement,n=performance.getEntriesByType&&performance.getEntriesByType("navigation")[0];if(!sessionStorage.getItem("mbec-visit")||(n&&n.type==="reload"))d.classList.add("show-loader");sessionStorage.setItem("mbec-visit","1")}catch(e){}})();</script>'

def header():
    social = "".join(f'<a href="#" aria-label="MBEC on {n}"><i class="fa-brands fa-{i}"></i></a>' for i, n in SOCIAL)
    return f'''
<body>
<div class="preloader" aria-hidden="true">
  <div class="pl-inner">
    <div class="pl-emblem">
      <svg class="pl-ring" viewBox="0 0 120 120"><circle class="pl-track" cx="60" cy="60" r="56"/><circle class="pl-arc" cx="60" cy="60" r="56"/></svg>
      <span class="pl-orbit"><i></i><i></i><i></i></span>
      <img src="{LOGO}" alt="" width="112" height="112">
    </div>
    <p class="pl-name">Maha Barathi Engineering College</p>
    <p class="pl-tag">Excellence in Engineering Education</p>
    <div class="pl-progress"><span></span></div>
  </div>
</div>
<a class="skip-link" href="#main">Skip to main content</a>

<!-- ===== Top bar ===== -->
<div class="topbar py-2">
  <div class="container d-flex flex-wrap align-items-center justify-content-between gap-2">
    <div class="d-flex flex-wrap align-items-center gap-3">
      <a class="tb-item" href="{tel(PHONE)}"><i class="fa-solid fa-phone"></i>{PHONE}</a>
      <a class="tb-item tb-hide-sm" href="mailto:{EMAIL}"><i class="fa-solid fa-envelope"></i>{EMAIL}</a>
      <a class="tb-item tb-hide-sm" href="{MAP_OPEN}" target="_blank" rel="noopener"><i class="fa-solid fa-location-dot"></i>Chinnasalem, Tamil Nadu</a>
    </div>
    <div class="d-flex align-items-center gap-3">
      <span class="tb-code">TNEA Code: {TNEA}</span>
      <div class="social d-none d-md-flex gap-1">{social}</div>
    </div>
  </div>
</div>

<!-- ===== Header & navigation ===== -->
<header class="site-header">
  <div class="brandbar">
    <div class="container d-flex align-items-center justify-content-between gap-3">
      <a class="brand" href="index.html" aria-label="Maha Barathi Engineering College – Home">
        <img class="brand-logo" src="{LOGO}" alt="Maha Barathi Engineering College logo" width="64" height="64">
        <span><span class="brand-name">MAHA BARATHI<br class="d-sm-none"> ENGINEERING COLLEGE</span>
        <span class="brand-tag">Approved by AICTE · Affiliated to Anna University · NAAC Accredited</span></span>
      </a>
      <div class="brand-actions d-none d-xl-flex align-items-center gap-4">
        <div class="ba-item"><span class="ba-icon"><i class="fa-solid fa-phone-volume"></i></span><span><small>Admission Helpline</small><a href="{tel(PHONE)}">{PHONE}</a></span></div>
        <div class="ba-item"><span class="ba-icon"><i class="fa-solid fa-hashtag"></i></span><span><small>TNEA Counselling Code</small><strong>{TNEA}</strong></span></div>
        <a class="btn btn-gold" href="admissions.html#apply"><i class="fa-solid fa-paper-plane"></i>Apply Now</a>
      </div>
      <button class="navbar-toggler d-xl-none" type="button" data-bs-toggle="collapse" data-bs-target="#mainNav" aria-controls="mainNav" aria-expanded="false" aria-label="Toggle navigation">
        <span class="toggler-bars"><span></span><span></span><span></span></span>
      </button>
    </div>
  </div>
  <nav class="navbar navbar-expand-xl mainbar" aria-label="Main navigation">
    <div class="container">
      <div class="collapse navbar-collapse" id="mainNav">
        <ul class="navbar-nav w-100 justify-content-xl-between">
          <li class="nav-item"><a class="nav-link" href="index.html"><i class="fa-solid fa-house d-none d-xl-inline"></i><span class="d-xl-none">Home</span><span class="visually-hidden d-none d-xl-inline">Home</span></a></li>
          {nav_html()}
          <li class="nav-item d-xl-none"><a class="btn btn-gold nav-cta" href="admissions.html#apply"><i class="fa-solid fa-paper-plane"></i>Apply Now</a></li>
        </ul>
      </div>
    </div>
  </nav>
</header>
'''

def footer(swiper=False, glb=False, fac=False, particles=False):
    social = "".join(f'<a href="#" aria-label="MBEC on {n}"><i class="fa-brands fa-{i}"></i></a>' for i, n in SOCIAL)
    dept_links = "".join(f'<li><a href="department-{d[0]}.html"><i class="fa-solid fa-chevron-right"></i>{d[2]}</a></li>' for d in DEPTS)
    scripts = '<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js"></script>\n'
    scripts += '<script src="https://unpkg.com/aos@2.3.4/dist/aos.js"></script>\n'
    if swiper: scripts += '<script src="https://cdn.jsdelivr.net/npm/swiper@11/swiper-bundle.min.js"></script>\n'
    if glb: scripts += '<script src="https://cdn.jsdelivr.net/npm/glightbox@3.3.0/dist/js/glightbox.min.js"></script>\n'
    scripts += '<script src="js/main.js"></script>\n<script src="js/animations.js"></script>\n'
    if glb: scripts += '<script src="js/gallery.js"></script>\n'
    if fac: scripts += '<script src="js/faculty.js"></script>\n'
    if particles: scripts += '<script src="js/hero-particles.js" defer></script>\n'
    return f'''
<!-- ===== Footer ===== -->
<footer class="site-footer">
  <div class="container">
    <div class="footer-cta" data-aos="fade-up">
      <div class="row align-items-center g-3">
        <div class="col-lg-8"><h2>Admissions open for 2027–28</h2><p>Begin your engineering journey at MBEC. TNEA Counselling Code: <strong>{TNEA}</strong></p></div>
        <div class="col-lg-4 text-lg-end"><a href="admissions.html#apply" class="btn btn-navy btn-lg">Apply Now <i class="fa-solid fa-arrow-right"></i></a></div>
      </div>
    </div>
  </div>
  <div class="footer-main">
    <div class="container">
      <div class="row g-4 g-lg-5">
        <div class="col-lg-4">
          <a href="index.html" class="footer-brand d-flex align-items-center gap-3 mb-3" aria-label="Maha Barathi Engineering College – Home"><img class="brand-logo" src="{LOGO}" alt="Maha Barathi Engineering College logo" width="72" height="72" loading="lazy"><span class="brand-name">MAHA BARATHI<br>ENGINEERING COLLEGE</span></a>
          <p class="mb-3">Approved by AICTE, New Delhi and affiliated to Anna University, Chennai. <em>“{MOTTO}.”</em></p>
          <div class="social d-flex gap-2">{social}</div>
        </div>
        <div class="col-6 col-lg-2">
          <h3>Quick Links</h3>
          <ul class="list-unstyled footer-links">
            <li><a href="about.html"><i class="fa-solid fa-chevron-right"></i>About MBEC</a></li>
            <li><a href="admissions.html"><i class="fa-solid fa-chevron-right"></i>Admissions</a></li>
            <li><a href="placement.html"><i class="fa-solid fa-chevron-right"></i>Placement</a></li>
            <li><a href="facilities.html"><i class="fa-solid fa-chevron-right"></i>Facilities</a></li>
            <li><a href="iqac.html"><i class="fa-solid fa-chevron-right"></i>IQAC</a></li>
            <li><a href="mandatory-disclosure.html"><i class="fa-solid fa-chevron-right"></i>Mandatory Disclosure</a></li>
          </ul>
        </div>
        <div class="col-6 col-lg-3">
          <h3>Departments</h3>
          <ul class="list-unstyled footer-links">{dept_links}</ul>
        </div>
        <div class="col-lg-3">
          <h3>Contact</h3>
          <address class="footer-contact-wrap mb-0">
          <ul class="list-unstyled footer-contact">
            <li><i class="fa-solid fa-building-columns"></i><span><strong class="fc-name">{COLLEGE}</strong>{ADDRESS}</span></li>
            <li><i class="fa-solid fa-phone"></i><span>{"<br>".join(f'<a href="{tel(x)}">{x}</a>' for x in PHONES)}</span></li>
            <li><i class="fa-solid fa-envelope"></i><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><i class="fa-solid fa-globe"></i><a href="{WEBSITE}" target="_blank" rel="noopener">www.mbec.ac.in</a></li>
            <li><i class="fa-solid fa-location-dot"></i><a href="{MAP_OPEN}" target="_blank" rel="noopener">View on Google Maps</a></li>
            <li><i class="fa-solid fa-clock"></i><span>Mon – Sat: 9:00 AM – 5:00 PM</span></li>
          </ul>
          </address>
        </div>
      </div>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="container d-flex flex-wrap justify-content-between gap-2">
      <span>© <span data-year></span> {COLLEGE}. All rights reserved.</span>
      <span><a href="contact.html#privacy">Privacy Policy</a> · <a href="mandatory-disclosure.html">Mandatory Disclosure</a> · <a href="sitemap.xml">Sitemap</a></span>
    </div>
  </div>
</footer>

<button class="back-to-top" type="button" aria-label="Back to top">
  <svg viewBox="0 0 50 50" aria-hidden="true"><circle cx="25" cy="25" r="23"/></svg><i class="fa-solid fa-arrow-up"></i>
</button>

{scripts}</body>
</html>
'''

# ---------------------------------------------------------------- helpers
def verify(text):
    return f'<p class="verify-note"><i class="fa-solid fa-circle-info"></i><span>{text}</span></p>'

def banner(title, lead, crumbs, img="assets/images/campus/campus-1.svg"):
    bc = '<li class="breadcrumb-item"><a href="index.html">Home</a></li>'
    for h, t in crumbs[:-1]:
        bc += f'<li class="breadcrumb-item"><a href="{h}">{t}</a></li>'
    bc += f'<li class="breadcrumb-item active" aria-current="page">{crumbs[-1][1]}</li>'
    return f'''<section class="page-banner" style="background-image:url('{img}')">
    <div class="container" data-aos="fade-up">
      <nav aria-label="breadcrumb"><ol class="breadcrumb">{bc}</ol></nav>
      <h1>{title}</h1>
      <p>{lead}</p>
    </div>
  </section>'''

def subnav(items):
    links = "".join(f'<li class="nav-item"><a class="nav-link" href="#{i}">{t}</a></li>' for i, t in items)
    return f'<nav class="subnav" aria-label="On this page"><div class="container"><ul class="nav">{links}</ul></div></nav>'

def title(eyebrow, text, lead="", center=False, light=False):
    c = " text-center" if center else ""
    l = f'<p class="section-lead">{lead}</p>' if lead else ""
    return f'<div class="mb-5{c}" data-aos="fade-up"><span class="eyebrow">{eyebrow}</span><h2 class="section-title">{text}</h2>{l}</div>'

def info_card(icon, h, p, delay=0, cols="col-md-6 col-lg-4"):
    return f'<div class="{cols}" data-aos="fade-up" data-aos-delay="{delay}"><div class="info-card"><div class="ic-icon"><i class="fa-solid {icon}"></i></div><h3>{h}</h3><p>{p}</p></div></div>'

def table(headers, rows, tid=""):
    th = "".join(f'<th scope="col">{h}</th>' for h in headers)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    i = f' id="{tid}"' if tid else ""
    return f'<div class="data-table table-responsive"><table class="table table-hover"{i}><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

DOC = '<a href="#" class="doc-btn"><i class="fa-solid fa-file-pdf"></i>View PDF</a>'
PAGES = []

def write(slug, title_, desc, main, swiper=False, glb=False, fac=False):
    html = head(title_, desc, slug, swiper, glb) + header() + f'\n<main id="main">\n{main}\n</main>\n' + footer(swiper, glb, fac)
    (ROOT / slug).write_text(html, encoding="utf-8")
    PAGES.append(slug)

T = f" | {COLLEGE} (MBEC)"
years = datetime.date.today().year - YEAR_FOUNDED_TRUST

# ================================================================ HOME
slides = [
    ("campus-1", "Admissions Open 2027–28", 'Engineering the <em>future</em>, one graduate at a time.', "Undergraduate engineering programmes on a 16-acre campus, approved by AICTE and affiliated to Anna University."),
    ("campus-2", MOTTO, 'Where knowledge meets <em>purpose.</em>', "Strong fundamentals, hands-on laboratories and a supportive community of teachers and learners."),
    ("campus-3", f"TNEA Counselling Code {TNEA}", 'Your <em>career</em> starts on our campus.', "Training and placement assistance that prepares every student for industry and higher studies."),
]
hero_slides = "".join(f'''
        <div class="swiper-slide">
          <div class="hero-slide">
            <div class="hero-bg" style="background-image:url('assets/images/campus/{img}.svg')" role="img" aria-label="MBEC campus"></div>
            <div class="container">
              <div class="hero-content">
                <span class="hero-badge" data-hero-anim><i class="fa-solid fa-star"></i>{badge}</span>
                <{"h1" if i == 0 else "h2"} class="hero-title" data-hero-anim>{h}</{"h1" if i == 0 else "h2"}>
                <p data-hero-anim>{p}</p>
                <div class="d-flex flex-wrap gap-3" data-hero-anim>
                  <a href="admissions.html#apply" class="btn btn-gold btn-lg">Apply Now <i class="fa-solid fa-arrow-right"></i></a>
                  <a href="departments.html" class="btn btn-outline-white btn-lg"><i class="fa-solid fa-compass"></i>Explore Programmes</a>
                </div>
              </div>
            </div>
          </div>
        </div>''' for i, (img, badge, h, p) in enumerate(slides))

highlights = [("fa-building-columns", "AICTE Approved", "Approved by AICTE, New Delhi"),
              ("fa-graduation-cap", "Anna University", "Affiliated to Anna University, Chennai"),
              ("fa-award", "NAAC Accredited", "Accredited by NAAC"),
              ("fa-certificate", "UGC 2(f)", "Recognised under Section 2(f) of UGC")]
hl_html = "".join(f'<div class="col-md-6 col-lg-3"><div class="highlight-item"><div class="hl-icon"><i class="fa-solid {i}"></i></div><div><h3>{h}</h3><p>{p}</p></div></div></div>' for i, h, p in highlights)

dept_cards = "".join(f'''<div class="col-md-6 col-lg-4" data-aos="fade-up" data-aos-delay="{(k % 3) * 100}">
          <a class="dept-card" href="department-{s}.html">
            <img src="assets/images/departments/{s}.svg" alt="{n} department" loading="lazy">
            <div class="dept-body"><span class="dept-code">{deg} {short}</span><h3>{n}</h3><p>{blurb}</p><span class="dept-more">Explore department <i class="fa-solid fa-arrow-right"></i></span></div>
          </a></div>''' for k, (s, short, n, deg, ic, blurb) in enumerate(DEPTS))

why = [("fa-user-graduate", "Experienced faculty", "Committed teachers who mentor students through academics and projects."),
       ("fa-flask-vial", "Hands-on laboratories", "Department laboratories that turn theory into practice."),
       ("fa-briefcase", "Placement assistance", "100% placement assistance through training and campus recruitment."),
       ("fa-tree-city", "16-acre green campus", "A calm, spacious campus designed for focused learning."),
       ("fa-hand-holding-heart", "Holistic development", "Clubs, sports, NSS and events that build confidence and character."),
       ("fa-bus", "Hostel & transport", "Residential and transport facilities for students' convenience.")]
why_html = "".join(f'<div class="col-md-6 col-lg-4" data-aos="fade-up" data-aos-delay="{(k % 3) * 100}"><div class="feature"><div class="f-icon"><i class="fa-solid {i}"></i></div><h3>{h}</h3><p>{p}</p></div></div>' for k, (i, h, p) in enumerate(why))

bento_layout = ["span-2 row-2", "", "", "span-2", "span-2", "span-2"]
bento = "".join(f'<a class="bento-item {bento_layout[k]}" href="facilities.html#{s}" data-aos="zoom-in" data-aos-delay="{k * 60}"><img src="assets/images/facilities/{s}.svg" alt="{n} at MBEC" loading="lazy"><div class="b-body"><span class="b-icon"><i class="fa-solid {ic}"></i></span><div><h3>{n}</h3><small>{d}</small></div></div></a>' for k, (s, n, ic, d) in enumerate(FACILITIES))

gal_cls = ["tall", "", "wide", "", "", "tall", "", "wide"]
gal_grp = ["campus", "events", "campus", "labs", "events", "campus", "sports", "labs"]
gallery = "".join(f'<a href="assets/images/gallery/gallery-{i}.svg" class="g-item glightbox {gal_cls[i-1]}" data-group="{gal_grp[i-1]}" data-gallery="home" data-aos="fade-up" data-aos-delay="{(i % 4) * 80}"><img src="assets/images/gallery/gallery-{i}.svg" alt="MBEC campus photo {i}" loading="lazy"></a>' for i in range(1, 9))

announcements = [("2026-12-01", "01 Dec 2026", "Admissions open for B.E. / B.Tech. 2027–28", True), ("2026-12-05", "05 Dec 2026", "End-semester examination timetable published", True),
                 ("2026-11-20", "20 Nov 2026", "AICTE Mandatory Disclosure updated", False), ("2026-11-10", "10 Nov 2026", "Scholarship application window open", False),
                 ("2026-11-02", "02 Nov 2026", "Placement training programme for final-year students", False)]
ann_items = "".join(f'<li><time datetime="{iso}">{d}</time>{"<span class=tag-new>NEW</span>" if new else ""}<a href="news.html">{t}</a></li>' for iso, d, t, new in announcements)

news = [("event-1", "28", "Feb 2026", "Events", "Annual Day 2026 celebrated with cultural programmes"),
        ("event-2", "26", "Sep 2025", "Academics", "Project Expo showcases student innovation"),
        ("event-3", "05", "Feb 2026", "Sports", "Students participate in the zonal sports meet")]
news_cards = "".join(f'<div class="col-md-6 col-xl-4" data-aos="fade-up" data-aos-delay="{k * 100}"><article class="news-card"><div class="nc-img"><img src="assets/images/events/{img}.svg" alt="{t}" loading="lazy"><div class="nc-date"><strong>{d}</strong><span>{m}</span></div></div><div class="nc-body"><span class="nc-cat">{c}</span><h3><a href="news.html">{t}</a></h3><a class="link-arrow" href="news.html">Read more <i class="fa-solid fa-arrow-right"></i></a></div></article></div>' for k, (img, d, m, c, t) in enumerate(news))

home_news = "".join(f'<div class="col-md-6" data-aos="fade-up" data-aos-delay="{k * 100}"><article class="news-card"><div class="nc-img"><img src="assets/images/events/{img}.svg" alt="{t}" loading="lazy"><div class="nc-date"><strong>{d}</strong><span>{m}</span></div></div><div class="nc-body"><span class="nc-cat">{c}</span><h3><a href="news.html">{t}</a></h3><a class="link-arrow" href="news.html">Read more <i class="fa-solid fa-arrow-right"></i></a></div></article></div>' for k, (img, d, m, c, t) in enumerate(news[:2]))
testis = [("Student name", "B.E. CSE · Batch to confirm", "SN"), ("Student name", "B.Tech. AI&DS · Batch to confirm", "SN"), ("Alumni name", "B.E. ECE · Batch to confirm", "AN"), ("Parent name", "Parent of a B.E. student", "PN")]
testi_slides = "".join(f'<div class="swiper-slide"><div class="testimonial"><i class="fa-solid fa-quote-right quote-icon"></i><div class="stars"><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i></div><p>Approved testimonial text will appear here, published with the person’s written consent.</p><div class="t-person"><span class="t-avatar">{a}</span><div><strong>{n}</strong><small>{r}</small></div></div></div></div>' for n, r, a in testis)

home = f'''
  <!-- ===== Hero slider ===== -->
  <section class="hero" aria-label="Welcome to MBEC">
    <div class="swiper hero-swiper">
      <div class="swiper-wrapper">{hero_slides}
      </div>
    </div>
    <canvas class="hero-particles" aria-hidden="true"></canvas>
    <div class="container position-relative h-0">
      <div class="swiper-pagination"></div>
      <div class="hero-controls"><button class="hero-nav hero-prev" aria-label="Previous slide"><i class="fa-solid fa-arrow-left"></i></button><button class="hero-nav hero-next" aria-label="Next slide"><i class="fa-solid fa-arrow-right"></i></button></div>
    </div>
  </section>

  <!-- ===== Highlights ===== -->
  <section class="highlights" aria-label="Approvals and recognition">
    <div class="container"><div class="highlight-bar" data-aos="fade-up"><div class="row g-0">{hl_html}</div></div>
    {verify("NAAC accreditation, UGC 2(f) recognition and TNEA code " + TNEA + " are shown as supplied by MBEC. Confirm with the certificates before going live.")}</div>
  </section>

  <!-- ===== About ===== -->
  <section class="section" id="about">
    <div class="container">
      <div class="row align-items-center g-4 g-lg-5">
        <div class="col-lg-6" data-aos="fade-right">
          <div class="about-collage">
            <span class="dots" aria-hidden="true"></span>
            <div class="img-main"><img src="assets/images/campus/about-1.svg" alt="MBEC academic block"></div>
            <div class="img-sub"><img src="assets/images/campus/about-2.svg" alt="Students in a classroom at MBEC"></div>
            <div class="exp-badge"><strong>{years}+</strong><span>Years of<br>Excellence</span></div>
          </div>
        </div>
        <div class="col-lg-6" data-aos="fade-left">
          <span class="eyebrow">About MBEC</span>
          <h2 class="section-title">Shaping engineers for a <span>changing world</span></h2>
          <p class="section-lead">{COLLEGE} is run by the Maha Barathi Educational Trust, founded in {YEAR_FOUNDED_TRUST}. The college is approved by AICTE, New Delhi and affiliated to Anna University, Chennai.</p>
          <p>Spread across a 16-acre campus, MBEC offers undergraduate engineering programmes that combine sound fundamentals with practical laboratory work, industry-oriented training and the values that make good professionals.</p>
          <p class="motto">“{MOTTO}”</p>
          <ul class="check-list">
            <li><i class="fa-solid fa-circle-check"></i>AICTE approved programmes</li>
            <li><i class="fa-solid fa-circle-check"></i>Anna University curriculum</li>
            <li><i class="fa-solid fa-circle-check"></i>100% placement assistance</li>
            <li><i class="fa-solid fa-circle-check"></i>Hostel and transport facilities</li>
          </ul>
          <div class="d-flex flex-wrap gap-3 mt-4">
            <a href="about.html" class="btn btn-navy">Discover MBEC <i class="fa-solid fa-arrow-right"></i></a>
            <a href="about.html#principal" class="btn btn-outline-navy">Principal's Message</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ===== Statistics ===== -->
  <section class="stats section-sm" aria-label="MBEC at a glance">
    <div class="container">
      <div class="row g-4">
        <div class="col-6 col-lg-3" data-aos="fade-up"><div class="stat"><div class="stat-icon"><i class="fa-solid fa-hourglass-half"></i></div><div class="stat-number" data-counter="{years}" data-suffix="+">0</div><div class="stat-label">Years of Excellence</div></div></div>
        <div class="col-6 col-lg-3" data-aos="fade-up" data-aos-delay="100"><div class="stat"><div class="stat-icon"><i class="fa-solid fa-tree"></i></div><div class="stat-number" data-counter="16">0</div><div class="stat-label">Acre Campus</div></div></div>
        <div class="col-6 col-lg-3" data-aos="fade-up" data-aos-delay="200"><div class="stat"><div class="stat-icon"><i class="fa-solid fa-layer-group"></i></div><div class="stat-number" data-counter="6">0</div><div class="stat-label">UG Programmes</div></div></div>
        <div class="col-6 col-lg-3" data-aos="fade-up" data-aos-delay="300"><div class="stat"><div class="stat-icon"><i class="fa-solid fa-briefcase"></i></div><div class="stat-number" data-counter="100" data-suffix="%">0</div><div class="stat-label">Placement Assistance</div></div></div>
      </div>
    </div>
  </section>

  <!-- ===== Departments ===== -->
  <section class="section bg-soft" id="departments">
    <div class="container">
      <div class="d-flex flex-wrap justify-content-between align-items-end gap-3 mb-5" data-aos="fade-up">
        <div><span class="eyebrow">Our Departments</span><h2 class="section-title mb-0">Programmes built for <span>tomorrow</span></h2></div>
        <a href="departments.html" class="btn btn-outline-navy">All Departments <i class="fa-solid fa-arrow-right"></i></a>
      </div>
      <div class="row g-4">{dept_cards}</div>
    </div>
  </section>

  <!-- ===== Why choose ===== -->
  <section class="section bg-navy" id="why">
    <div class="container">
      {title("Why Choose MBEC", "An environment designed for <span>your success</span>", "What students and parents value most about learning at MBEC.", center=True)}
      <div class="row g-4">{why_html}</div>
    </div>
  </section>

  <!-- ===== Placement ===== -->
  <section class="section" id="placement">
    <div class="container">
      <div class="row g-4 g-lg-5 align-items-center">
        <div class="col-lg-6" data-aos="fade-right">
          <span class="eyebrow">Training & Placement</span>
          <h2 class="section-title">From classroom to <span>career</span></h2>
          <p class="section-lead">The Training and Placement Cell prepares students for recruitment from the first year, with aptitude, communication and technical training, internships and campus drives.</p>
          <a href="placement.html" class="btn btn-navy mt-2">Placement Details <i class="fa-solid fa-arrow-right"></i></a>
        </div>
        <div class="col-lg-6" data-aos="fade-left">
          <div class="placement-panel">
            <div class="pp-stat"><span class="num">100%</span><span class="lbl">Placement assistance for eligible students</span></div>
            <div class="pp-stat"><span class="num"><i class="fa-solid fa-person-chalkboard"></i></span><span class="lbl">Aptitude, soft-skills and technical training</span></div>
            <div class="pp-stat"><span class="num"><i class="fa-solid fa-building"></i></span><span class="lbl">Internships and industry interaction</span></div>
            {verify("Year-wise placement figures will be published here only after the Placement Cell approves them.")}
          </div>
        </div>
      </div>
      <div class="mt-5" data-aos="fade-up">
        <p class="text-center fw-semibold text-uppercase small mb-3" style="letter-spacing:.14em;color:var(--muted)">Our Recruiters</p>
        <div class="marquee"><div class="marquee-track">{"".join(f'<div class="logo-chip"{"" if i < len(RECRUITERS) else ' aria-hidden="true"'}>{recruiter_logo(*RECRUITERS[i % len(RECRUITERS)])}</div>' for i in range(4 * len(RECRUITERS)))}</div></div>
      </div>
    </div>
  </section>

  <!-- ===== Infrastructure ===== -->
  <section class="section bg-soft" id="infrastructure">
    <div class="container">
      {title("Infrastructure", "Facilities that support <span>every learner</span>", "A campus built for learning, living and growing.", center=True)}
      <div class="bento">{bento}</div>
    </div>
  </section>

  <!-- ===== Gallery ===== -->
  <section class="section" id="gallery">
    <div class="container">
      <div class="d-flex flex-wrap justify-content-between align-items-end gap-3 mb-5" data-aos="fade-up">
        <div><span class="eyebrow">Campus Gallery</span><h2 class="section-title mb-0">Life at <span>MBEC</span></h2></div>
        <div class="gallery-filter" role="group" aria-label="Filter gallery" data-gallery-filter="#homeGallery">
          <button class="active" data-filter="all" aria-pressed="true">All</button><button data-filter="campus" aria-pressed="false">Campus</button><button data-filter="events" aria-pressed="false">Events</button><button data-filter="labs" aria-pressed="false">Labs</button><button data-filter="sports" aria-pressed="false">Sports</button>
        </div>
      </div>
      <div class="gallery-grid" id="homeGallery">{gallery}</div>
      <div class="text-center mt-5"><a href="gallery.html" class="btn btn-outline-navy">View Full Gallery <i class="fa-solid fa-arrow-right"></i></a></div>
    </div>
  </section>

  <!-- ===== Announcements & news ===== -->
  <section class="section bg-soft" id="news">
    <div class="container">
      {title("Stay Updated", "Announcements, news <span>&amp; events</span>")}
      <div class="row g-4">
        <div class="col-lg-4" data-aos="fade-up">
          <div class="announce-box">
            <div class="d-flex justify-content-between align-items-center mb-2"><h3 class="mb-0"><i class="fa-solid fa-bullhorn"></i>Announcements</h3><button class="btn btn-sm btn-outline-white px-2 py-1" data-pause-target="#annScroll" aria-pressed="false"><i class="fa-solid fa-pause"></i><span class="visually-hidden">Pause</span></button></div>
            <div class="announce-scroll" id="annScroll"><ul class="announce-list">{ann_items}{ann_items.replace('<li>', '<li aria-hidden="true">')}</ul></div>
            <a href="news.html" class="link-arrow mt-3" style="color:var(--gold)">All announcements <i class="fa-solid fa-arrow-right"></i></a>
          </div>
        </div>
        <div class="col-lg-8"><div class="row g-4">{home_news}</div></div>
      </div>
    </div>
  </section>

  <!-- ===== Testimonials ===== -->
  <section class="section" id="testimonials">
    <div class="container">
      {title("Testimonials", "Voices of the <span>MBEC family</span>", center=True)}
      <div class="swiper testi-swiper" data-aos="fade-up"><div class="swiper-wrapper">{testi_slides}</div><div class="swiper-pagination"></div></div>
      {verify("Testimonials are placeholders. Publish real quotes only with written consent from the student, alumnus or parent.")}
    </div>
  </section>

  <!-- ===== Contact ===== -->
  <section class="section bg-soft" id="contact">
    <div class="container">
      <div class="contact-card" data-aos="fade-up">
        <div class="row g-0">
          <div class="col-lg-5">
            <div class="contact-info">
              <span class="eyebrow">Get in Touch</span>
              <h3 class="mb-4">We'd love to hear from you</h3>
              <div class="ci-item"><span class="ci-icon"><i class="fa-solid fa-location-dot"></i></span><div><strong>Campus</strong>{ADDRESS}<a class="ci-map-link" href="{MAP_DIR}" target="_blank" rel="noopener"><i class="fa-solid fa-diamond-turn-right"></i> Get directions on Google Maps</a></div></div>
              <div class="ci-item"><span class="ci-icon"><i class="fa-solid fa-phone"></i></span><div><strong>Phone</strong><a href="{tel(PHONE)}">{PHONE}</a></div></div>
              <div class="ci-item"><span class="ci-icon"><i class="fa-solid fa-envelope"></i></span><div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
              <div class="ci-item"><span class="ci-icon"><i class="fa-solid fa-hashtag"></i></span><div><strong>TNEA Counselling Code</strong>{TNEA}</div></div>
            </div>
          </div>
          <div class="col-lg-7">
            <form class="contact-form needs-validation" novalidate>
              <h3 class="mb-4">Admission Enquiry</h3>
              <div class="row g-3">
                <div class="col-md-6"><label class="form-label" for="hName">Full name</label><input class="form-control" id="hName" required autocomplete="name"><div class="invalid-feedback">Please enter your name.</div></div>
                <div class="col-md-6"><label class="form-label" for="hPhone">Mobile number</label><input class="form-control" id="hPhone" type="tel" pattern="[6-9][0-9]{{9}}" required autocomplete="tel"><div class="invalid-feedback">Enter a valid 10-digit mobile number.</div></div>
                <div class="col-md-6"><label class="form-label" for="hEmail">Email</label><input class="form-control" id="hEmail" type="email" autocomplete="email"></div>
                <div class="col-md-6"><label class="form-label" for="hProg">Programme</label><select class="form-select" id="hProg" required><option value="">Choose…</option>{"".join(f"<option>{d[3]} {d[2]}</option>" for d in DEPTS)}</select><div class="invalid-feedback">Please choose a programme.</div></div>
                <div class="col-12"><label class="form-label" for="hMsg">Message</label><textarea class="form-control" id="hMsg" rows="3"></textarea></div>
                <div class="col-12"><div class="form-check"><input class="form-check-input" type="checkbox" id="hConsent" required><label class="form-check-label small" for="hConsent">I agree that MBEC may use these details only to respond to my enquiry.</label><div class="invalid-feedback">Please give consent to continue.</div></div></div>
                <div class="col-12"><button class="btn btn-gold btn-lg" type="submit">Send Enquiry <i class="fa-solid fa-paper-plane"></i></button></div>
                <div class="col-12"><div class="alert alert-success d-none form-success mb-0" role="status" tabindex="-1">Thank you! Our admission team will contact you shortly.</div></div>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>
  </section>'''
ld = '\n  <script type="application/ld+json">{"@context":"https://schema.org","@type":"CollegeOrUniversity","name":"Maha Barathi Engineering College","alternateName":"MBEC","url":"https://mbec.ac.in/","slogan":"' + MOTTO + '"}</script>'
html = head(f"{COLLEGE} (MBEC) | AICTE Approved · Anna University Affiliated", f"{COLLEGE} (MBEC) – AICTE approved, Anna University affiliated engineering college. Admissions 2027–28 open. TNEA Code {TNEA}.", "index.html", True, True, ld) + header() + f'\n<main id="main">\n{home}\n</main>\n' + footer(True, True, particles=True)
(ROOT / "index.html").write_text(html, encoding="utf-8"); PAGES.append("index.html")

# ================================================================ ABOUT
leaders = "".join(f'<div class="col-sm-6 col-lg" data-aos="fade-up" data-aos-delay="{k * 80}"><div class="leader-card"><div class="lc-photo">{ini}<small>Photo to be added</small></div><div class="lc-body"><h3>{n}</h3><span class="role">{r}</span></div></div></div>' for k, (n, r, ini) in enumerate(LEADERS))
about = banner("About MBEC", f"Run by the Maha Barathi Educational Trust since {YEAR_FOUNDED_TRUST}. Approved by AICTE and affiliated to Anna University.", [("about.html", "About Us")]) + subnav([("institution", "About the Institution"), ("vision", "Vision and Mission"), ("management", "Management"), ("principal", "Principal's Message")]) + f'''
  <section class="section" id="institution">
    <div class="container"><div class="row g-4 g-lg-5 align-items-center">
      <div class="col-lg-6" data-aos="fade-right"><div class="content-img" style="aspect-ratio:4/3"><img src="assets/images/campus/about-1.svg" alt="MBEC campus"></div></div>
      <div class="col-lg-6" data-aos="fade-left">
        <span class="eyebrow">About the Institution</span><h2 class="section-title">A campus that builds <span>engineers</span></h2>
        <p class="section-lead">{COLLEGE} is a self-financing engineering college run by the Maha Barathi Educational Trust, founded in {YEAR_FOUNDED_TRUST}.</p>
        <p>The college is approved by AICTE, New Delhi and affiliated to Anna University, Chennai. Its 16-acre campus has more than 17,500 m² of academic buildings and over 3,800 m² of amenities and hostels.</p>
        <p class="motto">“{MOTTO}”</p>
        <div class="row g-3 mt-2">
          <div class="col-6"><div class="lab-item"><i class="fa-solid fa-building-columns"></i><span>AICTE Approved</span></div></div>
          <div class="col-6"><div class="lab-item"><i class="fa-solid fa-graduation-cap"></i><span>Anna University</span></div></div>
          <div class="col-6"><div class="lab-item"><i class="fa-solid fa-award"></i><span>NAAC Accredited</span></div></div>
          <div class="col-6"><div class="lab-item"><i class="fa-solid fa-certificate"></i><span>UGC 2(f)</span></div></div>
        </div>
        {verify("Confirm NAAC accreditation and UGC 2(f) recognition against the certificates before publishing.")}
      </div>
    </div></div>
  </section>
  <section class="section bg-soft" id="vision">
    <div class="container">
      {title("Our Purpose", "Vision <span>and Mission</span>", center=True)}
      <div class="row g-4">
        <div class="col-lg-5" data-aos="fade-up"><div class="vm-card vision"><div class="vm-icon"><i class="fa-solid fa-eye"></i></div><h3>Vision</h3><p>To be a front runner in technical education through innovative teaching and learning, producing competent and responsible engineers.</p></div></div>
        <div class="col-lg-7" data-aos="fade-up" data-aos-delay="100"><div class="vm-card mission"><div class="vm-icon"><i class="fa-solid fa-bullseye"></i></div><h3>Mission</h3><ul><li>Deliver quality engineering education through effective teaching–learning methods.</li><li>Provide laboratories and facilities that build practical and professional skills.</li><li>Prepare students for careers and higher studies through training and industry interaction.</li><li>Instil ethics, social responsibility and a habit of lifelong learning.</li></ul></div></div>
      </div>
      {verify("Draft wording based on the aims stated on mbec.ac.in. Replace with the officially approved vision and mission statements.")}
    </div>
  </section>
  <section class="section" id="management">
    <div class="container">
      {title("Leadership", "Our <span>Management</span>", "The people who guide the Maha Barathi Educational Trust and the college.", center=True)}
      <div class="row g-4 justify-content-center">{leaders}</div>
    </div>
  </section>
  <section class="section bg-soft" id="principal">
    <div class="container">
      <div class="message-card" data-aos="fade-up">
        <div class="row g-0">
          <div class="col-lg-4"><div class="mc-side"><div class="mc-avatar">PS</div><h3>Dr. P. Saravanan</h3><span>Principal</span></div></div>
          <div class="col-lg-8"><div class="mc-body">
            <i class="fa-solid fa-quote-left"></i>
            <span class="eyebrow d-block">Principal's Message</span>
            <p class="section-lead">Welcome to {COLLEGE}.</p>
            <p>The Principal's approved message will appear here, introducing the college's academic approach, the support available to students and the opportunities that await them on campus.</p>
            {verify("Insert the Principal's approved message text.")}
          </div></div>
        </div>
      </div>
    </div>
  </section>'''
write("about.html", "About Us" + T, "About Maha Barathi Engineering College – institution, vision and mission, management and Principal's message.", about)

# ================================================================ ACADEMICS
acad = banner("Academics", "Undergraduate engineering programmes delivered under Anna University regulations.", [("academics.html", "Academics")], "assets/images/campus/campus-2.svg") + subnav([("overview", "Academic Overview"), ("programmes", "Programmes"), ("regulations", "Academic Regulations"), ("calendar", "Academic Calendar")]) + f'''
  <section class="section" id="overview">
    <div class="container">
      {title("Academic Overview", "Learning that goes <span>beyond the syllabus</span>", "MBEC follows the Anna University curriculum with outcome-based teaching, continuous assessment and practical laboratory work.")}
      <div class="row g-4">
        {info_card("fa-book", "Anna University curriculum", "Programmes follow the latest Anna University regulations and syllabi.", 0)}
        {info_card("fa-bullseye", "Outcome-based education", "Programme and course outcomes guide teaching and assessment.", 100)}
        {info_card("fa-chalkboard-user", "Mentoring", "Each student is guided by a faculty mentor through the programme.", 200)}
        {info_card("fa-flask", "Laboratory learning", "Practical sessions in every semester build hands-on skills.", 0)}
        {info_card("fa-diagram-project", "Projects", "Mini and final-year projects connect theory to real problems.", 100)}
        {info_card("fa-certificate", "Value-added courses", "Certification and skill courses alongside the curriculum.", 200)}
      </div>
    </div>
  </section>
  <section class="section bg-soft" id="programmes">
    <div class="container">
      {title("Programmes", "Undergraduate <span>programmes</span>")}
      <div data-aos="fade-up">{table(["Programme", "Degree", "Duration", "Intake", "Department"], [[d[2], d[3], "4 years", "To confirm", f'<a href="department-{d[0]}.html" class="doc-btn"><i class="fa-solid fa-arrow-right"></i>View</a>'] for d in DEPTS] + [[d["name"], d["degree"], d["duration"], "To confirm", f'<a href="{d["page"]}" class="doc-btn"><i class="fa-solid fa-arrow-right"></i>View</a>'] for d in DEPTDATA if d["level"] == "PG"])}</div>
      {verify("Sanctioned intake must match the current AICTE Extension of Approval.")}
    </div>
  </section>
  <section class="section" id="regulations">
    <div class="container">
      {title("Academic Regulations", "Rules that guide <span>your programme</span>")}
      <div class="accordion accordion-mbec" id="regAcc" data-aos="fade-up">
        {"".join(f'<div class="accordion-item"><h3 class="accordion-header"><button class="accordion-button{" collapsed" if k else ""}" type="button" data-bs-toggle="collapse" data-bs-target="#reg{k}" aria-expanded="{"false" if k else "true"}" aria-controls="reg{k}">{q}</button></h3><div id="reg{k}" class="accordion-collapse collapse{"" if k else " show"}" data-bs-parent="#regAcc"><div class="accordion-body">{a}</div></div></div>' for k, (q, a) in enumerate([
          ("Anna University Regulations", "Programmes follow the Anna University regulations in force for each batch. Curriculum and syllabi are available on the Anna University website and in the department."),
          ("Attendance requirements", "Students must meet the minimum attendance prescribed by Anna University to be eligible for end-semester examinations."),
          ("Assessment and examinations", "Assessment combines continuous internal assessment with end-semester examinations conducted by Anna University."),
          ("Code of conduct", "Students are expected to follow the college code of conduct, including the anti-ragging regulations.")]))}
      </div>
    </div>
  </section>
  <section class="section bg-soft" id="calendar">
    <div class="container">
      {title("Academic Calendar", "Academic calendar <span>2026–27</span>")}
      <div data-aos="fade-up">{table(["Event", "Odd semester", "Even semester"], [["Commencement of classes", "As per Anna University", "As per Anna University"], ["Internal assessment tests", "To confirm", "To confirm"], ["Last working day", "To confirm", "To confirm"], ["End-semester examinations", "As notified by Anna University", "As notified by Anna University"]])}</div>
      <a href="#" class="btn btn-navy mt-4"><i class="fa-solid fa-download"></i>Download Academic Calendar</a>
    </div>
  </section>'''
write("academics.html", "Academics" + T, "MBEC academics – overview, programmes, Anna University regulations and academic calendar.", acad)

# ================================================================ DEPARTMENTS (index)
def mini(d, k):
    img = f'<img src="{d["photo"]}" alt="{d["name"]}" loading="lazy">' if d["photo"] else f'<i class="fa-solid {d["icon"]}"></i>'
    return f'<div class="col-md-6 col-lg-4" data-aos="fade-up" data-aos-delay="{(k % 3) * 80}"><a class="dept-mini" href="{d["page"]}"><span class="dm-img">{img}</span><span><span class="dm-tag">{d["short"]}</span><h3 class="mt-2">{d["name"]}</h3><p>{d["summary"]}</p><span class="link-arrow small">Explore <i class="fa-solid fa-arrow-right"></i></span></span></a></div>'
dl = banner("Departments", "Undergraduate, postgraduate and supporting departments, each with dedicated faculty and facilities.", [("departments.html", "Departments")], "assets/images/campus/campus-3.svg") + f'''
  <section class="section">
    <div class="container">
      {title("Our Departments", "Choose your <span>engineering path</span>", center=True)}
      <h2 class="dept-level-title" id="ug"><i class="fa-solid fa-user-graduate"></i>{LEVELS["UG"]}</h2>
      <div class="row g-4">{dept_cards}</div>
      <h2 class="dept-level-title" id="pg"><i class="fa-solid fa-graduation-cap"></i>{LEVELS["PG"]}</h2>
      <div class="row g-4">{"".join(mini(d, k) for k, d in enumerate([x for x in DEPTDATA if x["level"] == "PG"]))}</div>
      <h2 class="dept-level-title" id="basic"><i class="fa-solid fa-atom"></i>{LEVELS["Basic"]}</h2>
      <div class="row g-4">{"".join(mini(d, k) for k, d in enumerate([x for x in DEPTDATA if x["level"] == "Basic"]))}</div>
      <div class="cta-band mt-5" data-aos="fade-up"><div class="row align-items-center g-3"><div class="col-lg-8"><h2 class="h3">Faculty profiles</h2><p class="mb-0">Department-wise faculty with AICTE ID, AU-FIN, designation and photograph.</p></div><div class="col-lg-4 text-lg-end"><a href="faculty-profile.html" class="btn btn-gold">View Faculty <i class="fa-solid fa-arrow-right"></i></a></div></div></div>
      {verify("Confirm the programme list against the current AICTE approval and Anna University affiliation.")}
    </div>
  </section>'''
write("departments.html", "Departments" + T, "Departments at MBEC – B.E./B.Tech. and M.E. programmes, Science and Humanities, with faculty profiles.", dl)

# ================================================================ DEPARTMENT pages
def dept_side_links(current):
    out = ""
    for lv in ("UG", "PG", "Basic"):
        items = [d for d in DEPTDATA if d["level"] == lv]
        out += f'<li class="side-group">{LEVELS[lv]}</li>' + "".join(
            f'<li><a href="{d["page"]}"{" class=active aria-current=page" if d["page"] == current else ""}>{d["name"]}<i class="fa-solid fa-chevron-right"></i></a></li>' for d in items)
    return out

def faculty_section(data_slug, name):
    return f'''
  <section class="section bg-soft" id="faculty">
    <div class="container">
      <div class="d-flex flex-wrap justify-content-between align-items-end gap-3 mb-4" data-aos="fade-up">
        <div><span class="eyebrow">Faculty</span><h2 class="section-title mb-0">Our <span>faculty</span></h2><p class="section-lead mb-0 mt-2">Meet the teachers of {name}.</p></div>
        <a href="faculty-profile.html?dept={data_slug}" class="btn btn-outline-navy"><i class="fa-solid fa-table-list"></i>Faculty profile table</a>
      </div>
      <div data-faculty-dept="{data_slug}" aria-live="polite"></div>
    </div>
  </section>'''

LABS = {
 "cse": ["Programming Laboratory", "Data Structures Laboratory", "Database Laboratory", "Networks Laboratory", "Operating Systems Laboratory", "Project Laboratory"],
 "aids": ["Python Programming Laboratory", "Machine Learning Laboratory", "Data Analytics Laboratory", "Deep Learning Laboratory", "Database Laboratory", "Project Laboratory"],
 "ece": ["Electronic Devices Laboratory", "Digital Electronics Laboratory", "Communication Laboratory", "Microprocessor Laboratory", "VLSI Laboratory", "Embedded Systems Laboratory"],
 "eee": ["Electric Circuits Laboratory", "Electrical Machines Laboratory", "Power Electronics Laboratory", "Control Systems Laboratory", "Power Systems Laboratory", "Measurements Laboratory"],
 "mech": ["Manufacturing Technology Laboratory", "Thermal Engineering Laboratory", "Fluid Mechanics Laboratory", "CAD/CAM Laboratory", "Metrology Laboratory", "Dynamics Laboratory"],
 "civil": ["Surveying Laboratory", "Strength of Materials Laboratory", "Soil Mechanics Laboratory", "Concrete Laboratory", "Environmental Engineering Laboratory", "CAD Laboratory"],
}
for s, short, n, deg, ic, blurb in DEPTS:
    labs = "".join(f'<div class="col-md-6" data-aos="fade-up" data-aos-delay="{(k % 2) * 80}"><div class="lab-item"><i class="fa-solid fa-microscope"></i><span>{l}</span></div></div>' for k, l in enumerate(LABS[s]))
    fac = "".join(f'<div class="col-md-6 col-lg-4" data-aos="fade-up"><div class="faculty-card"><span class="fc-avatar"><i class="fa-solid fa-user"></i></span><div><h3>Faculty name</h3><small>{r}</small></div></div></div>' for r in ["Professor & Head", "Associate Professor", "Assistant Professor", "Assistant Professor", "Assistant Professor", "Assistant Professor"])
    gal = "".join(f'<a href="assets/images/gallery/gallery-{i}.svg" class="g-item glightbox" data-gallery="{s}"><img src="assets/images/gallery/gallery-{i}.svg" alt="{n} department activity {i}" loading="lazy"></a>' for i in range(1, 5))
    others = dept_side_links(f"department-{s}.html")
    body = banner(f"Department of {n}", blurb, [("departments.html", "Departments"), (f"department-{s}.html", short)], f"assets/images/departments/{s}.svg") + subnav([("intro", "Introduction"), ("vm", "Vision & Mission"), ("programme", "Programme"), ("faculty", "Faculty"), ("labs", "Laboratories"), ("activities", "Activities"), ("dgallery", "Gallery"), ("dcontact", "Contact")]) + f'''
  <section class="section">
    <div class="container"><div class="row g-4 g-lg-5">
      <div class="col-lg-8">
        <div id="intro" class="mb-5" data-aos="fade-up">
          <span class="eyebrow">Introduction</span><h2 class="section-title">About the <span>department</span></h2>
          <p class="section-lead">{blurb}</p>
          <p>The department offers the {deg} {n} programme under Anna University, combining classroom learning, laboratory practice and projects to prepare graduates for industry and higher studies.</p>
          {verify("Add the year the department was started, its sanctioned intake and an approved description from the Head of Department.")}
        </div>
        <div id="vm" class="row g-4 mb-5">
          <div class="col-md-6" data-aos="fade-up"><div class="vm-card vision"><div class="vm-icon"><i class="fa-solid fa-eye"></i></div><h3>Vision</h3><p>Department vision statement to be inserted.</p></div></div>
          <div class="col-md-6" data-aos="fade-up" data-aos-delay="100"><div class="vm-card mission"><div class="vm-icon"><i class="fa-solid fa-bullseye"></i></div><h3>Mission</h3><ul><li>Mission statement point 1.</li><li>Mission statement point 2.</li><li>Mission statement point 3.</li></ul></div></div>
        </div>
        <div id="programme" class="mb-5" data-aos="fade-up">
          <span class="eyebrow">Programme Details</span><h2 class="section-title">{deg} <span>{n}</span></h2>
          {table(["Item", "Details"], [["Degree", f"{deg} {n}"], ["Duration", "4 years (8 semesters)"], ["Affiliation", "Anna University, Chennai"], ["Intake", "To confirm (as per AICTE approval)"], ["Lateral entry", "Available for eligible diploma holders"]])}
        </div>
        <div id="labs" class="mb-5"><span class="eyebrow">Laboratories & Facilities</span><h2 class="section-title">Learning by <span>doing</span></h2><div class="row g-3">{labs}</div></div>
        <div id="activities" class="mb-5"><span class="eyebrow">Activities, Events & Achievements</span><h2 class="section-title">Beyond the <span>classroom</span></h2><div class="row g-4">
          {info_card("fa-people-group", "Department association", "Technical talks, workshops and symposia organised by students.", 0, "col-md-4")}
          {info_card("fa-trophy", "Achievements", "Approved student and faculty achievements will be listed here.", 100, "col-md-4")}
          {info_card("fa-industry", "Industry visits", "Visits and guest lectures that connect students with industry.", 200, "col-md-4")}
        </div></div>
        <div id="dgallery" class="mb-5"><span class="eyebrow">Department Gallery</span><h2 class="section-title">Moments from <span>{short}</span></h2><div class="gallery-grid" style="grid-template-columns:repeat(2,1fr);grid-auto-rows:180px">{gal}</div></div>
      </div>
      <aside class="col-lg-4">
        <div class="side-card mb-4" style="position:sticky;top:150px">
          <h3>Departments</h3><ul class="list-unstyled side-links mb-0">{others}</ul>
        </div>
        <div class="side-card" id="dcontact">
          <h3>Contact the Department</h3>
          <p class="mb-1"><strong>Head of the Department</strong></p><p class="text-muted small" data-hod-name>Loading…</p>
          <p class="small mb-1"><i class="fa-solid fa-envelope me-2 text-warning"></i>hod.{s}@mbec.ac.in <span class="text-muted">(to confirm)</span></p>
          <a href="faculty-profile.html?dept={SLUG_OF[s]}" class="btn btn-outline-navy btn-sm w-100 justify-content-center mt-2"><i class="fa-solid fa-id-card"></i>Faculty profiles</a>
          <p class="small"><i class="fa-solid fa-phone me-2 text-warning"></i>{PHONE}</p>
          <a href="admissions.html#apply" class="btn btn-gold w-100 justify-content-center mt-2">Apply for {short}</a>
        </div>
      </aside>
    </div></div>
  </section>''' + faculty_section(SLUG_OF[s], n)
    write(f"department-{s}.html", f"Department of {n}" + T, f"Department of {n} at MBEC – programme, faculty, laboratories, activities and contact.", body, glb=True, fac=True)


# ---------------------------------------------------------------- new departments (from data/departments.json)
DEPT_GALLERY = {
 "science-humanities": [("assets/images/laboratories/physics-lab/mbec-physics-lab-01.jpg", "Physics laboratory"),
                        ("assets/images/laboratories/chemistry-lab/mbec-chemistry-lab-01.jpg", "Chemistry laboratory"),
                        ("assets/images/laboratories/chemistry-lab/mbec-chemistry-lab-02.jpg", "Chemistry laboratory, titration")],
}
PROGRAMME_ROWS = {
 "PG": lambda d: [["Degree", d["name"]], ["Duration", "2 years (4 semesters)"], ["Affiliation", "Anna University, Chennai"], ["Intake", "To confirm (as per AICTE approval)"], ["Admission", "Through TANCET / CEETA-PG or as per Anna University norms"]],
}
for d in NEW_DEPTS:
    slug, name, short = d["slug"], d["name"], d["short"]
    img = d["photo"] or "assets/images/campus/mbec-campus-main-building-01.jpg"
    rows = PROGRAMME_ROWS[d["level"]](d) if d["level"] in PROGRAMME_ROWS else None
    if d["slug"] == "science-humanities":
        intro_more = "The department teaches the first-year foundation courses common to every engineering programme and runs the Physics and Chemistry laboratories."
    elif d["slug"] == "general-engineering":
        intro_more = "Faculty members listed under General Engineering support teaching across programmes."
    else:
        intro_more = f"The {name} programme is offered under Anna University regulations, combining advanced coursework, laboratory work and a research-oriented project."
    gal_items = DEPT_GALLERY.get(slug, [])
    gal = "".join(f'<a href="{src}" class="g-item glightbox" data-gallery="{slug}"><img src="{src}" alt="{alt} at MBEC" loading="lazy"></a>' for src, alt in gal_items)
    sub = [("intro", "Introduction"), ("vm", "Vision & Mission")] + ([("programme", "Programme")] if rows else []) + [("faculty", "Faculty")] + ([("dgallery", "Gallery")] if gal else []) + [("dcontact", "Contact")]
    crumbs = [("departments.html", "Departments"), (d["page"], short)]
    body = banner(name if d["level"] != "Basic" else f"Department of {name}", d["summary"], crumbs, img) + subnav(sub) + f"""
  <section class="section">
    <div class="container"><div class="row g-4 g-lg-5">
      <div class="col-lg-8">
        <div id="intro" class="mb-5" data-aos="fade-up">
          <span class="eyebrow">Introduction</span><h2 class="section-title">About the <span>{"programme" if d["level"] == "PG" else "department"}</span></h2>
          <p class="section-lead">{d["summary"]}</p>
          <p>{intro_more}</p>
          {verify("Add the year of starting, sanctioned intake and an approved description from the department.")}
        </div>
        <div id="vm" class="row g-4 mb-5">
          <div class="col-md-6" data-aos="fade-up"><div class="vm-card vision"><div class="vm-icon"><i class="fa-solid fa-eye"></i></div><h3>Vision</h3><p>Department vision statement to be inserted.</p></div></div>
          <div class="col-md-6" data-aos="fade-up" data-aos-delay="100"><div class="vm-card mission"><div class="vm-icon"><i class="fa-solid fa-bullseye"></i></div><h3>Mission</h3><ul><li>Mission statement point 1.</li><li>Mission statement point 2.</li><li>Mission statement point 3.</li></ul></div></div>
        </div>
        {f'<div id="programme" class="mb-5" data-aos="fade-up"><span class="eyebrow">Programme Details</span><h2 class="section-title">Programme <span>at a glance</span></h2>{table(["Item", "Details"], rows)}</div>' if rows else ""}
        {f'<div id="dgallery" class="mb-5"><span class="eyebrow">Department Gallery</span><h2 class="section-title">Moments from <span>{short}</span></h2><div class="gallery-grid" style="grid-template-columns:repeat(2,1fr);grid-auto-rows:200px">{gal}</div></div>' if gal else ""}
      </div>
      <aside class="col-lg-4">
        <div class="side-card mb-4" style="position:sticky;top:150px">
          <h3>Departments</h3><ul class="list-unstyled side-links mb-0">{dept_side_links(d["page"])}</ul>
        </div>
        <div class="side-card" id="dcontact">
          <h3>Contact the Department</h3>
          <p class="mb-1"><strong>Head of the Department</strong></p><p class="text-muted small" data-hod-name>Loading…</p>
          <p class="small"><i class="fa-solid fa-phone me-2 text-warning"></i>{PHONE}</p>
          <a href="faculty-profile.html?dept={slug}" class="btn btn-outline-navy btn-sm w-100 justify-content-center mt-2"><i class="fa-solid fa-id-card"></i>Faculty profiles</a>
          {'' if d["level"] == "Basic" else f'<a href="admissions.html#apply" class="btn btn-gold w-100 justify-content-center mt-2">Apply for {short}</a>'}
        </div>
      </aside>
    </div></div>
  </section>""" + faculty_section(slug, name)
    write(d["page"], f"{name}" + T, f"{name} at MBEC – {d['summary']} Faculty, programme details and contact.", body, glb=bool(gal), fac=True)

# ---------------------------------------------------------------- faculty profile page (one page, all departments, ?dept=slug)
fp = banner("Faculty Profile", "Department-wise faculty details with AICTE ID and Anna University Faculty Identification Number (AU-FIN).", [("departments.html", "Departments"), ("faculty-profile.html", "Faculty Profile")], "assets/images/campus/mbec-campus-academic-block-01.jpg").replace('<h1>Faculty Profile</h1>', '<h1 data-fp-title>Faculty Profile</h1>').replace('<p>Department-wise', '<p data-fp-lead>Department-wise') + """
  <section class="section" id="facultyProfile">
    <div class="container">
      <div class="fp-toolbar" data-aos="fade-up">
        <div><label class="form-label" for="fpDept">Department</label><select id="fpDept" class="form-select"><option>Loading…</option></select></div>
        <div><label class="form-label" for="fpSearch">Search</label><input id="fpSearch" type="search" class="form-control" placeholder="Name, designation, AICTE no…"></div>
        <div class="d-flex align-items-center gap-2"><span class="fp-count" id="fpCount" aria-live="polite">–</span>
          <a href="departments.html" class="btn btn-outline-navy" data-fp-back><i class="fa-solid fa-arrow-left"></i><span>Back to department</span></a></div>
      </div>
      <div class="data-table table-responsive" data-aos="fade-up">
        <table class="table table-hover fp-table mb-0">
          <thead><tr><th scope="col">S.No</th><th scope="col">AICTE No</th><th scope="col">AU-FIN</th><th scope="col">Name</th><th scope="col">Designation</th><th scope="col">Profile Picture</th></tr></thead>
          <tbody><tr><td colspan="6" class="text-center py-5 text-muted"><span class="spinner-border spinner-border-sm"></span> Loading faculty…</td></tr></tbody>
        </table>
      </div>
      <p class="small text-muted mt-3 mb-0"><i class="fa-solid fa-circle-info me-1"></i>AICTE: All India Council for Technical Education faculty ID. AU-FIN: Anna University Faculty Identification Number. Data source: <code>data/faculty/&lt;department&gt;.json</code>.</p>
    </div>
  </section>"""
write("faculty-profile.html", "Faculty Profile" + T, "Department-wise faculty of Maha Barathi Engineering College with AICTE ID, AU-FIN, designation and photograph.", fp, fac=True)

# ================================================================ ADMISSIONS
adm = banner("Admissions 2027–28", f"Join MBEC through TNEA counselling (Code {TNEA}) or management quota.", [("admissions.html", "Admissions")], "assets/images/campus/campus-2.svg") + subnav([("overview", "Admission Overview"), ("eligibility", "Eligibility Criteria"), ("procedure", "Admission Procedure"), ("apply", "Apply Now")]) + f'''
  <section class="section" id="overview">
    <div class="container"><div class="row g-4 g-lg-5 align-items-center">
      <div class="col-lg-7" data-aos="fade-right">
        <span class="eyebrow">Admission Overview</span><h2 class="section-title">Start your journey at <span>MBEC</span></h2>
        <p class="section-lead">Admission to B.E. / B.Tech. programmes is through Tamil Nadu Engineering Admissions (TNEA) counselling and the management quota, as per Government of Tamil Nadu and Anna University norms.</p>
        <div class="row g-3 mt-2">
          <div class="col-sm-6"><div class="lab-item"><i class="fa-solid fa-hashtag"></i><span>TNEA Code: <strong>{TNEA}</strong></span></div></div>
          <div class="col-sm-6"><div class="lab-item"><i class="fa-solid fa-layer-group"></i><span>6 UG programmes</span></div></div>
          <div class="col-sm-6"><div class="lab-item"><i class="fa-solid fa-hand-holding-dollar"></i><span>Scholarships available</span></div></div>
          <div class="col-sm-6"><div class="lab-item"><i class="fa-solid fa-bed"></i><span>Hostel &amp; transport</span></div></div>
        </div>
      </div>
      <div class="col-lg-5" data-aos="fade-left"><div class="cta-band"><h2 class="h3">Need help choosing a programme?</h2><p>Talk to our admission team for guidance on programmes, fees and scholarships.</p><a href="#apply" class="btn btn-gold">Send an Enquiry <i class="fa-solid fa-arrow-right"></i></a></div></div>
    </div></div>
  </section>
  <section class="section bg-soft" id="eligibility">
    <div class="container">
      {title("Eligibility Criteria", "Who can <span>apply</span>")}
      <div class="row g-4">
        {info_card("fa-user-graduate", "B.E. / B.Tech. (first year)", "Pass in Higher Secondary (10+2) or equivalent with Mathematics, Physics and Chemistry, with the minimum marks prescribed for the admission year.", 0, "col-md-6")}
        {info_card("fa-right-to-bracket", "Lateral entry (second year)", "Diploma in Engineering / Technology or B.Sc. with Mathematics, as per the norms notified for lateral entry admission.", 100, "col-md-6")}
      </div>
      {verify("Minimum marks and category relaxations change each year. The Admission Office confirms them when TNEA is notified.")}
    </div>
  </section>
  <section class="section" id="procedure">
    <div class="container"><div class="row g-4 g-lg-5">
      <div class="col-lg-6" data-aos="fade-right">
        {title("Admission Procedure", "Four simple <span>steps</span>")}
        <div class="steps">
          <div class="step-item"><h3>Register for TNEA or enquire</h3><p>Register for TNEA counselling and choose MBEC (Code {TNEA}), or contact us for management quota admission.</p></div>
          <div class="step-item"><h3>Choose your programme</h3><p>Select the engineering programme that suits your interests and goals.</p></div>
          <div class="step-item"><h3>Document verification</h3><p>Submit mark sheets, transfer certificate, community and nativity certificates as applicable.</p></div>
          <div class="step-item"><h3>Confirm admission</h3><p>Pay the fees as per the approved fee notification and receive your admission confirmation.</p></div>
        </div>
      </div>
      <div class="col-lg-6" data-aos="fade-left">
        <h3 class="h4 mb-3">Documents required</h3>
        <ul class="check-list" style="grid-template-columns:1fr">
          <li><i class="fa-solid fa-circle-check"></i>10th and 12th mark sheets</li><li><i class="fa-solid fa-circle-check"></i>Transfer certificate</li><li><i class="fa-solid fa-circle-check"></i>Community certificate (if applicable)</li><li><i class="fa-solid fa-circle-check"></i>Nativity certificate (if applicable)</li><li><i class="fa-solid fa-circle-check"></i>First graduate certificate (if applicable)</li><li><i class="fa-solid fa-circle-check"></i>TNEA allotment order (for government quota)</li><li><i class="fa-solid fa-circle-check"></i>Passport-size photographs</li>
        </ul>
        <h3 class="h4 mt-4 mb-3">Frequently asked questions</h3>
        <div class="accordion accordion-mbec" id="faq">
          <div class="accordion-item"><h4 class="accordion-header"><button class="accordion-button" type="button" data-bs-toggle="collapse" data-bs-target="#q1" aria-expanded="true" aria-controls="q1">What is MBEC's TNEA counselling code?</button></h4><div id="q1" class="accordion-collapse collapse show" data-bs-parent="#faq"><div class="accordion-body">MBEC's TNEA counselling code is <strong>{TNEA}</strong>.</div></div></div>
          <div class="accordion-item"><h4 class="accordion-header"><button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#q2" aria-expanded="false" aria-controls="q2">Are hostel and transport available?</button></h4><div id="q2" class="accordion-collapse collapse" data-bs-parent="#faq"><div class="accordion-body">Yes. Contact the Admission Office for current hostel and bus-route details.</div></div></div>
          <div class="accordion-item"><h4 class="accordion-header"><button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#q3" aria-expanded="false" aria-controls="q3">Are scholarships available?</button></h4><div id="q3" class="accordion-collapse collapse" data-bs-parent="#faq"><div class="accordion-body">Eligible students can apply for Government of Tamil Nadu and central scholarship schemes. The office helps with applications.</div></div></div>
        </div>
      </div>
    </div></div>
  </section>
  <section class="section bg-soft" id="apply">
    <div class="container">
      {title("Apply Now", "Admission <span>enquiry form</span>", "Share your details and our admission team will contact you.", center=True)}
      <div class="contact-card mx-auto" style="max-width:860px" data-aos="fade-up">
        <form class="contact-form needs-validation" novalidate>
          <div class="row g-3">
            <div class="col-md-6"><label class="form-label" for="aName">Student's full name</label><input class="form-control" id="aName" required autocomplete="name"><div class="invalid-feedback">Please enter the student's name.</div></div>
            <div class="col-md-6"><label class="form-label" for="aParent">Parent / guardian name</label><input class="form-control" id="aParent"></div>
            <div class="col-md-6"><label class="form-label" for="aPhone">Mobile number</label><input class="form-control" id="aPhone" type="tel" pattern="[6-9][0-9]{{9}}" required autocomplete="tel"><div class="invalid-feedback">Enter a valid 10-digit mobile number.</div></div>
            <div class="col-md-6"><label class="form-label" for="aEmail">Email</label><input class="form-control" id="aEmail" type="email" autocomplete="email"><div class="invalid-feedback">Enter a valid email.</div></div>
            <div class="col-md-6"><label class="form-label" for="aProg">Programme</label><select class="form-select" id="aProg" required><option value="">Choose…</option>{"".join(f"<option>{d[3]} {d[2]}</option>" for d in DEPTS)}{"".join(f"<option>{d['name']}</option>" for d in DEPTDATA if d["level"] == "PG")}</select><div class="invalid-feedback">Please choose a programme.</div></div>
            <div class="col-md-6"><label class="form-label" for="aType">Admission type</label><select class="form-select" id="aType" required><option value="">Choose…</option><option>First year (TNEA)</option><option>First year (Management)</option><option>Lateral entry</option><option>PG (M.E.)</option></select><div class="invalid-feedback">Please choose an admission type.</div></div>
            <div class="col-md-6"><label class="form-label" for="aCity">District / city</label><input class="form-control" id="aCity" autocomplete="address-level2"></div>
            <div class="col-md-6"><label class="form-label" for="aMarks">12th marks / percentage <span class="text-muted fw-normal">(optional)</span></label><input class="form-control" id="aMarks"></div>
            <div class="col-12"><div class="form-check"><input class="form-check-input" type="checkbox" id="aConsent" required><label class="form-check-label small" for="aConsent">I agree that MBEC may use these details only to respond to this admission enquiry, as described in the <a href="contact.html#privacy">Privacy Policy</a>.</label><div class="invalid-feedback">Please give consent to continue.</div></div></div>
            <div class="col-12"><button class="btn btn-gold btn-lg" type="submit">Submit Enquiry <i class="fa-solid fa-paper-plane"></i></button></div>
            <div class="col-12"><div class="alert alert-success d-none form-success mb-0" role="status" tabindex="-1">Thank you! Our admission team will contact you shortly.</div></div>
          </div>
        </form>
      </div>
    </div>
  </section>'''
write("admissions.html", "Admissions 2027–28" + T, f"Admissions at MBEC – overview, eligibility, procedure and enquiry form. TNEA Code {TNEA}.", adm)

# ================================================================ PLACEMENT
plc = banner("Training & Placement", "Preparing every student for a successful career.", [("placement.html", "Placement")], "assets/images/campus/campus-1.svg") + subnav([("overview", "Placement Overview"), ("training", "Training and Development"), ("recruiters", "Recruiters"), ("achievements", "Placement Achievements")]) + f'''
  <section class="section" id="overview">
    <div class="container"><div class="row g-4 g-lg-5 align-items-center">
      <div class="col-lg-6" data-aos="fade-right">
        <span class="eyebrow">Placement Overview</span><h2 class="section-title"><span>100%</span> placement assistance</h2>
        <p class="section-lead">The Training and Placement Cell connects students with recruiters and prepares them through structured training from the early semesters.</p>
        <ul class="check-list" style="grid-template-columns:1fr"><li><i class="fa-solid fa-circle-check"></i>Campus and off-campus recruitment drives</li><li><i class="fa-solid fa-circle-check"></i>Internship and in-plant training support</li><li><i class="fa-solid fa-circle-check"></i>Career guidance for higher studies</li></ul>
      </div>
      <div class="col-lg-6" data-aos="fade-left"><div class="content-img" style="aspect-ratio:4/3"><img src="assets/images/campus/about-2.svg" alt="Placement training session"></div></div>
    </div></div>
  </section>
  <section class="section bg-navy" id="training">
    <div class="container">
      {title("Training and Development", "Skills that make you <span>job-ready</span>", center=True)}
      <div class="row g-4">{"".join(f'<div class="col-md-6 col-lg-4" data-aos="fade-up" data-aos-delay="{(k % 3) * 100}"><div class="feature"><div class="f-icon"><i class="fa-solid {i}"></i></div><h3>{h}</h3><p>{p}</p></div></div>' for k, (i, h, p) in enumerate([("fa-calculator", "Aptitude training", "Quantitative, logical and verbal reasoning practice."), ("fa-comments", "Soft skills", "Communication, group discussion and presentation skills."), ("fa-code", "Technical training", "Programming and domain-specific skill development."), ("fa-user-tie", "Mock interviews", "Interview practice with feedback from experts."), ("fa-industry", "Internships", "Industry exposure through internships and visits."), ("fa-graduation-cap", "Higher studies", "Guidance for GATE and postgraduate admissions.")]))}</div>
    </div>
  </section>
  <section class="section" id="recruiters">
    <div class="container">
      {title("Recruiters", "Companies that <span>hire</span> our graduates", center=True)}
      <div class="row g-3" data-aos="fade-up">{"".join(f'<div class="col-6 col-md-4 col-lg-2"><div class="logo-chip w-100">{recruiter_logo(*r)}</div></div>' for r in RECRUITERS)}</div>
      {verify("Add recruiter logos only for verified drives and with permission to display them.")}
    </div>
  </section>
  <section class="section bg-soft" id="achievements">
    <div class="container">
      {title("Placement Achievements", "Year-wise <span>placement record</span>")}
      <div data-aos="fade-up">{table(["Academic year", "Eligible students", "Students placed", "Total offers", "Recruiters"], [["2025–26", "—", "—", "—", "—"], ["2024–25", "—", "—", "—", "—"], ["2023–24", "—", "—", "—", "—"]])}</div>
      {verify("Figures are shown only after the Placement Cell approves them. Placed means unique students with at least one offer; offers counts every offer, including more than one per student.")}
    </div>
  </section>'''
write("placement.html", "Training & Placement" + T, "MBEC placement – 100% placement assistance, training and development, recruiters and placement record.", plc)

# ================================================================ FACILITIES
fac_secs = ""
for k, (s, n, ic, d) in enumerate(FACILITIES):
    alt = " bg-soft" if k % 2 else ""
    left = k % 2 == 0
    img = f'<div class="col-lg-6" data-aos="fade-{"right" if left else "left"}"><div class="content-img" style="aspect-ratio:16/11"><img src="assets/images/facilities/{s}.svg" alt="{n} at MBEC" loading="lazy"></div></div>'
    txt = f'<div class="col-lg-6" data-aos="fade-{"left" if left else "right"}"><span class="eyebrow"><i class="fa-solid {ic}"></i>{n}</span><h2 class="section-title">{n}</h2><p class="section-lead">{d}</p><p>Detailed information, timings and contact person for the {n.lower()} will be added here.</p>{verify("Facility details and photos to be confirmed by the person in charge.")}</div>'
    fac_secs += f'<section class="section{alt}" id="{s}"><div class="container"><div class="row g-4 g-lg-5 align-items-center">{img + txt if left else txt + img}</div></div></section>\n'
fpage = banner("Infrastructure & Facilities", "A 16-acre campus with facilities for learning, living and sport.", [("facilities.html", "Facilities")], "assets/images/campus/campus-3.svg") + subnav([(f[0], f[1]) for f in FACILITIES]) + fac_secs
write("facilities.html", "Infrastructure & Facilities" + T, "Facilities at MBEC – library, laboratories, classrooms, hostel, transport and sports.", fpage)

# ================================================================ CAMPUS LIFE
cl = banner("Campus Life", "Events, clubs and activities that make MBEC a vibrant place to learn.", [("campus-life.html", "Campus Life")], "assets/images/campus/campus-2.svg") + subnav([("events", "Events"), ("clubs", "Clubs"), ("activities", "Student Activities"), ("photos", "Photo Gallery")]) + f'''
  <section class="section" id="events">
    <div class="container">
      {title("Events", "Celebrations and <span>signature events</span>")}
      <div class="row g-4">{news_cards}</div>
    </div>
  </section>
  <section class="section bg-soft" id="clubs">
    <div class="container">
      {title("Clubs", "Find your <span>community</span>", center=True)}
      <div class="row g-4">
        {info_card("fa-code", "Technical clubs", "Coding, robotics and department associations.", 0, "col-md-6 col-lg-3")}
        {info_card("fa-music", "Cultural club", "Music, dance, drama and fine arts.", 100, "col-md-6 col-lg-3")}
        {info_card("fa-leaf", "Eco club", "Green campus and sustainability initiatives.", 200, "col-md-6 col-lg-3")}
        {info_card("fa-lightbulb", "Innovation club", "Ideation, hackathons and start-up thinking.", 300, "col-md-6 col-lg-3")}
      </div>
    </div>
  </section>
  <section class="section" id="activities">
    <div class="container">
      {title("Student Activities", "Learning through <span>service and sport</span>")}
      <div class="row g-4">
        {info_card("fa-hands-helping", "NSS", "National Service Scheme camps and community outreach.", 0)}
        {info_card("fa-futbol", "Sports", "Inter-college tournaments and the annual sports meet.", 100)}
        {info_card("fa-microphone", "Symposia", "Technical and cultural symposia organised by students.", 200)}
      </div>
    </div>
  </section>
  <section class="section bg-soft" id="photos">
    <div class="container text-center">
      {title("Photo Gallery", "Moments from <span>campus</span>", center=True)}
      <div class="gallery-grid text-start">{gallery.replace('data-gallery="home"', 'data-gallery="life"')}</div>
      <a href="gallery.html" class="btn btn-navy mt-5">Open Full Gallery <i class="fa-solid fa-arrow-right"></i></a>
    </div>
  </section>'''
write("campus-life.html", "Campus Life" + T, "Campus life at MBEC – events, clubs, student activities and photo gallery.", cl, glb=True)

# ================================================================ GALLERY
gp = banner("Photo Gallery", "Campus, events, laboratories and sports at MBEC.", [("campus-life.html", "Campus Life"), ("gallery.html", "Gallery")], "assets/images/campus/campus-1.svg") + f'''
  <section class="section">
    <div class="container">
      <div class="text-center mb-5" data-aos="fade-up"><div class="gallery-filter" role="group" aria-label="Filter gallery" data-gallery-filter="#fullGallery"><button class="active" data-filter="all" aria-pressed="true">All</button><button data-filter="campus" aria-pressed="false">Campus</button><button data-filter="events" aria-pressed="false">Events</button><button data-filter="labs" aria-pressed="false">Labs</button><button data-filter="sports" aria-pressed="false">Sports</button></div></div>
      <div class="gallery-grid" id="fullGallery">{gallery.replace('data-gallery="home"', 'data-gallery="full"')}{gallery.replace('data-gallery="home"', 'data-gallery="full"').replace(" tall", "").replace(" wide", "")}</div>
      {verify("Replace placeholders with approved photographs and add descriptive alt text for each image.")}
    </div>
  </section>'''
write("gallery.html", "Photo Gallery" + T, "MBEC photo gallery – campus, events, laboratories and sports.", gp, glb=True)

# ================================================================ RESEARCH
rs = banner("Research & Innovation", "Encouraging curiosity, projects and innovation among students and faculty.", [("research.html", "Research & Innovation")], "assets/images/campus/campus-3.svg") + f'''
  <section class="section">
    <div class="container">
      {title("Research Focus", "Ideas that <span>solve problems</span>", center=True)}
      <div class="row g-4">
        {info_card("fa-robot", "AI and data science", "Applied machine learning and analytics.", 0, "col-md-6 col-lg-3")}
        {info_card("fa-solar-panel", "Energy systems", "Renewable energy and power electronics.", 100, "col-md-6 col-lg-3")}
        {info_card("fa-microchip", "Embedded and IoT", "Sensors, automation and smart systems.", 200, "col-md-6 col-lg-3")}
        {info_card("fa-city", "Sustainable infrastructure", "Materials and environmental engineering.", 300, "col-md-6 col-lg-3")}
      </div>
      {verify("Research focus areas to be confirmed by the Research Committee.")}
    </div>
  </section>
  <section class="section bg-soft">
    <div class="container">
      {title("Records", "Publications, projects <span>&amp; patents</span>")}
      <div class="d-flex flex-wrap gap-2 mb-4" role="group" aria-label="Filter records" data-category-group="#resTable"><button class="btn btn-sm btn-navy active" data-category="all" aria-pressed="true">All</button><button class="btn btn-sm btn-outline-navy" data-category="publication" aria-pressed="false">Publications</button><button class="btn btn-sm btn-outline-navy" data-category="project" aria-pressed="false">Projects</button><button class="btn btn-sm btn-outline-navy" data-category="patent" aria-pressed="false">Patents</button></div>
      <div class="data-table table-responsive" data-aos="fade-up"><table class="table table-hover" id="resTable"><thead><tr><th>Title</th><th>Type</th><th>Department</th><th>Year</th></tr></thead><tbody>
        {"".join(f'<tr data-cat="{c}"><td>Approved {c} title</td><td><span class="badge badge-navy">{c.title()}</span></td><td>To confirm</td><td>To confirm</td></tr>' for c in ["publication", "project", "patent", "publication", "project"])}
      </tbody></table></div>
    </div>
  </section>
  <section class="section">
    <div class="container"><div class="cta-band" data-aos="fade-up"><div class="row align-items-center g-3"><div class="col-lg-8"><h2 class="h3">Collaborate with MBEC</h2><p class="mb-0">Industry and academic partners can work with us on projects, consultancy and internships.</p></div><div class="col-lg-4 text-lg-end"><a href="contact.html" class="btn btn-gold">Contact Us <i class="fa-solid fa-arrow-right"></i></a></div></div></div></div>
  </section>'''
write("research.html", "Research & Innovation" + T, "Research and innovation at MBEC – focus areas, publications, projects and patents.", rs)

# ================================================================ IQAC
iq = banner("Internal Quality Assurance Cell", "Planning, guiding and monitoring quality across the institution.", [("iqac.html", "IQAC")], "assets/images/campus/campus-1.svg") + f'''
  <section class="section">
    <div class="container"><div class="row g-4 g-lg-5">
      <div class="col-lg-7" data-aos="fade-right">
        <span class="eyebrow">About IQAC</span><h2 class="section-title">Committed to <span>continuous quality</span></h2>
        <p class="section-lead">The IQAC develops a system for conscious, consistent and catalytic improvement in the academic and administrative performance of the college.</p>
        <h3 class="h5 mt-4">Objectives</h3>
        <ul class="check-list" style="grid-template-columns:1fr"><li><i class="fa-solid fa-circle-check"></i>Promote quality culture in teaching, learning and evaluation</li><li><i class="fa-solid fa-circle-check"></i>Collect and analyse feedback from stakeholders</li><li><i class="fa-solid fa-circle-check"></i>Prepare reports for accreditation and audits</li><li><i class="fa-solid fa-circle-check"></i>Document and share good practices</li></ul>
      </div>
      <div class="col-lg-5" data-aos="fade-left"><div class="side-card"><h3>Quick links</h3><ul class="list-unstyled side-links mb-0"><li><a href="naac.html">NAAC<i class="fa-solid fa-chevron-right"></i></a></li><li><a href="mandatory-disclosure.html">Mandatory Disclosure<i class="fa-solid fa-chevron-right"></i></a></li><li><a href="#iqacdocs">IQAC documents<i class="fa-solid fa-chevron-right"></i></a></li></ul></div></div>
    </div></div>
  </section>
  <section class="section bg-soft" id="iqacdocs">
    <div class="container">
      {title("Documents", "IQAC <span>documents</span>")}
      <div class="mb-3"><label class="visually-hidden" for="iqSearch">Search documents</label><input id="iqSearch" class="form-control" style="max-width:360px" placeholder="Search documents…" data-filter-target="#iqTable"></div>
      <div data-aos="fade-up">{table(["Document", "Academic year", "Date", "File"], [["IQAC composition", "2026–27", "To confirm", DOC], ["Minutes of IQAC meeting", "2026–27", "To confirm", DOC], ["Annual Quality Assurance Report (AQAR)", "2025–26", "To confirm", DOC], ["Stakeholder feedback analysis", "2025–26", "To confirm", DOC], ["Best practices", "2025–26", "To confirm", DOC]], "iqTable")}</div>
    </div>
  </section>'''
write("iqac.html", "IQAC" + T, "Internal Quality Assurance Cell (IQAC) of MBEC – objectives, composition, minutes and AQAR.", iq)

# ================================================================ NAAC
nc = banner("NAAC", "Accreditation information and supporting documents.", [("iqac.html", "IQAC"), ("naac.html", "NAAC")], "assets/images/campus/campus-2.svg") + f'''
  <section class="section">
    <div class="container"><div class="row g-4 g-lg-5 align-items-center">
      <div class="col-lg-6" data-aos="fade-right">
        <span class="eyebrow">Accreditation</span><h2 class="section-title">NAAC <span>accreditation</span></h2>
        <p class="section-lead">MBEC is accredited by the National Assessment and Accreditation Council (NAAC).</p>
        {table(["Item", "Details"], [["Cycle", "To confirm"], ["Grade / CGPA", "To confirm"], ["Validity", "To confirm"], ["Certificate", DOC]])}
        {verify("Grade, cycle and validity must match the NAAC certificate exactly. Do not publish until verified.")}
      </div>
      <div class="col-lg-6" data-aos="fade-left"><div class="row g-3">
        {"".join(f'<div class="col-sm-6"><div class="info-card"><div class="ic-icon"><i class="fa-solid {i}"></i></div><h3>{h}</h3><p>{p}</p></div></div>' for i, h, p in [("fa-file-lines", "SSR", "Self Study Report"), ("fa-chart-column", "AQAR", "Annual Quality Assurance Reports"), ("fa-table-list", "DVV", "Data validation clarifications"), ("fa-star", "Best practices", "Institutional best practices")])}
      </div></div>
    </div></div>
  </section>
  <section class="section bg-soft">
    <div class="container">
      {title("Criteria", "NAAC criteria <span>documents</span>")}
      <div class="accordion accordion-mbec" id="naacAcc" data-aos="fade-up">
        {"".join(f'<div class="accordion-item"><h3 class="accordion-header"><button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#c{k}" aria-expanded="false" aria-controls="c{k}">Criterion {k}: {c}</button></h3><div id="c{k}" class="accordion-collapse collapse" data-bs-parent="#naacAcc"><div class="accordion-body d-flex flex-wrap gap-2 align-items-center">Supporting documents for this criterion will be listed here. {DOC}</div></div></div>' for k, c in enumerate(["Curricular Aspects", "Teaching-Learning and Evaluation", "Research, Innovations and Extension", "Infrastructure and Learning Resources", "Student Support and Progression", "Governance, Leadership and Management", "Institutional Values and Best Practices"], 1))}
      </div>
    </div>
  </section>'''
write("naac.html", "NAAC" + T, "NAAC accreditation details of MBEC with SSR, AQAR and criteria-wise documents.", nc)

# ================================================================ MANDATORY DISCLOSURE
md = banner("Mandatory Disclosure", "Statutory information published as required by AICTE.", [("iqac.html", "IQAC"), ("mandatory-disclosure.html", "Mandatory Disclosure")], "assets/images/campus/campus-3.svg") + f'''
  <section class="section" id="aicte">
    <div class="container">
      {title("AICTE", "AICTE <span>Mandatory Disclosure</span>")}
      <div data-aos="fade-up">{table(["Document", "Academic year", "Issue date", "File"], [["AICTE Mandatory Disclosure", "2026–27", "To confirm", DOC], ["AICTE Mandatory Disclosure", "2025–26", "To confirm", DOC]])}</div>
    </div>
  </section>
  <section class="section bg-soft" id="approvals">
    <div class="container">
      {title("Approvals", "AICTE <span>approval letters</span>")}
      <div data-aos="fade-up">{table(["Document", "Academic year", "Issue date", "File"], [["Extension of Approval (EoA)", "2026–27", "To confirm", DOC], ["Extension of Approval (EoA)", "2025–26", "To confirm", DOC], ["Letter of Approval (LoA) – original", "To confirm", "To confirm", DOC]])}</div>
    </div>
  </section>
  <section class="section" id="affiliation">
    <div class="container">
      {title("Affiliation", "Anna University <span>affiliation</span>")}
      <div data-aos="fade-up">{table(["Document", "Academic year", "Issue date", "File"], [["Affiliation order", "2026–27", "To confirm", DOC], ["UGC Section 2(f) recognition", "–", "To confirm", DOC]])}</div>
      {verify("Check that every document label matches the file it links to (for example, “LoA” must open the LoA).")}
    </div>
  </section>'''
write("mandatory-disclosure.html", "Mandatory Disclosure" + T, "AICTE mandatory disclosure, approval letters and Anna University affiliation orders of MBEC.", md)

# ================================================================ NEWS
news_full = news + [("event-1", "15", "Mar 2026", "Academics", "Industry guest lecture series for final-year students"), ("event-2", "13", "Jan 2026", "Events", "Pongal celebrations on campus"), ("event-3", "10", "Feb 2026", "NSS", "NSS special camp conducted")]
cats = sorted(set(n[3] for n in news_full))
nw_cards = "".join(f'<div class="col-md-6 col-xl-4" data-cat="{c.lower()}" data-aos="fade-up"><article class="news-card"><div class="nc-img"><img src="assets/images/events/{img}.svg" alt="{t}" loading="lazy"><div class="nc-date"><strong>{d}</strong><span>{m}</span></div></div><div class="nc-body"><span class="nc-cat">{c}</span><h3><a href="#">{t}</a></h3><a class="link-arrow" href="#">Read more <i class="fa-solid fa-arrow-right"></i></a></div></article></div>' for img, d, m, c, t in news_full)
nwp = banner("News & Events", "Announcements, events and achievements from MBEC.", [("news.html", "News & Events")], "assets/images/campus/campus-2.svg") + f'''
  <section class="section">
    <div class="container"><div class="row g-4 g-lg-5">
      <div class="col-lg-8">
        <div class="d-flex flex-wrap gap-2 mb-4" role="group" aria-label="Filter news" data-category-group="#newsGrid"><button class="btn btn-sm btn-navy active" data-category="all" aria-pressed="true">All</button>{"".join(f'<button class="btn btn-sm btn-outline-navy" data-category="{c.lower()}" aria-pressed="false">{c}</button>' for c in cats)}</div>
        <div class="row g-4" id="newsGrid">{nw_cards}</div>
      </div>
      <aside class="col-lg-4"><div class="announce-box"><h3><i class="fa-solid fa-bullhorn"></i>Announcements</h3><ul class="announce-list" style="animation:none">{ann_items}</ul></div></aside>
    </div></div>
  </section>'''
write("news.html", "News & Events" + T, "Latest news, events and announcements from Maha Barathi Engineering College.", nwp)

# ================================================================ CONTACT
ctp = banner("Contact Us", "We're here to help with admissions, academics and general enquiries.", [("contact.html", "Contact Us")], "assets/images/campus/campus-1.svg") + f'''
  <section class="section contact-main">
    <div class="container">
      <div class="row g-4 mb-5">
        {info_card("fa-phone", "Call us", "<br>".join(f'<a href="{tel(x)}">{x}</a>' for x in PHONES), 0, "col-md-6 col-lg-3")}
        {info_card("fa-envelope", "Email us", f'<a href="mailto:{EMAIL}">{EMAIL}</a>', 100, "col-md-6 col-lg-3")}
        {info_card("fa-location-dot", "Visit us", ADDRESS, 200, "col-md-6 col-lg-3")}
        {info_card("fa-clock", "Office hours", "Monday – Saturday<br>9:00 AM – 5:00 PM", 300, "col-md-6 col-lg-3")}
      </div>
      <div class="row g-4 mt-2">
        <div class="col-lg-6" data-aos="fade-right">
          <div class="contact-card h-100"><form class="contact-form needs-validation" novalidate>
            <h3 class="mb-4">Send us a message</h3>
            <div class="row g-3">
              <div class="col-md-6"><label class="form-label" for="cName">Full name</label><input class="form-control" id="cName" required autocomplete="name"><div class="invalid-feedback">Please enter your name.</div></div>
              <div class="col-md-6"><label class="form-label" for="cEmail">Email</label><input class="form-control" id="cEmail" type="email" required autocomplete="email"><div class="invalid-feedback">Enter a valid email.</div></div>
              <div class="col-12"><label class="form-label" for="cSub">Subject</label><select class="form-select" id="cSub" required><option value="">Choose…</option><option>Admissions</option><option>Academics</option><option>Placement / recruitment</option><option>General enquiry</option></select><div class="invalid-feedback">Choose a subject.</div></div>
              <div class="col-12"><label class="form-label" for="cMsg">Message</label><textarea class="form-control" id="cMsg" rows="5" required maxlength="1500"></textarea><div class="invalid-feedback">Please write your message.</div></div>
              <div class="col-12"><div class="form-check"><input class="form-check-input" type="checkbox" id="cConsent" required><label class="form-check-label small" for="cConsent">I agree that MBEC may use these details only to respond to this message.</label><div class="invalid-feedback">Please give consent to continue.</div></div></div>
              <div class="col-12"><button class="btn btn-gold btn-lg" type="submit">Send Message <i class="fa-solid fa-paper-plane"></i></button></div>
              <div class="col-12"><div class="alert alert-success d-none form-success mb-0" role="status" tabindex="-1">Thank you! We will reply soon.</div></div>
            </div>
          </form></div>
        </div>
        <div class="col-lg-6" data-aos="fade-left">
          <div class="map-card h-100">
            <div class="map-frame map-live">
              <iframe src="{MAP_EMBED}" title="Google Map showing the location of Maha Barathi Engineering College, Chinnasalem" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
              <a class="map-open" href="{MAP_OPEN}" target="_blank" rel="noopener" aria-label="Open Maha Barathi Engineering College in Google Maps (opens in a new tab)"><span class="map-open-pill"><i class="fa-solid fa-up-right-from-square"></i> Open in Google Maps</span></a>
            </div>
            <div class="map-meta">
              <div class="map-addr"><i class="fa-solid fa-location-dot"></i><div><strong>Maha Barathi Engineering College</strong><span>{ADDRESS}</span></div></div>
              <a class="btn btn-gold" href="{MAP_DIR}" target="_blank" rel="noopener"><i class="fa-solid fa-diamond-turn-right"></i> Get Directions</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
  <section class="section bg-soft" id="privacy">
    <div class="container" style="max-width:860px">
      {title("Privacy", "Privacy <span>policy</span>")}
      <p>We collect only the details you enter in our forms and use them only to respond to you. We do not sell or share them for marketing. You may ask us to correct or delete your details by writing to {EMAIL}.</p>
      {verify("Draft policy. Legal review against India's Digital Personal Data Protection Act, 2023 is required before publishing.")}
    </div>
  </section>'''
write("contact.html", "Contact Us" + T, "Contact Maha Barathi Engineering College – phone, email, address, map and enquiry form.", ctp)

# ================================================================ 404
nf = '''
  <section class="section" style="min-height:60vh;display:flex;align-items:center">
    <div class="container text-center" data-aos="fade-up">
      <div style="font-family:var(--font-head);font-size:clamp(5rem,14vw,9rem);font-weight:800;color:var(--navy);line-height:1">4<span style="color:var(--gold)">0</span>4</div>
      <h1 class="h2 mt-3">Page not found</h1>
      <p class="section-lead mx-auto">The page you are looking for may have moved. Try the menu above or return home.</p>
      <a href="index.html" class="btn btn-navy mt-3"><i class="fa-solid fa-house"></i>Back to Home</a>
    </div>
  </section>'''
write("404.html", "Page not found" + T, "The page you requested could not be found.", nf)

# ---------------------------------------------------------------- withdrawn MBA page: keep the old URL working (not in sitemap/nav)
(ROOT / "department-mba.html").write_text("""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<title>Moved – Maha Barathi Engineering College</title>
<link rel="canonical" href="department-me-cse.html"><meta http-equiv="refresh" content="0; url=department-me-cse.html">
</head><body><p>This page has moved. Continue to <a href="department-me-cse.html">M.E. Computer Science and Engineering</a>.</p></body></html>
""", encoding="utf-8")

# ================================================================ sitemap, robots, .htaccess
today = datetime.date.today().isoformat()
urls = "".join(f"  <url><loc>{SITE_URL}{'' if p == 'index.html' else p}</loc><lastmod>{today}</lastmod></url>\n" for p in PAGES if p != "404.html")
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
(ROOT / "robots.txt").write_text(f"User-agent: *\nDisallow: /_build/\nSitemap: {SITE_URL}sitemap.xml\n")
(ROOT / ".htaccess").write_text("""# HostGator / Apache settings
ErrorDocument 404 /404.html
AddType application/json .json
Options -Indexes
<IfModule mod_rewrite.c>
  RewriteEngine On
  # Force HTTPS (enable after SSL is active in cPanel)
  # RewriteCond %{HTTPS} off
  # RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
  RewriteRule ^_build/ - [F,L]
  # MBA was withdrawn (Dec 2026): old MBA links go to the M.E. CSE department
  RewriteRule ^department-mba\\.html$ /department-me-cse.html [R=301,L]
</IfModule>
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml
</IfModule>
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/css "access plus 1 month"
  ExpiresByType application/javascript "access plus 1 month"
  # faculty data changes often: short cache so updates appear quickly
  ExpiresByType application/json "access plus 10 minutes"
  ExpiresByType image/svg+xml "access plus 1 month"
  ExpiresByType image/jpeg "access plus 1 month"
  ExpiresByType image/png "access plus 1 month"
  ExpiresByType image/webp "access plus 1 month"
</IfModule>
""")
print(len(PAGES), "pages:", ", ".join(PAGES))

# ---------------------------------------------------------------- photographs
# Re-apply the real MBEC photograph paths (image references only) after every build.
import sys as _sys; _sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import apply_images
print(len(apply_images.run(ROOT)), "image references applied")
