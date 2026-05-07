#!/usr/bin/env python3
"""Build remaining static pages from a shared chrome template.
   Run once to generate about.html, admissions.html, etc.
   This script is for build-time only and is NOT served. """
import os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent

CHROME_TOP = """<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{description}">
<meta name="keywords" content="Govt Primary Sindhi School, Primary school in Khanpur Sindh, Government school in Khanpur, Sindhi medium school, Khanpur school">
<meta name="theme-color" content="#1a6f3c">
<meta property="og:title" content="{title} — Govt Primary Sindhi School, Khanpur">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<title>{title} — Govt Primary Sindhi School, Khanpur</title>
<link rel="icon" type="image/svg+xml" href="assets/images/favicon.svg">
<link rel="canonical" href="./{slug}.html">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body data-page-title-key="{title_key}">
<a class="skip-link" href="#main">Skip to content</a>

<div class="topbar">
  <div class="wrap">
    <span data-i18n="site.tagline">Government Elementary School — Khanpur, Sindh</span>
    <span class="lang-switch" role="group" aria-label="Language">
      <span data-i18n="lang.label">Language:</span>
      <button type="button" data-lang="en" aria-pressed="true">English</button>
      <button type="button" data-lang="ur" aria-pressed="false">اردو</button>
      <button type="button" data-lang="sd" aria-pressed="false">سنڌي</button>
    </span>
  </div>
</div>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">
      <img class="brand-logo" src="assets/images/logo.svg" alt="" width="54" height="54">
      <span class="brand-text">
        <strong data-i18n="site.name">Govt Primary Sindhi School, Khanpur</strong>
        <span data-i18n="site.tagline">Government Elementary School — Khanpur, Sindh</span>
      </span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-nav" data-i18n="nav.toggle">Menu</button>
    <nav class="main-nav" id="primary-nav" aria-label="Primary">
      <ul>
        <li><a href="index.html" data-i18n="nav.home">Home</a></li>
        <li><a href="about.html" data-i18n="nav.about">About</a></li>
        <li><a href="admissions.html" data-i18n="nav.admissions">Admissions</a></li>
        <li><a href="teachers.html" data-i18n="nav.teachers">Teachers &amp; Staff</a></li>
        <li><a href="activities.html" data-i18n="nav.activities">Activities</a></li>
        <li><a href="announcements.html" data-i18n="nav.announcements">Announcements</a></li>
        <li><a href="gallery.html" data-i18n="nav.gallery">Gallery</a></li>
        <li><a href="contact.html" data-i18n="nav.contact">Contact</a></li>
      </ul>
    </nav>
  </div>
</header>

<main id="main">
"""

CHROME_BOTTOM = """</main>

<footer class="site-footer">
  <div class="wrap">
    <div>
      <h4 data-i18n="footer.about.title">About</h4>
      <p data-i18n="footer.about.body">A government primary school in Khanpur, Sindh.</p>
    </div>
    <div>
      <h4 data-i18n="footer.links.title">Quick Links</h4>
      <ul>
        <li><a href="about.html" data-i18n="nav.about">About</a></li>
        <li><a href="admissions.html" data-i18n="nav.admissions">Admissions</a></li>
        <li><a href="announcements.html" data-i18n="nav.announcements">Announcements</a></li>
        <li><a href="contact.html" data-i18n="nav.contact">Contact</a></li>
      </ul>
    </div>
    <div>
      <h4 data-i18n="footer.contact.title">Contact</h4>
      <p>
        <span data-i18n="con.address.body">Khanpur, Sindh, Pakistan</span><br>
        <span data-i18n="con.phone.body">+92-XXX-XXXXXXX</span><br>
        <span data-i18n="con.email.body">info@gpss-khanpur.example</span>
      </p>
    </div>
  </div>
  <p class="copyright" data-i18n="footer.copyright">© 2025 Govt Primary Sindhi School, Khanpur. All rights reserved.</p>
</footer>

<script src="assets/i18n/translations.js"></script>
<script src="assets/js/main.js"></script>
</body>
</html>
"""


PAGES = {
    "about": {
        "title": "About",
        "title_key": "nav.about",
        "description": "About Govt Primary Sindhi School, Khanpur — vision, mission, values, and curriculum.",
        "main": """  <section class="hero">
    <div class="wrap">
      <h1 data-i18n="about.title">About the School</h1>
      <p data-i18n="about.intro">Govt Primary Sindhi School, Khanpur was established to bring free, quality elementary education to children of Khanpur and surrounding villages.</p>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="grid cols-2">
        <div>
          <h2 data-i18n="about.vision.title">Our Vision</h2>
          <p data-i18n="about.vision.body">A model government primary school where every child gets a strong foundation.</p>
        </div>
        <div>
          <h2 data-i18n="about.mission.title">Our Mission</h2>
          <p data-i18n="about.mission.body">Provide free, inclusive, child-friendly primary education.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="alt">
    <div class="wrap">
      <h2 data-i18n="about.values.title">Our Values</h2>
      <div class="grid cols-3">
        <div class="card"><h3 data-i18n="about.values.v1">Respect for every child</h3></div>
        <div class="card"><h3 data-i18n="about.values.v2">Discipline with kindness</h3></div>
        <div class="card"><h3 data-i18n="about.values.v3">Honesty &amp; hard work</h3></div>
        <div class="card"><h3 data-i18n="about.values.v4">Pride in Sindhi language and culture</h3></div>
        <div class="card"><h3 data-i18n="about.values.v5">Equal opportunity for boys and girls</h3></div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <h2 data-i18n="about.curriculum.title">Curriculum</h2>
      <p data-i18n="about.curriculum.body">We follow the official Sindh Textbook Board curriculum.</p>
    </div>
  </section>
""",
    },

    "admissions": {
        "title": "Admissions",
        "title_key": "nav.admissions",
        "description": "Admissions at Govt Primary Sindhi School, Khanpur — eligibility, documents, fee, and how to apply.",
        "main": """  <section class="hero">
    <div class="wrap">
      <h1 data-i18n="adm.title">Admissions</h1>
      <p data-i18n="adm.intro">Admissions are open every academic year for Nursery to Class 5. There is no admission fee.</p>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="grid cols-2">
        <div>
          <h2 data-i18n="adm.eligibility.title">Eligibility</h2>
          <ul>
            <li data-i18n="adm.eligibility.e1">Nursery / Kachi: Age 4–5 years</li>
            <li data-i18n="adm.eligibility.e2">Class 1: Age 5–6 years</li>
            <li data-i18n="adm.eligibility.e3">Higher classes: As per age + previous school record</li>
          </ul>
        </div>
        <div>
          <h2 data-i18n="adm.docs.title">Required Documents</h2>
          <ul>
            <li data-i18n="adm.docs.d1">Child's B-Form (NADRA) — copy</li>
            <li data-i18n="adm.docs.d2">Parent's CNIC — copy</li>
            <li data-i18n="adm.docs.d3">2 recent passport-size photographs</li>
            <li data-i18n="adm.docs.d4">Previous school leaving certificate (if applicable)</li>
            <li data-i18n="adm.docs.d5">Vaccination record (recommended)</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="alt">
    <div class="wrap">
      <h2 data-i18n="adm.steps.title">How to Apply</h2>
      <ol>
        <li data-i18n="adm.steps.s1">Visit the school office on any working day.</li>
        <li data-i18n="adm.steps.s2">Collect or download the admission form below.</li>
        <li data-i18n="adm.steps.s3">Submit the completed form with required documents.</li>
        <li data-i18n="adm.steps.s4">Meet the Headmaster for a short interaction.</li>
        <li data-i18n="adm.steps.s5">Receive admission confirmation — usually the same day.</li>
      </ol>
      <p><a class="btn" href="assets/docs/admission-form.html" data-i18n="adm.download">Download Admission Form (PDF)</a></p>
    </div>
  </section>

  <section>
    <div class="wrap">
      <h2 data-i18n="adm.fee.title">Fee</h2>
      <div class="notice"><p class="mb-0" data-i18n="adm.fee.body">There is no tuition fee. Free textbooks are provided.</p></div>
    </div>
  </section>
""",
    },

    "teachers": {
        "title": "Teachers & Staff",
        "title_key": "nav.teachers",
        "description": "Meet the teachers and staff of Govt Primary Sindhi School, Khanpur.",
        "main": """  <section class="hero">
    <div class="wrap">
      <h1 data-i18n="teach.title">Teachers &amp; Staff</h1>
      <p data-i18n="teach.intro">Our teachers are qualified, government-recruited educators trained in primary teaching methods.</p>
    </div>
  </section>

  <section>
    <div class="wrap" style="overflow-x:auto">
      <table>
        <thead>
          <tr>
            <th data-i18n="teach.h.name">Name</th>
            <th data-i18n="teach.h.role">Designation</th>
            <th data-i18n="teach.h.qual">Qualification</th>
            <th data-i18n="teach.h.subj">Class / Subject</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>[Headmaster Name]</td><td>Headmaster</td><td>M.A., B.Ed.</td><td>Administration</td></tr>
          <tr><td>[Teacher Name 1]</td><td>Senior PST</td><td>B.A., B.Ed.</td><td>Class 5 — Sindhi, Social Studies</td></tr>
          <tr><td>[Teacher Name 2]</td><td>PST</td><td>B.A., B.Ed.</td><td>Class 4 — Mathematics, Science</td></tr>
          <tr><td>[Teacher Name 3]</td><td>PST</td><td>B.A., B.Ed.</td><td>Class 3 — English, Urdu</td></tr>
          <tr><td>[Teacher Name 4]</td><td>JST</td><td>F.A., PTC</td><td>Class 2 — All subjects</td></tr>
          <tr><td>[Teacher Name 5]</td><td>JST</td><td>F.A., PTC</td><td>Class 1 — All subjects</td></tr>
          <tr><td>[Teacher Name 6]</td><td>ECE Teacher</td><td>F.A., ECE Cert.</td><td>Nursery / Kachi</td></tr>
          <tr><td>[Staff Name 1]</td><td>Clerk</td><td>F.A.</td><td>Office &amp; Records</td></tr>
          <tr><td>[Staff Name 2]</td><td>Naib Qasid</td><td>—</td><td>Support Staff</td></tr>
        </tbody>
      </table>
      <p class="muted"><small>Names will be updated when official staff list is provided.</small></p>
    </div>
  </section>
""",
    },

    "activities": {
        "title": "Activities",
        "title_key": "nav.activities",
        "description": "Co-curricular and cultural activities at Govt Primary Sindhi School, Khanpur.",
        "main": """  <section class="hero">
    <div class="wrap">
      <h1 data-i18n="act.title">Student Activities</h1>
      <p data-i18n="act.intro">Beyond the classroom, students take part in a variety of activities.</p>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="grid cols-3">
        <div class="card"><h3 data-i18n="act.a1.title">Morning Assembly</h3><p data-i18n="act.a1.body">Anthem, dua, student speech.</p></div>
        <div class="card"><h3 data-i18n="act.a2.title">Sports Day</h3><p data-i18n="act.a2.body">Annual sports day.</p></div>
        <div class="card"><h3 data-i18n="act.a3.title">Sindhi Cultural Day</h3><p data-i18n="act.a3.body">Topi &amp; Ajrak Day celebrations.</p></div>
        <div class="card"><h3 data-i18n="act.a4.title">Independence Day</h3><p data-i18n="act.a4.body">14 August celebrations.</p></div>
        <div class="card"><h3 data-i18n="act.a5.title">Reading Club</h3><p data-i18n="act.a5.body">Weekly story reading.</p></div>
        <div class="card"><h3 data-i18n="act.a6.title">Health &amp; Hygiene</h3><p data-i18n="act.a6.body">Sessions on cleanliness.</p></div>
      </div>
    </div>
  </section>
""",
    },

    "announcements": {
        "title": "Announcements",
        "title_key": "nav.announcements",
        "description": "Latest announcements and notices from Govt Primary Sindhi School, Khanpur.",
        "main": """  <section class="hero">
    <div class="wrap">
      <h1 data-i18n="ann.title">Announcements &amp; News</h1>
      <p data-i18n="ann.intro">Latest notices, holidays, and events from the school.</p>
    </div>
  </section>

  <section>
    <div class="wrap">
      <ul class="ann-list">
        <li><span class="date">15 Apr 2025</span><div><strong>Annual Examinations Schedule</strong><br>Final exams for all classes will be held from 5–18 May 2025. Detailed datesheet will be displayed on the school notice board and shared with parents.</div></li>
        <li><span class="date">02 Apr 2025</span><div><strong>Admissions Open for New Session</strong><span class="badge">New</span><br>Admissions for Nursery to Class 5 are now open for the 2025–26 session. No fee. Visit office Mon–Sat, 8:00 AM – 1:00 PM.</div></li>
        <li><span class="date">23 Mar 2025</span><div><strong>Pakistan Day Celebrations</strong><br>Tableau, national songs and prize distribution. Parents are warmly invited.</div></li>
        <li><span class="date">10 Mar 2025</span><div><strong>Spring Holidays</strong><br>School will remain closed from 18–22 March for spring break.</div></li>
        <li><span class="date">15 Feb 2025</span><div><strong>Sindhi Topi &amp; Ajrak Day</strong><br>All students are encouraged to wear traditional Sindhi attire on Sunday, 1 December (or as announced by the Government of Sindh).</div></li>
        <li><span class="date">01 Feb 2025</span><div><strong>Parent–Teacher Meeting</strong><br>Held on the first Saturday of every month, 10:00 AM. All parents are requested to attend.</div></li>
        <li><span class="date">15 Jan 2025</span><div><strong>Free Health Check-up Camp</strong><br>Conducted in collaboration with the local BHU. All students were examined and given free vitamin supplements.</div></li>
      </ul>
    </div>
  </section>
""",
    },

    "gallery": {
        "title": "Gallery",
        "title_key": "nav.gallery",
        "description": "Photo gallery of Govt Primary Sindhi School, Khanpur — classrooms, events, and activities.",
        "main": """  <section class="hero">
    <div class="wrap">
      <h1 data-i18n="gal.title">Photo Gallery</h1>
      <p data-i18n="gal.intro">Glimpses of school life, classrooms, events and activities.</p>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="gallery">
        <figure><img src="assets/images/g1.svg" alt="School building" loading="lazy" width="400" height="240"><figcaption>School Building</figcaption></figure>
        <figure><img src="assets/images/g2.svg" alt="Classroom" loading="lazy" width="400" height="240"><figcaption>Classroom</figcaption></figure>
        <figure><img src="assets/images/g3.svg" alt="Playground" loading="lazy" width="400" height="240"><figcaption>Playground</figcaption></figure>
        <figure><img src="assets/images/g4.svg" alt="Library" loading="lazy" width="400" height="240"><figcaption>Library</figcaption></figure>
        <figure><img src="assets/images/g5.svg" alt="Independence Day" loading="lazy" width="400" height="240"><figcaption>Independence Day</figcaption></figure>
        <figure><img src="assets/images/g6.svg" alt="Students &amp; Teachers" loading="lazy" width="400" height="240"><figcaption>Students &amp; Teachers</figcaption></figure>
        <figure><img src="assets/images/g7.svg" alt="Sindhi Cultural Day" loading="lazy" width="400" height="240"><figcaption>Sindhi Cultural Day</figcaption></figure>
        <figure><img src="assets/images/g8.svg" alt="Sports Day" loading="lazy" width="400" height="240"><figcaption>Sports Day</figcaption></figure>
      </div>
      <p class="muted"><small>Photos are placeholders. Replace files in <code>assets/images/</code> with real school photos (JPG/WebP, &lt;200&nbsp;KB each recommended).</small></p>
    </div>
  </section>
""",
    },

    "contact": {
        "title": "Contact",
        "title_key": "nav.contact",
        "description": "Contact Govt Primary Sindhi School, Khanpur — phone, address, school hours, location map, and message form.",
        "main": """  <section class="hero">
    <div class="wrap">
      <h1 data-i18n="con.title">Contact Us</h1>
      <p data-i18n="con.intro">We welcome parents and visitors. Please feel free to contact us during school hours.</p>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="grid cols-2">
        <div>
          <div class="card">
            <h3 data-i18n="con.address.title">Address</h3>
            <p data-i18n="con.address.body">Govt Primary Sindhi School, Khanpur, Sindh, Pakistan.</p>
            <h3 data-i18n="con.phone.title">Phone</h3>
            <p><a href="tel:+92000000000" data-i18n="con.phone.body">+92-XXX-XXXXXXX</a></p>
            <h3 data-i18n="con.email.title">Email</h3>
            <p><a href="mailto:info@gpss-khanpur.example" data-i18n="con.email.body">info@gpss-khanpur.example</a></p>
            <h3 data-i18n="con.hours.title">School Hours</h3>
            <p data-i18n="con.hours.body">Monday – Saturday, 8:00 AM – 1:00 PM</p>
          </div>
        </div>

        <div>
          <h2 data-i18n="con.form.title">Send us a Message</h2>
          <form id="contact-form" novalidate>
            <div class="field">
              <label for="cf-name" data-i18n="con.form.name">Your Name</label>
              <input id="cf-name" name="name" type="text" required autocomplete="name">
            </div>
            <div class="field">
              <label for="cf-phone" data-i18n="con.form.phone">Phone Number</label>
              <input id="cf-phone" name="phone" type="tel" required autocomplete="tel">
            </div>
            <div class="field">
              <label for="cf-email" data-i18n="con.form.email">Email (optional)</label>
              <input id="cf-email" name="email" type="email" autocomplete="email">
            </div>
            <div class="field">
              <label for="cf-subject" data-i18n="con.form.subject">Subject</label>
              <input id="cf-subject" name="subject" type="text">
            </div>
            <div class="field">
              <label for="cf-message" data-i18n="con.form.message">Message</label>
              <textarea id="cf-message" name="message" rows="5" required></textarea>
            </div>
            <button class="btn" type="submit" data-i18n="con.form.send">Send Message</button>
            <p class="form-status" role="status" aria-live="polite"></p>
          </form>
        </div>
      </div>
    </div>
  </section>

  <section class="alt">
    <div class="wrap">
      <h2 data-i18n="con.map.title">Find Us on the Map</h2>
      <div class="map-wrap">
        <iframe
          title="Map showing Khanpur, Sindh"
          src="https://www.google.com/maps?q=Khanpur+Sindh+Pakistan&output=embed"
          loading="lazy"
          referrerpolicy="no-referrer-when-downgrade"
          allowfullscreen></iframe>
      </div>
      <p class="muted"><small>Note: The map currently points to Khanpur, Sindh. Once exact GPS coordinates are provided, the map will be updated to point to the school's exact location.</small></p>
    </div>
  </section>
""",
    },
}


def build():
    for slug, info in PAGES.items():
        title = info["title"]
        title_key = info["title_key"]
        desc = info["description"]
        main_html = info["main"]
        out = (
            CHROME_TOP.format(title=title, description=desc, slug=slug, title_key=title_key)
            + main_html
            + CHROME_BOTTOM
        )
        (ROOT / f"{slug}.html").write_text(out, encoding="utf-8")
        print("wrote", slug + ".html")


if __name__ == "__main__":
    build()
