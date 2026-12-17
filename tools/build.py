#!/usr/bin/env python3
"""Generates the CPAU static site pages into ../site (shared header/footer)."""
import os, json, re

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site")
DOMAIN = "https://www.cpau.example"  # CONFIRM: replace with CPAU's real domain

NAV = [
    ("about", "About", "about.html", []),
    ("what-we-do", "What We Do", "what-we-do.html", []),
    ("membership", "Membership", "membership.html", [("cpd-supervision", "CPD &amp; Supervision", "cpd-supervision.html")]),
    ("advocacy", "Advocacy + Events", "advocacy.html", [("advocacy", "Advocacy and Policy", "advocacy.html"), ("news-events", "Events", "news-events.html")]),
    ("resources", "Resources", "resources.html", [("get-help", "Get Help Now", "get-help.html"), ("how-are-you", "How's the Day Going?", "index.html#how-are-you")]),
    ("contact", "Contact", "contact.html", []),
]

EMAIL = "associationofugandaclinicalpsy@gmail.com"
PHONES = [("+256772429712", "+256 772 429 712"), ("+256790411240", "+256 790 411 240")]
POSTAL = "P.O. Box 1515, Mbalwa – Namugongo"
X_URL = "https://x.com/Uganda_CPAU"
FEEL_FAB = '<a class="feel-fab" href="index.html#how-are-you"><span aria-hidden="true">💬</span><span>How\'s the Day Going?</span></a>'

def C(text="Confirm"):
    return f'<span class="chip">{text}</span>'

SAMPLE = '<span class="chip">Sample</span>'

def header(active):
    def li(key, label, href, kids):
        cur = ' aria-current="page"' if key == active else ""
        if not kids:
            return f'<li><a href="{href}"{cur}>{label}</a></li>'
        parent = " current-parent" if any(k == active for k, _, _ in kids) else ""
        sub = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{l}</a></li>' for k, l, h in kids)
        return f'<li class="menu-item-has-children{parent}"><a href="{href}"{cur}>{label}</a><ul class="sub-menu">{sub}</ul></li>'
    items = "".join(li(*n) for n in NAV)
    return f'''<a class="btn btn-help skip" href="#main">Skip to Content</a>
<p class="notice">Draft website for CPAU review. Anything tagged {C()} needs sign-off before launch. Items tagged {SAMPLE} only show the layout.</p>
<a class="alert-bar" href="news-events.html#acgmhc-2027"><span class="ab-dot" aria-hidden="true"></span><span class="ab-tag">Deadline</span><span class="ab-text">Early bird registration for ACGMHC 2027 closes 31 December 2026</span><span class="ab-go">See Details →</span></a>
<div class="utility"><div class="util-in">
  <a href="mycpau.html"{" aria-current=\"page\"" if active == "mycpau" else ""}><b>MyCPAU</b></a>
</div></div>
<header class="site-header">
  <div class="hd">
    <a class="brand" href="index.html">
      <img src="assets/img/cpau-logo-96.jpg" width="52" height="52" alt="CPAU logo">
      <b>Clinical Psychologists Association Uganda<small>Excellence in Clinical Psychology</small></b>
    </a>
    <nav class="nav" aria-label="Main"><ul>{items}</ul></nav>
    <a class="btn btn-main btn-reg" href="register.html"{" aria-current=\"page\"" if active == "register" else ""}>Register Now</a>
  </div>
</header>'''

FOOTER = f'''<footer class="site-footer band">
  <div class="wrap">
    <div class="fgrid">
      <div>
        <h2>CPAU</h2>
        <p>The national association for clinical psychologists in Uganda</p>
        <p><i>Excellence in Clinical Psychology</i></p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a><br>{"<br>".join(f'<a href="tel:{t}">{d}</a>' for t, d in PHONES)}<br>{POSTAL}</p>
        <p><a href="{X_URL}" rel="noopener">X: @Uganda_CPAU</a> · <a href="https://ug.linkedin.com/in/clinical-psychologists-association-uganda-05a7a33a9" rel="noopener">LinkedIn</a></p>
      </div>
      <div>
        <h2>For the Public</h2>
        <ul>
          <li><a href="get-help.html">Get Help Now</a></li>
          <li><a href="find-a-psychologist.html">Find a Clinical Psychologist</a></li>
          <li><a href="what-we-do.html#roles">Who Does What in Mental Health</a></li>
          <li><a href="resources.html">Resources</a></li>
          <li><a href="news-events.html">News and Events</a></li>
          <li><a href="news-events.html#brief">The CPAU Brief</a></li>
          <li><a href="gallery.html">Gallery</a></li>
          <li><a href="merch.html">Merch</a></li>
        </ul>
      </div>
      <div>
        <h2>For Psychologists</h2>
        <ul>
          <li><a href="membership.html">Membership</a></li>
          <li><a href="cpd-supervision.html">CPD and Supervision</a></li>
          <li><a href="register.html">Register Now</a></li>
          <li><a href="mycpau.html">MyCPAU</a></li>
          <li><a href="committees.html">Committees</a></li>
          <li><a href="about.html#governance">Governance and AGM</a></li>
          <li><a href="advocacy.html">Advocacy</a></li>
        </ul>
      </div>
      <div>
        <h2>In an Emergency</h2>
        <p>Call <b>999 or 112</b><br>Mental Health Uganda helpline: <b>0800 21 21 21</b> (toll-free)</p>
        <p><a href="contact.html">Contact CPAU</a></p>
      </div>
    </div>
    <div class="fine">
      <p>CPAU is a professional association and does not provide crisis services. Information on this site does not replace assessment or care from a qualified professional</p>
      <div class="copy-row">
        <p><a href="privacy.html">Privacy Policy</a> · © 2026 Clinical Psychologists Association Uganda (CPAU)</p>
        <iframe class="maker" src="assets/midasrdt/MidasRDT-interactive.html" title="Created &amp; Gifted by MidāsRDT" width="214" height="44" loading="lazy"></iframe>
      </div>
    </div>
  </div>
</footer>
{FEEL_FAB}'''

PAGES = []
def page(key, filename, title, desc, body, extra_head=""):
    PAGES.append((key, filename, title, desc, body))
    full_title = f"{title} | CPAU" if key != "home" else "Clinical Psychologists Association Uganda (CPAU)"
    html = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}/{'' if filename == 'index.html' else filename}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Clinical Psychologists Association Uganda">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{DOMAIN}/assets/img/cpau-logo.jpg">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/styles.css">
{extra_head}</head>
<body>
{header(key)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(OUT, filename), "w", encoding="utf-8") as f:
        f.write(html)

def hero(title, lead, crumb):
    return f'''<section class="band hero" aria-labelledby="page-title">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / {crumb}</p>
    <h1 id="page-title">{title}</h1>
    <p>{lead}</p>
  </div>
</section>'''

HELP_STRIP = '''<section class="band tint" aria-label="Urgent help">
  <div class="wrap help-strip">
    <p><b>Need help now?</b> In an emergency call 999 or 112. For free, confidential support call Mental Health Uganda on 0800 21 21 21.</p>
    <a class="btn btn-help" href="get-help.html">Get Help Now</a>
  </div>
</section>'''

FEEL = [
    ("well", "😊", "Doing Well",
     "Glad to hear it. Keep doing what helps you, and check in on someone close to you today. You could pass on the helpline numbers to someone who might need them one day",
     '<a class="btn btn-line" href="get-help.html#lines">See the Helplines</a>'),
    ("okay", "🙂", "Getting By",
     "Getting by still takes effort. Sleep, time outside and talking to someone you trust all help. If it's been hard for a few weeks, a clinical psychologist can help you work out what's going on",
     '<a class="btn btn-line" href="find-a-psychologist.html">Find a Clinical Psychologist</a>'),
    ("worried", "😟", "Stressed or Worried",
     "Talking it through helps more than holding it in. Mental Health Uganda's free, confidential helpline is on <a href=\"tel:0800212121\">0800 21 21 21</a>",
     '<a class="btn btn-line" href="get-help.html">See Where to Get Help</a>'),
    ("low", "😔", "Low or Struggling",
     "You don't have to carry this alone. Call <a href=\"tel:0800212121\">0800 21 21 21</a> for free, confidential support, or talk to a health worker at your nearest health centre",
     '<a class="btn btn-help" href="get-help.html">Get Help Now</a>'),
    ("danger", "🆘", "In Danger Right Now",
     "Call <a href=\"tel:999\">999</a> or <a href=\"tel:112\">112</a> now, or go to the emergency department of the nearest hospital. If it's someone else, stay with them",
     '<a class="btn btn-help" href="tel:999">Call 999</a>'),
]
FEEL_SECTION = f'''<section class="band feel" id="how-are-you" aria-labelledby="feel-h">
  <div class="wrap">
    <h2 id="feel-h">How's the Day Going?</h2>
    <p class="lead">Tap the one that fits, and we'll point you to something useful. Nothing you choose here is saved</p>
    <ul class="feel-options">{"".join(f'<li><a href="#feel-{k}"><span aria-hidden="true">{e}</span> {label}</a></li>' for k, e, label, _, _ in FEEL)}</ul>
    {"".join(f'<div class="feel-answer" id="feel-{k}" tabindex="-1"><h3>{label}</h3><p>{text}</p>{btn}</div>' for k, e, label, text, btn in FEEL)}
  </div>
</section>'''
CRISIS_LINES = f'''<ul class="lines">
  <li><b>Police and Emergencies</b><a href="tel:999">999 or 112</a><small>Free from any phone, any time</small></li>
  <li><b>Mental Health Uganda Helpline</b><a href="tel:0800212121">0800 21 21 21</a><small>Toll-free, Monday to Friday, 8:30 AM to 5:00 PM. Confidential support from trained counsellors</small></li>
  <li><b>Butabika National Referral Hospital</b><a href="tel:0800211306">0800 211 306</a><small>The hospital's toll-free line, open 24 hours</small></li>
  <li><b>Sauti 116 Child Helpline</b><a href="tel:116">116</a><small>Free, for children and anyone worried about a child</small></li>
</ul>
<p class="small" style="margin-top:12px">Helpline numbers verified December 2026. If you're in immediate danger, call 999 or 112, or go to the nearest hospital emergency department</p>'''

# Uganda's districts by region (136), plus the 10 cities that UBOS counts separately (146 in all)
DISTRICTS = {
    "Central": ["Buikwe", "Bukomansimbi", "Butambala", "Buvuma", "Gomba", "Kalangala", "Kalungu", "Kampala (Capital City)",
                "Kassanda", "Kayunga", "Kiboga", "Kyankwanzi", "Kyotera", "Luweero", "Lwengo", "Lyantonde", "Masaka",
                "Masaka City", "Mityana", "Mpigi", "Mubende", "Mukono", "Nakaseke", "Nakasongola", "Rakai", "Sembabule", "Wakiso"],
    "Eastern": ["Amuria", "Budaka", "Bududa", "Bugiri", "Bugweri", "Bukedea", "Bukwo", "Bulambuli", "Busia", "Butaleja",
                "Butebo", "Buyende", "Iganga", "Jinja", "Jinja City", "Kaberamaido", "Kalaki", "Kaliro", "Kamuli", "Kapchorwa",
                "Kapelebyong", "Katakwi", "Kibuku", "Kumi", "Kween", "Luuka", "Manafwa", "Mayuge", "Mbale", "Mbale City",
                "Namayingo", "Namisindwa", "Namutumba", "Ngora", "Pallisa", "Serere", "Sironko", "Soroti", "Soroti City", "Tororo"],
    "Northern": ["Abim", "Adjumani", "Agago", "Alebtong", "Amolatar", "Amudat", "Amuru", "Apac", "Arua", "Arua City", "Dokolo",
                 "Gulu", "Gulu City", "Kaabong", "Karenga", "Kitgum", "Koboko", "Kole", "Kotido", "Kwania", "Lamwo", "Lira",
                 "Lira City", "Madi-Okollo", "Maracha", "Moroto", "Moyo", "Nabilatuk", "Nakapiripirit", "Napak", "Nebbi", "Nwoya",
                 "Obongi", "Omoro", "Otuke", "Oyam", "Pader", "Pakwach", "Terego", "Yumbe", "Zombo"],
    "Western": ["Buhweju", "Buliisa", "Bundibugyo", "Bunyangabu", "Bushenyi", "Fort Portal City", "Hoima", "Hoima City", "Ibanda",
                "Isingiro", "Kabale", "Kabarole", "Kagadi", "Kakumiro", "Kamwenge", "Kanungu", "Kasese", "Kazo", "Kibaale",
                "Kikuube", "Kiruhura", "Kiryandongo", "Kisoro", "Kitagwenda", "Kyegegwa", "Kyenjojo", "Masindi", "Mbarara",
                "Mbarara City", "Mitooma", "Ntoroko", "Ntungamo", "Rubanda", "Rubirizi", "Rukiga", "Rukungiri", "Rwampara", "Sheema"],
}
assert sum(len(v) for v in DISTRICTS.values()) == 146, sum(len(v) for v in DISTRICTS.values())
def district_options(first="Choose your district"):
    groups = "".join(
        f'<optgroup label="{r} Region" data-group="{r}">' + "".join(f"<option>{d}</option>" for d in ds) + "</optgroup>"
        for r, ds in DISTRICTS.items())
    return f'<option value="">{first}</option>{groups}'

EVENTS = [
    ("22", "Jan", "Trauma-Focused Therapy in Low-Resource Settings", "Half-day workshop · Kampala and online · 4 CPD points"),
    ("12", "Feb", "Group Supervision for Early-Career Psychologists", "Evening session · Online · 2 CPD points"),
    ("19", "Mar", "Ethics in Practice: Confidentiality and the Mental Health Act 2018", "Seminar · Gulu · 3 CPD points"),
    ("10", "Apr", "Clinical Supervision Session: Central Region", "Supervision session · UHMG Complex, Ntinda · CPD points to be announced"),
]
def events_html(n):
    rows = "".join(
        f'<li><time datetime="2027-{["Jan","Feb","Mar","Apr"].index(m)+1:02d}-{d}"><span>{d}</span>{m} 2027</time><div><h3>{t}</h3><p>{p}</p>'
        f'</div></li>'
        for i, (d, m, t, p) in enumerate(EVENTS[:n])
    )
    return f'<p class="small">{SAMPLE} These sessions show the layout only. They are not real events.</p><ul class="events">{rows}</ul>'

SCENE = '<img class="scene" src="assets/img/hero-tree.svg" width="1440" height="380" alt="Illustration: two people talking on a bench under a shade tree, with green hills and a lake behind them">'

def stat_block():
    return f'''<p class="big">6 of 344</p>
<p style="font-size:20px;color:#fff;margin:8px 0 0;text-align:left">licensed clinical psychologists work in public health institutions</p>
<div class="bar" role="img" aria-label="6 out of 344, under 2 percent"><i style="width:1.74%"></i></div>
<p class="src">Source: Dr. Hafsa Lukwata, Assistant Commissioner for Mental Health, Ministry of Health, reported by The Independent, May 2025</p>'''

# ---------------------------------------------------------------- HOME
org_schema = {
    "@context": "https://schema.org", "@type": "Organization",
    "name": "Clinical Psychologists Association Uganda", "alternateName": "CPAU",
    "slogan": "Excellence in Clinical Psychology",
    "url": DOMAIN, "logo": DOMAIN + "/assets/img/cpau-logo.jpg",
    "areaServed": "Uganda",
}
home = f'''<section class="band hero home-hero" aria-labelledby="page-title">
  <div class="wrap">
    <h1 id="page-title">Clinical Psychology, Within Reach of Every Ugandan</h1>
    <p>We train and support our members, hold them to a shared ethical standard, and work with the Ministry of Health so that more people can see a clinical psychologist</p>
    <div class="actions"><a class="btn btn-help" href="get-help.html">Get Help Now</a><a class="btn btn-line" href="membership.html">Apply for Membership</a></div>
  </div>
  {SCENE}
</section>

<section class="band" aria-labelledby="who">
  <div class="wrap">
    <h2 id="who">Who Are You?</h2>
    <div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr))">
      <a class="card" href="get-help.html"><h3>I Need Support</h3><span>For myself or someone close to me</span></a>
      <a class="card" href="membership.html"><h3>I Am a Clinical Psychologist</h3><span>Membership, CPD and supervision</span></a>
      <a class="card" href="membership.html#students"><h3>I Am a Student or Trainee</h3><span>The training path and student membership</span></a>
      <a class="card" href="advocacy.html"><h3>I Work in Government or with a Partner</h3><span>Our policy work and position statements</span></a>
      <a class="card" href="contact.html#media"><h3>I Am a Journalist</h3><span>Facts, spokespeople and media contacts</span></a>
    </div>
  </div>
</section>

{HELP_STRIP}

{FEEL_SECTION}

<section class="band" aria-labelledby="do">
  <div class="wrap">
    <h2 id="do">What We Do</h2>
    <p class="lead">CPAU sets and upholds the standards clinical psychologists in Uganda work by, and we push for something simpler too: that anyone in Uganda who needs psychological care can get it</p>
    <div class="grid">
      <a class="card" href="cpd-supervision.html"><h3>Training and CPD</h3><span>Short courses and workshops that keep members' skills current</span></a>
      <a class="card" href="cpd-supervision.html#supervision"><h3>Clinical Supervision</h3><span>Structured case discussion with experienced colleagues</span></a>
      <a class="card" href="what-we-do.html#ethics"><h3>Ethics and Standards</h3><span>A code of conduct for members, and action when it is broken</span></a>
      <a class="card" href="advocacy.html"><h3>Advocacy</h3><span>Pressing for clinical psychologists in public hospitals</span></a>
    </div>
  </div>
</section>

<section class="band dark" aria-labelledby="adv">
  <div class="wrap cols">
    <div>{stat_block()}</div>
    <div>
      <h2 id="adv">Making the Case for More Psychologists in Public Care</h2>
      <p>Most people who need psychological care in Uganda can't get it through a public hospital, and most regional referral hospitals have no clinical psychologist at all. We've got to do something about it, and we are: CPAU sits on the Ministry of Health's National Mental Health Technical Working Group, where national mental health plans are made.</p>
      <a class="btn btn-help" href="advocacy.html#road">Follow Our Progress</a>
    </div>
  </div>
</section>

<section class="band tint" aria-labelledby="cpd">
  <div class="wrap cols">
    <div>
      <h2 id="cpd">Upcoming CPD Sessions</h2>
      {events_html(3)}
      <div class="actions"><a class="btn btn-main" href="cpd-supervision.html">See All CPD Sessions</a></div>
    </div>
    <div>
      <h2>Join CPAU</h2>
      <p>Membership brings you CPD, supervision, ethics guidance and a say in national mental health policy. Students in clinical psychology training can join too.</p>
      <a class="btn btn-main" href="membership.html">Apply for Membership</a>
    </div>
  </div>
</section>
'''
page("home", "index.html", "Home",
     "The national association for clinical psychologists in Uganda. Find support, join CPAU, and follow our CPD, supervision and advocacy work.",
     home, f'<script type="application/ld+json">{json.dumps(org_schema)}</script>\n')

COMMITTEES = [
  ("finance", "Finance Committee",
   "Plans and tracks CPAU's budget, advises on long-term financial sustainability and supports fundraising, grants and sponsorship",
   ["Draws up the annual budget and checks spending against it", "Reviews income, spending and financial procedures", "Keeps CPAU's resources accountable and reports to the Executive Committee"],
   "Budget approved and monitored every quarter, spending kept within the agreed limit, and at least one fundraising initiative a year"),
  ("audit", "Audit and Risk Committee",
   "Works independently to check that CPAU's money, controls and compliance are sound, separate from the Finance Committee's planning role",
   ["Reviews financial reports, internal controls and governance", "Oversees internal and external audits and follows up their findings", "Identifies financial, legal, operational and reputational risks"],
   "Annual audit completed and findings closed on time, and the risk register reviewed at least twice a year"),
  ("training", "Training and Professional Development Committee",
   "Keeps members learning and growing throughout their careers",
   ["Finds out what training members need", "Organises CPD-accredited trainings, workshops, conferences and seminars", "Supports mentorship and supervision for early-career psychologists"],
   "CPD-accredited activities held each year, member attendance, and at least one mentorship initiative a year"),
  ("ethics", "Ethics and Standards Committee",
   "Upholds ethical practice and professional standards, guided by CPAU's code of conduct",
   ["Develops, reviews and shares ethical guidelines", "Receives and investigates complaints, and decides whether there is a case to answer", "Refers cases to the Disciplinary Committee for a hearing"],
   None),
  ("research", "Research and Development Committee",
   "Promotes research, evidence-based practice and scholarly publications by members",
   ["Supports member-led research and research partnerships", "Helps share mental health research findings", "Works with the Communications Committee to raise the profile of CPAU's scholarly work"],
   "Research collaborations or publications supported each year, and at least one activity to share findings a year"),
  ("advocacy", "Advocacy and Partnerships Committee",
   "Builds CPAU's influence, partnerships and mental health advocacy",
   ["Leads advocacy and public awareness campaigns", "Builds partnerships with institutions and organisations", "Represents CPAU at national, regional and professional forums"],
   "New partnerships secured each year, and advocacy or outreach activities held each year"),
  ("membership", "Membership and Welfare Committee",
   "Helps CPAU grow, keeps members engaged and looks after their welfare",
   ["Recruits and welcomes new members, and works to keep them", "Checks membership applications and keeps membership records", "Responds to welfare concerns and runs networking forums"],
   "Membership growth, member retention, and at least one networking forum a year"),
  ("communications", "Editorial, Communications and Public Relations Committee",
   "Looks after CPAU's communications, branding and public image",
   ["Runs CPAU's social media, publicity and media relations", "Produces newsletters, IEC materials and communication content", "Publishes reports, newsletters, journals and policy briefs"],
   "How often the newsletter and website are updated, media engagements each year, and social media growth"),
  ("disciplinary", "Disciplinary Arbitration, Reconciliation and Conflict Resolution Committee",
   "Hears disciplinary cases and helps resolve disputes fairly and confidentially. Its members and Chair are elected at the AGM",
   ["Hears cases referred by the Ethics and Standards Committee", "Offers mediation and reconciliation", "Recommends corrective, restorative or disciplinary action to the Executive Committee"],
   None),
]


def committee_item(key, name, purpose, duties, kpi, prefix="c"):
    lis = "".join(f"<li>{d}</li>" for d in duties)
    k = f'<p class="small"><b>How it\'s measured</b><br>{kpi}</p>' if kpi else ""
    return f'''<details id="{prefix}-{key}"><summary>{name}</summary>
        <p>{purpose}</p>
        <ul class="ticks">{lis}</ul>{k}
      </details>'''

# ---------------------------------------------------------------- ABOUT
EXCO = [("President", "Vivian Olgah Kudda"), ("Vice President", "Grace Bikumbi"), ("Executive Secretary", "Eric Akwarat"),
        ("Finance Secretary", "B. Akello Pauline"), ("Publicity Secretary", "Augustine Mutale"),
        ("Central Region Representative", "Nazziwa Sheillah"), ("Eastern Region Representative", "Suzan Akwii"),
        ("Northern Region Representative", "Ivan Okware"), ("Western Region Representative", "Ponsiano Nicholas Tizihaboona")]
BOARD = [("President", "Dr. Kizza Dorothy"), ("Vice President", "Dr. Kizito Simon"), ("General Secretary", "Ms. Lamwaka Obalim Grace"),
         ("Member", "Assoc. Prof. Kasujja Roscoe"), ("Member", "Mr. Nsereko Roger James"), ("Member", "Dr. Akellot Josephine"),
         ("Board Member, Research and Development", "Dr. Paul Bangirana"), ("Board Member, Research and Development", "Dr. Richard Mpango")]

def person_slug(n):
    return "p-" + re.sub(r"[^a-z]+", "-", n.lower().replace("assoc. prof.", "").replace("dr. ", "").replace("mr. ", "").replace("ms. ", "")).strip("-")

def initials(n):
    words = [w for w in n.replace("Assoc. Prof.", "").split() if w not in ("Dr.", "Mr.", "Ms.") and w[0].isalpha()]
    return (words[0][0] + (words[-1][0] if len(words) > 1 else "")).upper()

def people(rows):
    cards = "".join(
        f'<li class="person" id="{person_slug(n)}"><span class="ph" aria-hidden="true">{initials(n)}</span>'
        f'<span class="nm">{n}</span>'
        f'<a class="rl" href="#{person_slug(n)}" data-profile data-name="{n}" data-role="{r}" data-initials="{initials(n)}">{r}</a></li>'
        for r, n in rows)
    return f'<ul class="people">{cards}</ul>'


about = hero("About CPAU",
  "The national professional body uniting qualified clinical psychologists across Uganda", "About") + f'''
<section class="band" aria-labelledby="mission">
  <div class="wrap cols">
    <div>
      <h2 id="mission">Who We Are</h2>
      <p>CPAU brings Uganda's qualified clinical psychologists together under one professional body. Since we were founded in 2025, we've worked to raise standards of ethical clinical practice, promote mental health research, and push for psychological care that's evidence-based and within reach of people across the country.</p>
    </div>
    <img src="assets/img/cpau-logo.jpg" width="320" height="320" alt="CPAU logo: the Greek letter psi inside a green ring reading Clinical Psychologists Association Uganda, with the tagline Excellence in Clinical Psychology" style="justify-self:center;border-radius:50%">
  </div>
</section>

<section class="band tint" aria-labelledby="pillars">
  <div class="wrap">
    <div class="cols">
      <div>
        <h2 id="vision">Our Vision</h2>
        <p class="lead">To be a leading professional body advancing mental health and psychological well-being through excellence in clinical psychology</p>
      </div>
      <div>
        <h2 id="mission">Our Mission</h2>
        <p class="lead">To uphold ethical standards, professional development, clinical supervision, quality assurance, practice and research, and to advocate for the integration of clinical psychology in the health, education and social systems</p>
      </div>
    </div>
    <h2 id="values" style="margin-top:48px">Our Values</h2>
    <div class="vtree">
      <div class="vt-root"><span class="vt-root-c"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="7" r="3"/><circle cx="5.5" cy="9" r="2.2"/><circle cx="18.5" cy="9" r="2.2"/><path d="M7 20v-1.5a5 5 0 0 1 10 0V20M2 19v-1a3.5 3.5 0 0 1 4.5-3.3M22 19v-1a3.5 3.5 0 0 0-4.5-3.3"/></svg><strong>CPAU</strong><span>is</span></span></div>
      <ol class="vt-nodes" aria-label="CPAU is P, I, I, I, E, E">
      <li id="val-0" class="vt-n" style="--c:#1c4f24;--t:#fff"><button type="button" class="vt-flip" aria-pressed="false" aria-label="P stands for Professionalism"><span class="vt-inner"><span class="vt-front" aria-hidden="true">P</span><span class="vt-back"><span class="vt-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg></span><span class="vt-name">Professionalism</span></span></span></button></li>
      <li id="val-1" class="vt-n" style="--c:#276b31;--t:#fff"><button type="button" class="vt-flip" aria-pressed="false" aria-label="I stands for Integrity"><span class="vt-inner"><span class="vt-front" aria-hidden="true">I</span><span class="vt-back"><span class="vt-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/></svg></span><span class="vt-name">Integrity</span></span></span></button></li>
      <li id="val-2" class="vt-n" style="--c:#2f7d3a;--t:#fff"><button type="button" class="vt-flip" aria-pressed="false" aria-label="I stands for Innovation and Research"><span class="vt-inner"><span class="vt-front" aria-hidden="true">I</span><span class="vt-back"><span class="vt-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/></svg></span><span class="vt-name">Innovation and Research</span></span></span></button></li>
      <li id="val-3" class="vt-n" style="--c:#4a9435;--t:#fff"><button type="button" class="vt-flip" aria-pressed="false" aria-label="I stands for Inclusivity"><span class="vt-inner"><span class="vt-front" aria-hidden="true">I</span><span class="vt-back"><span class="vt-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg></span><span class="vt-name">Inclusivity</span></span></span></button></li>
      <li id="val-4" class="vt-n" style="--c:#8dc63f;--t:#17261b"><button type="button" class="vt-flip" aria-pressed="false" aria-label="E stands for Excellence"><span class="vt-inner"><span class="vt-front" aria-hidden="true">E</span><span class="vt-back"><span class="vt-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"/></svg></span><span class="vt-name">Excellence</span></span></span></button></li>
      <li id="val-5" class="vt-n" style="--c:#b5db7a;--t:#17261b"><button type="button" class="vt-flip" aria-pressed="false" aria-label="E stands for Evidence-Based Practice"><span class="vt-inner"><span class="vt-front" aria-hidden="true">E</span><span class="vt-back"><span class="vt-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M9 17v-3"/><path d="M12 17v-6"/><path d="M15 17v-4"/></svg></span><span class="vt-name"><span class="nw">Evidence-Based</span> Practice</span></span></span></button></li>
      </ol>
    </div>
    <h2 id="pillars" style="margin-top:48px">Our Core Objectives</h2>
    <div class="obj-grid">
      <div class="obj"><span class="obj-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v18M7 21h10M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/></svg></span><h3>Professional Standards and Ethics</h3><p>High standards of clinical training, ethical practice and continuing professional development for clinical psychologists in Uganda</p></div>
      <div class="obj"><span class="obj-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10v4h4l7 4V6L7 10zM17 9a4 4 0 0 1 0 6"/></svg></span><h3>Advocacy and Policy</h3><p>Working with the Ministry of Health, Parliament, hospitals and training institutions to build clinical psychology into Uganda's health system</p></div>
      <div class="obj"><span class="obj-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/></svg></span><h3>Research and Innovation</h3><p>Locally grounded psychological research, clinical assessment tools and evidence-based interventions</p></div>
      <div class="obj"><span class="obj-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15.5 14.2c3 .2 5.5 2.6 5.5 5.8"/></svg></span><h3>Member Support and Networking</h3><p>Connecting clinical psychologists in every region of Uganda, and in the diaspora, for peer supervision, mentorship and collaboration</p></div>
    </div>
    <details class="board" style="margin-top:28px"><summary><h3>Our Objectives in Full (CPAU Constitution, Article 3)</h3></summary>
      <ol class="const-list" type="a">
        <li>To advance clinical psychology as a science, a profession and a means of promoting human welfare, from training and internship into practice</li>
        <li>To develop an objective and experimental approach to the problems of clinical psychology among professionals</li>
        <li>To advise the Government on the causes, treatment, rehabilitation and prevention of mental disorders and allied conditions, and to provide consultation services to the public on cases referred to members by individuals, institutions or organisations</li>
        <li>To improve the competencies of clinical psychology and clinical psychologists through high standards of professional ethics, conduct, education and achievement</li>
        <li>To work with universities, mental hospitals, general hospitals, the public service, consultation firms, community mental health centres, research organisations, the criminal justice system, special education institutions and others, within their existing structures and strategies, to develop programmes that improve their performance and service delivery</li>
        <li>To prepare and publish papers, periodicals and pamphlets, and to organise symposia, seminars, conferences and exhibitions that raise awareness of the discipline and inform the community about mental health</li>
        <li>To promote, develop and maintain networks with national and international professional bodies</li>
        <li>To hold periodic meetings of members, promote collaboration and cooperation, and foster the interests and welfare of members</li>
        <li>To raise funds through contributions and donations, and to build projects that generate funds for the Association's activities</li>
        <li>To do all other lawful things that help achieve these objectives</li>
      </ol>
    </details>
  </div>
</section>

<section class="band" id="governance" aria-labelledby="gov">
  <div class="wrap gov-one">
    <h2 id="gov">Leadership and Governance</h2>
    <p>CPAU is governed by its General Assembly, which meets as the Annual General Meeting (AGM), together with an Advisory Board and a regionally representative Executive Committee elected to run the association nationally.</p>
    <div id="leadership">
      <details class="board"><summary><h3>Executive Committee</h3></summary>
        {people(EXCO)}
      </details>
      <details class="board"><summary><h3>Board</h3></summary>
        {people(BOARD)}
      </details>
      <details class="board" id="service"><summary><h3>Service in CPAU</h3></summary>
        <p>CPAU's work is driven by its members, advancing clinical training, ethical standards and mental health advocacy across Uganda. Find out how to get involved: see our committees and how to join one</p>
        <h4 class="our-comm">Our Committees</h4>
        <div class="cols">
          <div>{"".join(committee_item(*c, prefix="j") for c in COMMITTEES[:5])}</div>
          <div>{"".join(committee_item(*c, prefix="j") for c in COMMITTEES[5:])}</div>
        </div>
        <p class="small" style="margin:18px 0 8px"><a href="committees.html#eoi">Send an Expression of Interest</a></p>
      </details>
    </div>
  </div>
</section>
<dialog class="profile-dlg" aria-labelledby="pd-name">
  <span class="ph pd-ph" aria-hidden="true"></span>
  <h2 id="pd-name"></h2>
  <p class="pd-role"></p>
  <p>Profile to come {C("Send a short bio and photo")}</p>
  <form method="dialog"><button class="btn btn-main" type="submit">Close</button></form>
</dialog>

<section class="band tint" id="partners" aria-labelledby="part">
  <div class="wrap">
    <h2 id="part">Partnerships and Affiliations</h2>
    <p>CPAU works with universities, referral hospitals, government health agencies and regional mental health organisations to strengthen clinical psychology training and services in Uganda. Formal Memoranda of Understanding (MOUs) and international affiliations will be listed here as agreements are finalised.</p>
    <div class="grid">
      <div class="card"><h3>Ministry of Health Uganda</h3><span>Including the National Mental Health Technical Working Group</span></div>
      <div class="card"><h3>Uganda Association of Psychiatrists</h3><span>A sister professional body</span></div>
      <div class="card"><h3>Uganda Counselling Association</h3><span>A sister professional body</span></div>
      <div class="card"><h3>Uganda National Mental Health Conference</h3><span>Where we take our case to government and the wider sector</span></div>
    </div>
  </div>
</section>
'''
page("about", "about.html", "About Us",
     "Who CPAU is: founded in 2025, based in Mbalwa – Namugongo, its objectives, Executive Committee, governance and partnerships.", about)

# ---------------------------------------------------------------- WHAT WE DO
wwd = hero("What We Do",
  "We support clinical psychologists to practise well, and we work to bring their care within reach of more Ugandans", "What We Do") + f'''
<section class="band" aria-labelledby="services">
  <div class="wrap">
    <h2 id="services">Our Work</h2>
    <div class="grid">
      <div class="card"><h3>Continuing Professional Development</h3><span>Workshops and short courses so members keep up with new knowledge and methods</span><a href="cpd-supervision.html">See CPD sessions</a></div>
      <div class="card"><h3>Clinical Supervision</h3><span>Structured sessions where members talk through their cases with experienced colleagues</span><a href="cpd-supervision.html#supervision">How supervision works</a></div>
      <div class="card" id="ethics"><h3>Ethics and Standards</h3><span>A code of conduct for members, guidance on difficult cases, and a way for the public to raise concerns.</span><a href="contact.html">Raise a concern</a></div>
      <div class="card"><h3>Advocacy and Policy</h3><span>Pressing government for psychologists in public hospitals, and for clinical psychology to be recognised in the health workforce.</span><a href="advocacy.html">Our advocacy</a></div>
      <div class="card"><h3>Public Education</h3><span>Talks and information that explain mental illness, what helps, and why asking for help is nothing to be ashamed of.</span><a href="get-help.html">Get help</a></div>
    </div>
  </div>
</section>

<section class="band tint" id="roles" aria-labelledby="rl">
  <div class="wrap">
    <h2 id="rl">Who Does What in Mental Health Care?</h2>
    <p class="lead">Four kinds of professional work in Uganda's mental health services, and knowing the difference helps you ask for the right one</p>
    <div class="table-wrap">
      <table class="stack">
        <thead><tr><th scope="col">Professional</th><th scope="col">What They Do</th><th scope="col">Prescribe Medicine?</th></tr></thead>
        <tbody>
          <tr class="us"><th scope="row">Clinical psychologist</th><td data-label="What They Do">Assesses and treats mental health conditions with talking therapies backed by research. Trained to master's level in clinical psychology, with supervised clinical practice.</td><td data-label="Prescribe Medicine?">No</td></tr>
          <tr><th scope="row">Psychiatrist</th><td data-label="What They Do">A medical doctor who specialises in mental illness, diagnoses conditions and manages treatment, including medicine.</td><td data-label="Prescribe Medicine?">Yes</td></tr>
          <tr><th scope="row">Psychiatric clinical officer</th><td data-label="What They Do">A clinician trained in mental health who often leads care at district and regional level.</td><td data-label="Prescribe Medicine?">Yes</td></tr>
          <tr><th scope="row">Counsellor</th><td data-label="What They Do">Gives talking support for life problems, stress and adjustment, and refers people on when more care is needed.</td><td data-label="Prescribe Medicine?">No</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small" style="margin-top:12px">Psychiatrists are registered by the Uganda Medical and Dental Practitioners Council, and psychiatric clinical officers by the Allied Health Professionals Council. Uganda does not yet have a council set up only for psychologists, so CPAU checks each member's qualifications when they join.</p>
  </div>
</section>

<section class="band" aria-labelledby="when">
  <div class="wrap cols">
    <div>
      <h2 id="when">When to See a Clinical Psychologist</h2>
      <p>Many people see a clinical psychologist for low mood, worry, trauma, grief, sleep problems, or problems with alcohol or drugs. Parents often come about a child's behaviour or learning. You don't need a diagnosis to ask for help.</p>
      <a class="btn btn-main" href="find-a-psychologist.html">Find a Clinical Psychologist</a>
    </div>
    <div>
      <h2>What Happens at a First Appointment</h2>
      <ol class="steps">
        <li><div>You talk about what brought you, at your own pace.</div></li>
        <li><div>The psychologist asks questions to understand the problem and its history.</div></li>
        <li><div>Together you agree on a plan, which may include a number of therapy sessions.</div></li>
      </ol>
      <p class="small">What you say stays confidential, except in the rare cases where someone's safety is at risk. Your psychologist will explain this at the start.</p>
    </div>
  </div>
</section>
'''
page("what-we-do", "what-we-do.html", "What We Do",
     "CPAU's work: CPD, clinical supervision, ethics, advocacy and public education, and how clinical psychologists differ from other mental health professionals.", wwd)

# ---------------------------------------------------------------- GET HELP
gh = hero("Get Help Now",
  "If you or someone near you is in danger right now, call 999 or 112, or go to the emergency department of the nearest hospital", "Get Help Now") + f'''
<section class="band tint" aria-labelledby="lines">
  <div class="wrap cols">
    <div>
      <h2 id="lines">Free Helplines</h2>
      {CRISIS_LINES}
      <h2 style="margin-top:36px">Need Someone to Talk to Right Now?</h2>
      <ul class="ticks">
        <li><b>Mental Health Uganda Helpline:</b> <a href="tel:0800212121">0800 21 21 21</a> (toll-free, Monday to Friday, 8:30 AM to 5:00 PM). Confidential talking support and referrals from trained counsellors. This is not a clinical psychology service.</li>
        <li><b>24/7 Emergency and Crisis Support:</b> call <a href="tel:999">999</a> or <a href="tel:112">112</a>, or call Butabika National Referral Mental Hospital on <a href="tel:0800211306">0800 211 306</a> (toll-free)</li>
      </ul>
    </div>
    <div>
      <h2>Not an Emergency, but Things Feel Hard?</h2>
      <p>Talking to a clinical psychologist can help with low mood, worry, trauma, grief, problems with alcohol or drugs, and much more. You don't need a diagnosis to ask for help.</p>
      <ol class="steps">
        <li><div>Talk to a health worker at your nearest health centre or hospital. They can refer you.</div></li>
        <li><div>Call one of the free helplines for support and advice on where to go.</div></li>
        <li><div><a href="find-a-psychologist.html">Find a CPAU member</a> near you, once our directory opens.</div></li>
      </ol>
      <p class="small">CPAU is a professional association. We do not run a crisis service, and nothing on this site replaces care from a qualified professional.</p>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="someone">
  <div class="wrap cols">
    <div>
      <h2 id="someone">Worried About Someone Else?</h2>
      <p>Ask them how they are, and listen without judging. It is all right to ask directly whether they are thinking about suicide. Asking does not put the idea in their head.</p>
      <p>If they are in danger, stay with them and call 999 or 112.</p>
    </div>
    <div>
      <h2>Common Questions</h2>
      <details><summary>Does Seeing a Psychologist Cost Money?</summary><p>Fees vary. Some public hospitals and NGOs offer free or low-cost care. Private psychologists set their own fees, so ask before your first session.</p></details>
      <details><summary>Will My Family or Employer Find Out?</summary><p>No. Psychologists keep what you tell them confidential, except where someone's safety is at serious risk.</p></details>
      <details><summary>Can I Get Help in My Own Language?</summary><p>Many psychologists work in Ugandan languages as well as English. Our directory will let you search by language.</p></details>
    </div>
  </div>
</section>
'''
page("get-help", "get-help.html", "Get Help Now",
     "Emergency numbers and free mental health helplines in Uganda, and how to find a clinical psychologist.", gh)

# ---------------------------------------------------------------- FIND A PSYCHOLOGIST
fp = hero("Find a Clinical Psychologist",
  "Our public directory launches in 2027, listing only CPAU members who opt in", "Find a Clinical Psychologist") + f'''
<section class="band" aria-labelledby="search">
  <div class="wrap">
    <h2 id="search">Search the Directory</h2>
    <form class="filters" aria-describedby="dir-note" onsubmit="return false">
      <div><label for="d-district">District</label><select id="d-district" disabled>{district_options("Any district")}</select></div>
      <div><label for="d-lang">Language</label><select id="d-lang" disabled><option>Any language</option><option>English</option><option>Luganda</option><option>Runyankore</option><option>Acholi</option><option>Lusoga</option></select></div>
      <div><label for="d-svc">Help with</label><select id="d-svc" disabled><option>Any concern</option><option>Trauma</option><option>Depression and anxiety</option><option>Children and young people</option><option>Alcohol and drugs</option></select></div>
      <div><label class="check" for="d-new"><input id="d-new" type="checkbox" disabled>Taking new clients</label></div>
    </form>
    <p id="dir-note" class="small" style="margin-top:10px">Search is switched off while we verify member listings. Our public directory launches in 2027, and only CPAU members who opt in will appear, each listing showing when it was last verified</p>
  </div>
</section>

<section class="band tint" aria-labelledby="rules">
  <div class="wrap cols">
    <div>
      <h2 id="rules">Who Is Listed</h2>
      <p>Qualified clinical psychologists verified by CPAU</p>
      <ul class="ticks">
        <li>Members of CPAU in good standing</li>
        <li>Qualified clinical psychologists holding current registration and a valid Annual Practising Licence</li>
        <li>Members who have agreed to be listed, and chosen what details to share</li>
        <li>CPAU does not recommend individual psychologists. Each member is responsible for the details they publish.</li>
      </ul>
    </div>
    <div>
      <h2>Confirm That a Psychologist Is a CPAU Member</h2>
      <p>If a psychologist says they belong to CPAU, you can ask us to confirm it.</p>
      <a class="btn btn-main" href="contact.html">Help Me Confirm</a>
    </div>
  </div>
</section>
'''
page("find-a-psychologist", "find-a-psychologist.html", "Find a Clinical Psychologist",
     "Search for a CPAU member by district, language and the help you need. The directory lists only members who have agreed to be listed.", fp)

# ---------------------------------------------------------------- MEMBERSHIP
mem = hero("Membership",
  "Join Uganda's professional body for clinical psychologists, whether you're qualified or still in training", "Membership") + f'''
<section class="band" aria-labelledby="benefits">
  <div class="wrap cols">
    <div>
      <h2 id="benefits">Member Value &amp; Support</h2>
      <ul class="ticks">
        <li><b>Continuing Professional Development:</b> advance your clinical skills through short courses, workshops and national conferences</li>
        <li><b>Peer Clinical Supervision:</b> structured supervision and case consultation with experienced colleagues across Uganda</li>
        <li><b>Ethical Standards &amp; Practice Guidance:</b> practise with clarity, guided by CPAU's professional code of conduct and ethical frameworks</li>
        <li><b>Shaping Clinical Psychology in Uganda:</b> a direct say in the growth, training standards and future direction of the profession</li>
        <li><b>National Policy Advocacy:</b> help shape mental health policy, standards and public awareness across the country</li>
        <li><b>Public Practitioner Directory:</b> connect with clients and referral partners through a verified profile in the official CPAU directory</li>
      </ul>
    </div>
    <div>
      <h2>Types of Membership</h2>
      <p class="small">2026 subscription rates, January to December</p>
      <div class="table-wrap">
        <table class="stack">
          <thead><tr><th scope="col">Type</th><th scope="col">Who It Is For</th><th scope="col">Yearly Fee</th></tr></thead>
          <tbody>
            <tr><th scope="row">Full Member</th><td data-label="Who It Is For">Qualified clinical psychologists holding a Master's degree in Clinical Psychology</td><td data-label="Yearly Fee">UGX&nbsp;150,000</td></tr>
            <tr id="students"><th scope="row">Student Member</th><td data-label="Who It Is For">Trainees enrolled on an accredited Master's programme in Clinical Psychology</td><td data-label="Yearly Fee">UGX&nbsp;100,000</td></tr>
            <tr><th scope="row">Affiliate Member</th><td data-label="Who It Is For">Qualified professionals in allied mental health and behavioural science fields, such as counselling psychology, psychiatry, psychiatric clinical officers or social work, who support CPAU's mission</td><td data-label="Yearly Fee">UGX&nbsp;100,000</td></tr>
            <tr><th scope="row">Life Member</th><td data-label="Who It Is For">Former members who have retired from full-time clinical psychology work and made notable contributions to the profession. Granted by the Board, with the rights of a Full Member</td><td data-label="Yearly Fee">Exempt</td></tr>
            <tr><th scope="row">Corporate Member</th><td data-label="Who It Is For">Hospitals, mental health clinics, universities, NGOs and other organisations that employ clinical psychologists or support mental health services in Uganda</td><td data-label="Yearly Fee">UGX&nbsp;500,000</td></tr>
          </tbody>
        </table>
      </div>
      <p class="small" style="margin-top:12px">Under the CPAU Constitution (Article 5), registration is mandatory for anyone practising clinical psychology in Uganda</p>
    </div>
  </div>
</section>

<section class="band tint" aria-labelledby="join">
  <div class="wrap cols">
    <div>
      <h2 id="join">How to Join</h2>
      <ol class="steps">
        <li><div><b>Check you're eligible</b> Full Membership is open to clinical psychologists with a Master's degree in Clinical Psychology. Student Membership is open to trainees enrolled on an accredited Master's programme in Clinical Psychology</div></li>
        <li><div><b>Prepare your documents</b> Your degree and transcript, your registration or annual practising certificate (or proof that you're enrolled as a student), and your National ID or passport</div></li>
        <li><div><b>Register</b> Choose Register Now, fill in the form and upload your documents; it takes about 15 minutes and creates your MyCPAU account</div></li>
        <li><div><b>Pay your fee</b> Once the Membership and Welfare Committee approves your application, we'll email you payment details for mobile money, bank, card or cash. Your receipt comes with your membership certificate</div></li>
      </ol>
    </div>
    <div class="panel-cta">
      <h2 id="apply">Ready to Join?</h2>
      <p>One form does it all: your application, your documents and your MyCPAU account. Have your ID, transcripts, CV, degree certificate (or school letter) and a passport photo ready as PDF or photo files</p>
      <div class="actions"><a class="btn btn-main" href="register.html">Register Now</a></div>
      <p class="small">Already a member? <a href="mycpau.html">Sign in to MyCPAU</a></p>
    </div>
  </div>
</section>
'''
page("membership", "membership.html", "Membership",
     "Join CPAU: benefits, membership types, eligibility and how to apply as a clinical psychologist or student in Uganda.", mem)

# ---------------------------------------------------------------- CPD
cpd = hero("CPD and Clinical Supervision",
  "Training and support that keep members' practice safe and up to date", "CPD and Supervision") + f'''
<section class="band" aria-labelledby="up">
  <div class="wrap cols">
    <div>
      <h2 id="up">Upcoming Sessions</h2>
      {events_html(4)}
    </div>
    <div>
      <h2>About CPD</h2>
      <p>Continuing Professional Development (CPD) means the learning a psychologist does after qualifying: workshops, seminars, reading and supervised practice. It keeps skills current as knowledge and methods change.</p>
      <p>CPAU runs CPD sessions for members across the country, in person and online. Each session shows its CPD points.</p>
      <h3>How CPD Points Work</h3>
      <ul class="ticks">
        <li>One CPD point stands for about one hour of learning</li>
        <li>Uganda's health professional councils set how many points a practitioner needs each year to renew their Annual Practising Licence</li>
        <li>Practitioners record their points when they renew on the Ministry of Health's eHealth licensing portal</li>
      </ul>
      <p class="small">{C("Confirm CPAU's status as an accredited CPD provider and the yearly points target for clinical psychologists")}</p>
      <a class="btn btn-main" href="contact.html">Suggest a CPD Topic</a>
    </div>
  </div>
</section>

<section class="band tint" id="supervision" aria-labelledby="sup">
  <div class="wrap cols">
    <div>
      <h2 id="sup">What Clinical Supervision Is</h2>
      <p>In supervision, a psychologist talks through their cases with an experienced colleague. It keeps care safe, helps practitioners reflect on their work, and supports them when the work is heavy.</p>
      <p>CPAU organises structured supervision groups for members. Early-career psychologists and those working alone outside Kampala often find them especially useful.</p>
    </div>
    <div>
      <h2>Join a Supervision Group</h2>
      <ol class="steps">
        <li><div>Tell us your district, your area of practice and when you're free.</div></li>
        <li><div>We match you with a peer supervision group and an experienced supervisor.</div></li>
        <li><div>Groups meet monthly or every two weeks, in person or online.</div></li>
      </ol>
      <a class="btn btn-main" href="contact.html">Ask to Join a Group</a>
    </div>
  </div>
</section>
'''
page("cpd-supervision", "cpd-supervision.html", "CPD and Supervision",
     "Upcoming CPD sessions for clinical psychologists in Uganda, and how CPAU's clinical supervision groups work.", cpd)

# ---------------------------------------------------------------- ADVOCACY
adv = hero("Advocacy and Policy",
  "We work with government and our sister associations so that more Ugandans can see a clinical psychologist", "Advocacy") + f'''
<section class="band dark" aria-labelledby="gap">
  <div class="wrap cols">
    <div>{stat_block()}</div>
    <div>
      <h2 id="gap">The Gap We Are Working On</h2>
      <p>Most people who need psychological care in Uganda can't get it through a public hospital. Most regional referral hospitals have no clinical psychologist on staff, and government recruitment has been slow to fill new posts because of budget limits. CPAU is pushing for clinical psychologists to be fully absorbed and deployed across Uganda's public health system.</p>
    </div>
  </div>
</section>

<section class="band" id="road" aria-labelledby="road-h">
  <div class="wrap cols">
    <div>
      <h2 id="road-h">We're Working on It</h2>
      <p class="lead">We've got to do something about the gap, so here's where things stand and what comes next. We'll keep you posted as each step moves</p>
      <div class="actions"><a class="btn btn-main" href="membership.html">Join Us</a><a class="btn btn-line" href="{X_URL}" rel="noopener">Follow Us on X</a></div>
    </div>
    <div>
      <h3 class="road-title">The Road to a Psychologist in Every Referral Hospital</h3>
      <ol class="road"><li class="road-done"><span class="road-when">2025</span><div><h3>CPAU Founded</h3><p>Uganda's clinical psychologists come together under one professional body</p></div></li><li class="road-done"><span class="road-when">May 2025</span><div><h3>The Gap Made Public</h3><p>The Ministry of Health reports that only 6 of 344 licensed clinical psychologists work in public health institutions</p></div></li><li class="road-now"><span class="road-when">Now</span><div><h3>At the Table</h3><p>CPAU sits on the Ministry of Health's National Mental Health Technical Working Group and presses for funded posts</p></div></li><li class="road-next"><span class="road-when">Next</span><div><h3>Posts Advertised and Filled</h3><p>Clinical psychologist posts at regional referral hospitals advertised and filled</p></div></li><li class="road-goal"><span class="road-when">Goal</span><div><h3>A Clinical Psychologist in Every Regional Referral Hospital</h3><p>And psychological care within reach of every Ugandan</p></div></li></ol>
      <p class="small">Dates for the next steps will be added as they're confirmed {C("Confirm milestone dates")}</p>
    </div>
  </div>
</section>

<section class="band tint" aria-labelledby="workforce">
  <div class="wrap">
    <h2 id="workforce">Uganda's Mental Health Workforce</h2>
    <ul class="facts">
      <li><b>344</b>licensed clinical psychologists, 6 of them in public health institutions</li>
      <li><b>100</b>psychiatrists in Uganda, up from 85 in May 2025</li>
      <li><b>7</b>regional referral hospitals with a psychiatrist, up from 4 in May 2025</li>
    </ul>
    <p class="small" style="margin-top:12px">Psychiatrists in public hospitals in October 2026: 14 at Butabika National Referral Mental Hospital, 2 at Mulago National Referral Hospital, and 7 in regional referral hospitals</p>
    <p class="small">Sources: clinical psychologist figures from the Ministry of Health, given by Dr. Hafsa Lukwata, Assistant Commissioner for Mental Health, and reported by The Independent in May 2025. Psychiatrist figures from the Uganda Association of Psychiatrists and the Ministry of Health, reported by The Independent and the Daily Monitor in October 2026</p>
  </div>
</section>

<section class="band" aria-labelledby="how">
  <div class="wrap cols">
    <div>
      <h2 id="how">How We Work</h2>
      <ul class="ticks">
        <li>We sit on the Ministry of Health's National Mental Health Technical Working Group, where national mental health plans are made.</li>
        <li>We work with the Uganda Association of Psychiatrists and the Uganda Counselling Association on shared goals: more mental health staff and better access to care.</li>
        <li>We take our case to the Uganda National Mental Health Conference.</li>
        <li>We push for clinical psychology to be recognised in the health workforce.</li>
      </ul>
    </div>
    <div>
      <h2>Position Statements</h2>
      <div class="grid" style="grid-template-columns:minmax(0,1fr)">
        <div class="card"><span class="meta">Statement</span><h3>Ethical Standards and Culturally Grounded Practice</h3><p>Promoting psychological assessments and therapies adapted to Uganda's languages, family systems and cultural contexts</p></div>
      </div>
      <div class="grid" style="grid-template-columns:minmax(0,1fr)">
        <div class="card"><span class="meta">Statement</span><h3>A Clinical Psychologist in Every Regional Referral Hospital</h3></div>
      </div>
      <div class="actions"><a class="btn btn-main" href="contact.html#media">Contact Us About Policy</a></div>
    </div>
  </div>
</section>
'''
page("advocacy", "advocacy.html", "Advocacy and Policy",
     "How CPAU works with the Ministry of Health and sister associations to bring clinical psychologists into public care in Uganda.", adv)

# ---------------------------------------------------------------- NEWS
news = hero("News and Events",
  "Statements, AGM notices, conference updates and events from CPAU", "News and Events") + f'''
<section class="band conf" id="acgmhc-2027" aria-labelledby="conf-h">
  <div class="wrap cols">
    <div>
      <span class="meta">Featured Conference</span>
      <h2 id="conf-h">Africa at the Centre of Global Mental Health Conference 2027 (ACGMHC 2027)</h2>
      <p>Hosted by Makerere University's College of Humanities and Social Sciences (CHUSS), this event unites experts to advance African-led mental health systems.</p>
      <div class="actions"><a class="btn btn-main" href="https://chuss.mak.ac.ug/acgmhconference2027/" rel="noopener">View Conference Details &amp; Register</a></div>
    </div>
    <div>
      <dl class="conf-facts">
        <dt>Dates</dt><dd>7–9 April 2027</dd>
        <dt>Pre-Conference Workshops</dt><dd>5–6 April 2027</dd>
        <dt>Venue</dt><dd>Makerere University, Kampala, Uganda</dd>
        <dt>Theme</dt><dd>African Solutions for Africa's Mental Health Problems</dd>
        <dt>Early Bird Registration</dt><dd>Closes 31 December 2026</dd>
      </dl>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="latest">
  <div class="wrap cols">
    <div>
      <h2 id="latest">Stay Connected</h2>
      <h3>CPAU News &amp; Notices</h3>
      <ul class="ticks">
        <li><a href="news-events.html#cat-official-statements">Official Statements</a></li>
        <li><a href="news-events.html#cat-agm-notices">AGM Notices</a></li>
        <li><a href="news-events.html#cat-cpd-workshops">CPD Workshops</a></li>
        <li><a href="news-events.html#cat-national-conference-updates">National Conference Updates</a></li>
      </ul>
      <p>Follow <a href="{X_URL}" rel="noopener">@Uganda_CPAU</a> on X for real-time announcements</p>
      <div class="actions"><a class="btn btn-main" href="#brief">Subscribe to The CPAU Brief</a></div>
    </div>
    <div>
      <h2>Gallery</h2>
      <p>Photos from CPAU trainings, supervision sessions, AGMs and community work</p>
      <a class="btn btn-main" href="gallery.html">See the Gallery</a>
    </div>
  </div>
</section>

<section class="band" id="brief" aria-labelledby="brief-h">
  <div class="wrap cols">
    <div>
      <h2 id="brief-h">The CPAU Brief</h2>
      <p class="lead">Bi-Weekly</p>
      <p>Updates on clinical psychology in Uganda, upcoming CPD workshops, association news and your views.</p>
      <div class="actions" style="margin:4px 0 18px"><a class="btn btn-main" href="#n-name">Subscribe to The CPAU Brief</a></div>
      <p>Hit reply on any issue to share feedback or suggest a topic</p>
    </div>
    <div>
      <form class="form" data-cpau-form data-preview data-success="Thank you. This draft site does not send forms yet. Once it is live, you'll be added to The CPAU Brief." novalidate aria-labelledby="brief-form-h">
        <h3 id="brief-form-h">Subscribe to The CPAU Brief</h3>
        <div><label for="n-name">Full Name</label><input id="n-name" name="name" autocomplete="name" required aria-describedby="n-name-e"><span id="n-name-e" class="field-error"></span></div>
        <div><label for="n-email">Email Address</label><input id="n-email" name="email" type="email" autocomplete="email" required aria-describedby="n-email-e"><span id="n-email-e" class="field-error"></span></div>
        <div><label for="n-who">I Am a <span class="hint">(optional)</span></label><select id="n-who" name="audience"><option value="">Choose one</option><option>Clinical Psychologist</option><option>Student or Trainee</option><option>Member of the Public</option><option>Partner or Government Official</option><option>Journalist</option></select></div>
        <div class="hp" aria-hidden="true"><label for="n-web">Leave this empty</label><input id="n-web" name="website" tabindex="-1" autocomplete="off"></div>
        <label class="check" for="n-ok"><input id="n-ok" name="consent" type="checkbox" required data-msg="Please tick this box so we can email you." aria-describedby="n-ok-e"><span>I agree that CPAU can email me The CPAU Brief and use my details as set out in CPAU's <a href="privacy.html">Privacy Policy</a>. I can unsubscribe at any time</span></label>
        <span id="n-ok-e" class="field-error"></span>
        <button class="btn btn-main" type="submit" style="justify-self:start">Subscribe</button>
        <p class="form-status" role="status"></p>
      </form>
    </div>
  </div>
</section>

<section class="band tint" aria-labelledby="events-h">
  <div class="wrap cols">
    <div>
      <h2 id="events-h">Events</h2>
      {events_html(4)}
    </div>
    <div>
      <h2>Media &amp; Press Inquiries</h2>
      <p>We can connect you with a clinical psychologist to comment on mental health in Uganda. When reporting on suicide, please follow the World Health Organization's guidance for media professionals, and include a helpline number.</p>
      <div class="actions"><a class="btn btn-main" href="contact.html#media">Contact Us</a></div>
    </div>
  </div>
</section>
'''
page("news-events", "news-events.html", "News and Events",
     "News, statements, AGM notices and events from the Clinical Psychologists Association Uganda.", news)

# ---------------------------------------------------------------- CONTACT
contact = hero("Contact Us",
  "Questions about membership, CPD, media requests or partnerships", "Contact") + f'''
<section class="band" aria-labelledby="details">
  <div class="wrap cols">
    <div>
      <h2 id="details">Our Details</h2>
      <p><b>Email</b><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p><b>Phone and WhatsApp</b><br>{" · ".join(f'<a href="tel:{t}">{d}</a>' for t, d in PHONES)}</p>
      <p><b>Post</b><br>{POSTAL}</p>
      <p><b>Registered Office</b><br>Plot 1515, Mbalwa–Namugongo Division, Kira Municipal Council, Wakiso District</p>
      <p id="media"><b>Media and Press</b><br>For interviews, expert comment or official statements, email <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p id="social"><b>Follow Us</b><br><a href="{X_URL}" rel="noopener">X: @Uganda_CPAU</a><br><a href="https://ug.linkedin.com/in/clinical-psychologists-association-uganda-05a7a33a9" rel="noopener">LinkedIn: Clinical Psychologists Association Uganda</a></p>
      <p class="small">Please don't share details about your health in this form. If you need support now, see <a href="get-help.html">Get Help Now</a></p>
    </div>
    <form class="form" data-cpau-form data-preview data-success="Thank you. This draft site does not send messages yet. Once it is live, we will reply by email." novalidate aria-labelledby="write">
      <h2 id="write">Send Us a Message</h2>
      <div><label for="c-name">Your Name</label><input id="c-name" name="name" autocomplete="name" required aria-describedby="c-name-e"><span id="c-name-e" class="field-error"></span></div>
      <div><label for="c-email">Email</label><input id="c-email" name="email" type="email" autocomplete="email" required aria-describedby="c-email-e"><span id="c-email-e" class="field-error"></span></div>
      <div><label for="c-topic">What Is It About?</label><select id="c-topic" name="topic"><option>Membership</option><option>CPD and supervision</option><option>Checking a member</option><option>Media request</option><option>Partnership</option><option>Something else</option></select></div>
      <div><label for="c-msg">Message</label><textarea id="c-msg" name="message" rows="5" required aria-describedby="c-msg-e"></textarea><span id="c-msg-e" class="field-error"></span></div>
      <div class="hp" aria-hidden="true"><label for="c-web">Leave this empty</label><input id="c-web" name="website" tabindex="-1" autocomplete="off"></div>
      <label class="check" for="c-ok"><input id="c-ok" name="consent" type="checkbox" required data-msg="Please tick this box so we can use your details to reply." aria-describedby="c-ok-e"><span>I agree that CPAU can use these details to reply to me, as set out in CPAU's <a href="privacy.html">Privacy Policy</a>.</span></label>
      <span id="c-ok-e" class="field-error"></span>
      <button class="btn btn-main" type="submit" style="justify-self:start">Send Message</button>
      <p class="form-status" role="status"></p>
    </form>
  </div>
</section>
'''
page("contact", "contact.html", "Contact Us",
     "Contact the Clinical Psychologists Association Uganda about membership, CPD, media requests or partnerships.", contact)

# ---------------------------------------------------------------- PRIVACY
privacy = hero("Privacy Policy",
  "How CPAU collects, uses and protects your personal information", "Privacy Policy") + f'''
<section class="band" aria-labelledby="draft">
  <div class="wrap">
    <p>This policy explains how the Clinical Psychologists Association Uganda (CPAU) collects, uses and protects your personal information, in line with Uganda's Data Protection and Privacy Act, 2019 and the Data Protection and Privacy Regulations, 2021.</p>
    <h2 id="draft">Who We Are</h2>
    <p>The Clinical Psychologists Association Uganda (CPAU) is the data controller for information collected on this website.</p>
    <h2>What We Collect, and Why</h2>
    <ul class="ticks">
      <li><b>Contact form:</b> your name, email address and message, so we can reply to your enquiry</li>
      <li><b>Membership applications:</b> your name, contact details, national ID or passport number, academic qualifications and work details, your signature and the documents you upload (such as transcripts, CV, passport photo and certificates), so we can assess and manage your membership</li>
      <li><b>The CPAU Brief:</b> your name and email address, and optionally who you are, so we can send you our newsletter. You can unsubscribe at any time</li>
      <li><b>Event registration and attendance:</b> your name, contact details and the sessions you attend, so we can organise sessions and record CPD</li>
      <li><b>Committee applications and merch orders:</b> the details you give us, so we can process them</li>
      <li><b>Directory listings:</b> only the practice details a member explicitly agrees to publish</li>
    </ul>
    <p>We don't collect clinical or personal health records through this website. Please don't send sensitive medical or therapy details through our forms.</p>
    <h2>How Long We Keep It</h2>
    <ul class="ticks">
      <li><b>General enquiries:</b> up to 12 months after your enquiry is resolved</li>
      <li><b>Membership records:</b> for as long as you're a member, and up to 5 years afterwards for governance and audit records</li>
    </ul>
    <h2>Who Sees It</h2>
    <p>Only authorised CPAU Executive Committee officers and administrative staff who need it to do their work. We never sell or rent your personal information. Trusted service providers, such as our web host and email provider, handle data for us under strict confidentiality and security obligations.</p>
    <h2>Cookies and Website Analytics</h2>
    <p>This website uses only the cookies it needs to work, and may use basic, privacy-friendly analytics to understand visitor numbers and improve the site. You can turn cookies off at any time in your browser settings.</p>
    <h2>Your Rights</h2>
    <p>Under Ugandan law, you can ask to see the personal data we hold about you, ask us to correct it, or ask us to delete it. To do any of these, email our Data Protection Officer at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  </div>
</section>
'''
page("privacy", "privacy.html", "Privacy Policy",
     "How the Clinical Psychologists Association Uganda collects, uses and protects personal information.", privacy)

# ---------------------------------------------------------------- 404
# ---------------------------------------------------------------- Committees

COMMITTEE_OPTIONS = "".join(f'<option>{n}</option>' for _, n, *_ in COMMITTEES[:-1])

comm = hero("Committees",
  "Nine committees of CPAU members carry much of the association's work, each one reporting to the Executive Committee", "Committees") + f'''
<section class="band tint" aria-labelledby="list">
  <div class="wrap">
    <h2 id="list">Our Nine Committees</h2>
    <div class="cols">
      <div>
        {"".join(committee_item(*c) for c in COMMITTEES[:5])}
      </div>
      <div>
        {"".join(committee_item(*c) for c in COMMITTEES[5:])}
      </div>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="who-can">
  <div class="wrap cols">
    <div>
      <h2 id="who-can">Who Can Apply</h2>
      <ul class="ticks">
        <li>You're a Full Member of CPAU, or you've applied to become one</li>
        <li>You're committed to CPAU's mission, vision and objectives</li>
        <li>You have skills or experience that fit the committee you choose</li>
        <li>You can attend monthly meetings and take on committee work</li>
        <li>You work with professionalism, integrity and good teamwork, and you're in good standing with CPAU</li>
      </ul>
    </div>
  </div>
</section>

<section class="band tint" aria-labelledby="eoi">
  <div class="wrap cols">
    <div>
      <h2 id="apply-steps">How to Join a Committee</h2>
      <ol class="steps">
        <li><div><b>Watch for the call</b> The Executive Committee opens applications for committee places {C("Confirm when")}</div></li>
        <li><div><b>Send an Expression of Interest</b> Use this form and choose one committee</div></li>
        <li><div><b>Review</b> The Executive Committee checks each application against the criteria and the skills each committee needs</div></li>
        <li><div><b>Appointment</b> If you're selected, you'll get an appointment letter with your committee, term and start date, then an induction from the Chairperson</div></li>
      </ol>
      <p class="small">The Disciplinary Arbitration, Reconciliation and Conflict Resolution Committee isn't on this form; its members and Chair are elected at the AGM</p>
    </div>
    <form class="form" data-cpau-form data-preview data-success="Thank you. This draft site does not send forms yet. Once it is live, the Executive Committee will reply by email." novalidate aria-labelledby="eoi">
      <h2 id="eoi">Expression of Interest</h2>
      <div><label for="e-name">Full Name</label><input id="e-name" name="name" autocomplete="name" required aria-describedby="e-name-e"><span id="e-name-e" class="field-error"></span></div>
      <div><label for="e-no">CPAU Membership Number <span class="hint">(if you have one)</span></label><input id="e-no" name="member_no"></div>
      <div><label for="e-phone">Phone</label><input id="e-phone" name="phone" type="tel" autocomplete="tel" required aria-describedby="e-phone-e"><span id="e-phone-e" class="field-error"></span></div>
      <div><label for="e-email">Email</label><input id="e-email" name="email" type="email" autocomplete="email" required aria-describedby="e-email-e"><span id="e-email-e" class="field-error"></span></div>
      <div><label for="e-org">Current Position and Organisation</label><input id="e-org" name="position" required aria-describedby="e-org-e"><span id="e-org-e" class="field-error"></span></div>
      <div><label for="e-region">Region</label><select id="e-region" name="region" required aria-describedby="e-region-e"><option value="">Choose a region</option><option>Central</option><option>Eastern</option><option>Northern</option><option>Western</option></select><span id="e-region-e" class="field-error"></span></div>
      <div><label for="e-status">Your CPAU Membership</label><select id="e-status" name="membership_status" required aria-describedby="e-status-e"><option value="">Choose one</option><option>Full Member</option><option>Applied for Full Membership</option></select><span class="hint">Have your membership certificate, or proof of your application, ready to send {C("Confirm how documents are sent")}</span><span id="e-status-e" class="field-error"></span></div>
      <div><label for="e-comm">Committee You're Interested In <span class="hint">(choose one)</span></label><select id="e-comm" name="committee" required aria-describedby="e-comm-e"><option value="">Choose a committee</option>{COMMITTEE_OPTIONS}</select><span id="e-comm-e" class="field-error"></span></div>
      <div><label for="e-skills">Relevant Skills and Experience <span class="hint">(up to 50 words)</span></label><textarea id="e-skills" name="skills" rows="4" maxlength="400" required aria-describedby="e-skills-e"></textarea><span id="e-skills-e" class="field-error"></span></div>
      <div><label for="e-why">Why Do You Want to Serve on This Committee? <span class="hint">(up to 3 reasons)</span></label><textarea id="e-why" name="motivation" rows="4" maxlength="600" required aria-describedby="e-why-e"></textarea><span id="e-why-e" class="field-error"></span></div>
      <div><label for="e-statement">Personal Statement <span class="hint">(about 150 to 300 words)</span></label><textarea id="e-statement" name="statement" rows="7" maxlength="2200" required aria-describedby="e-statement-h e-statement-e"></textarea><span id="e-statement-h" class="hint">Tell us about yourself, your experience, and what you would bring to the committee</span><span id="e-statement-e" class="field-error"></span></div>
      <div class="hp" aria-hidden="true"><label for="e-web">Leave this empty</label><input id="e-web" name="website" tabindex="-1" autocomplete="off"></div>
      <label class="check" for="e-avail"><input id="e-avail" name="available" type="checkbox" required data-msg="Please confirm you can attend monthly meetings." aria-describedby="e-avail-e"><span>I can attend monthly meetings and contribute to the committee's workplan and activities</span></label>
      <span id="e-avail-e" class="field-error"></span>
      <label class="check" for="e-ok"><input id="e-ok" name="consent" type="checkbox" required data-msg="Please tick this box to confirm the declaration." aria-describedby="e-ok-e"><span>The information I've given is true and accurate, I'm willing to serve in line with CPAU's guidelines, policies and ethical standards, and I agree that CPAU can use these details as set out in CPAU's <a href="privacy.html">Privacy Policy</a></span></label>
      <span id="e-ok-e" class="field-error"></span>
      <button class="btn btn-main" type="submit" style="justify-self:start">Send Expression of Interest</button>
      <p class="form-status" role="status"></p>
    </form>
  </div>
</section>
'''
page("committees", "committees.html", "Committees",
     "CPAU's nine member committees: what each one does, how they work, who can apply and how to send an expression of interest.", comm)

# ---------------------------------------------------------------- Merch
merch = hero("Merch",
  "Wear CPAU's colours at events, trainings and in the community", "Merch") + f'''
<section class="band" aria-labelledby="items">
  <div class="wrap cols">
    <div>
      <h2 id="items">What's Available</h2>
      <div class="card"><h3>CPAU T-Shirt</h3><span>Photo and description to come {SAMPLE}</span><span>Price {C("Confirm price")} · Sizes {C("Confirm sizes")}</span></div>
      <p class="small" style="margin-top:12px">More items will be listed here as CPAU adds them {C("Confirm range")}</p>
      <h2 style="margin-top:40px">How Ordering Works</h2>
      <ol class="steps">
        <li><div><b>Order</b> Send the form with the item, size and quantity you'd like</div></li>
        <li><div><b>Pay</b> By mobile money, bank, card or cash {C("Confirm how merch is paid for")}</div></li>
        <li><div><b>Collect</b> {C("Confirm collection or delivery")}</div></li>
      </ol>
    </div>
    <form class="form" data-cpau-form data-preview data-success="Thank you. This draft site does not send orders yet. Once it is live, CPAU will reply to confirm your order." novalidate aria-labelledby="order">
      <h2 id="order">Order Merch</h2>
      <div><label for="o-name">Full Name</label><input id="o-name" name="name" autocomplete="name" required aria-describedby="o-name-e"><span id="o-name-e" class="field-error"></span></div>
      <div><label for="o-phone">Phone</label><input id="o-phone" name="phone" type="tel" autocomplete="tel" required aria-describedby="o-phone-e"><span id="o-phone-e" class="field-error"></span></div>
      <div><label for="o-email">Email</label><input id="o-email" name="email" type="email" autocomplete="email" required aria-describedby="o-email-e"><span id="o-email-e" class="field-error"></span></div>
      <div><label for="o-item">Item</label><select id="o-item" name="item" required aria-describedby="o-item-e"><option>CPAU T-Shirt</option></select><span id="o-item-e" class="field-error"></span></div>
      <div><label for="o-size">Size</label><select id="o-size" name="size" required aria-describedby="o-size-e"><option value="">Choose a size</option><option>S</option><option>M</option><option>L</option><option>XL</option><option>XXL</option></select><span class="hint">{C("Confirm sizes")}</span><span id="o-size-e" class="field-error"></span></div>
      <div><label for="o-qty">Quantity</label><input id="o-qty" name="quantity" type="number" inputmode="numeric" min="1" max="50" value="1" required aria-describedby="o-qty-e"><span id="o-qty-e" class="field-error"></span></div>
      <div class="hp" aria-hidden="true"><label for="o-web">Leave this empty</label><input id="o-web" name="website" tabindex="-1" autocomplete="off"></div>
      <label class="check" for="o-ok"><input id="o-ok" name="consent" type="checkbox" required data-msg="Please tick this box so we can process your order." aria-describedby="o-ok-e"><span>I agree that CPAU can use these details to process my order, as set out in CPAU's <a href="privacy.html">Privacy Policy</a></span></label>
      <span id="o-ok-e" class="field-error"></span>
      <button class="btn btn-main" type="submit" style="justify-self:start">Send Order</button>
      <p class="form-status" role="status"></p>
    </form>
  </div>
</section>
'''
page("merch", "merch.html", "Merch",
     "Order CPAU T-shirts and other merchandise from the Clinical Psychologists Association Uganda.", merch)

# ---------------------------------------------------------------- SESSIONS: register
SESSION_OPTIONS = '<option value="">Choose a session</option>' + "".join(f'<option>{t} ({d} {m} 2027)</option>' for d, m, t, _ in EVENTS) + '<option>Another session</option>'
MEMBER_STATUS = "".join(f"<option>{t}</option>" for t in ["Full Member", "Student Member", "Affiliate Member", "Corporate Member", "Not a member"])

# ---------------------------------------------------------------- GALLERY
tiles = "".join(f'<figure class="tile"><div class="tile-ph" role="img" aria-label="Photo to come"><span>Photo to come</span></div><figcaption>{SAMPLE}</figcaption></figure>' for _ in range(6))
gallery = hero("Gallery",
  "Photos from CPAU trainings, supervision sessions, AGMs and community work", "Gallery") + f'''
<section class="band" aria-labelledby="photos">
  <div class="wrap">
    <h2 id="photos">Photos</h2>
    <div class="gallery">{tiles}</div>
    <p class="small" style="margin-top:16px">We only publish photos of people who've agreed to appear, and never of anyone receiving care. If you'd like a photo of you taken down, <a href="contact.html">contact us</a></p>
  </div>
</section>
'''
page("gallery", "gallery.html", "Gallery",
     "Photos from CPAU trainings, clinical supervision sessions, AGMs and community mental health work in Uganda.", gallery)

# ---------------------------------------------------------------- REGISTER NOW (application + MyCPAU account)
import pycountry as _pc
def _country(c):
    n = getattr(c, "common_name", None) or c.name
    return {"Congo, The Democratic Republic of the": "Democratic Republic of the Congo", "Congo": "Republic of the Congo"}.get(n, n)
COUNTRIES = sorted(_country(c) for c in _pc.countries)
COUNTRY_OPTIONS = '<option selected>Uganda</option>' + "".join(f"<option>{c}</option>" for c in COUNTRIES if c != "Uganda")
GRAD_YEARS = "".join(f"<option>{y}</option>" for y in range(2026, 1959, -1))
EXPECTED_YEARS = "".join(f"<option>{y}</option>" for y in range(2026, 2033))
STUDENT_LEVELS = "Undergraduate Student,Masters Student,PhD Student"
DEGREES = [("Undergraduate Student", "Undergraduate student"), ("Masters Student", "Master's student"), ("PhD Student", "PhD student"),
           ("Undergraduate Degree", "Undergraduate degree"), ("Masters Degree", "Master's degree"), ("PhD", "PhD")]
DEGREE_OPTIONS = '<option value="">Choose one</option>' + "".join(f'<option value="{v}">{t}</option>' for v, t in DEGREES)
TYPES = [("Full Member", "UGX 150,000", "Clinical psychologists with a Master's in Clinical Psychology"),
         ("Student Member", "UGX 100,000", "Trainees on an accredited Master's in Clinical Psychology"),
         ("Affiliate Member", "UGX 100,000", "Allied mental health and behavioural science professionals"),
         ("Corporate Member", "UGX 500,000", "Organisations that employ psychologists or support mental health services")]
type_cards = "".join(
    f'<label class="type-card" for="t-{i}"><input type="radio" id="t-{i}" name="membership_type" value="{t}" required data-msg="Please choose a membership type." aria-describedby="t-e"{" checked" if i == 0 else ""}><span><b>{t}</b><span class="fee">{fee} a year</span><span class="hint">{who}</span></span></label>'
    for i, (t, fee, who) in enumerate(TYPES))
COMMITTEE_BOXES = "".join(f'<label class="check" for="rc-{k}"><input id="rc-{k}" type="checkbox" name="committees[]" value="{n}"><span>{n}</span></label>' for k, n, *_ in COMMITTEES[:-1])


def field(fid, label, name, required=True, kind="input", extra="", hint="", options=""):
    req = " required" if required else ""
    err = f'<span id="{fid}-e" class="field-error"></span>' if required or "data-match" in extra or "minlength" in extra else ""
    desc = f' aria-describedby="{fid}-e"' if err else ""
    opt = "" if required else ' <span class="hint">(optional)</span>'
    lab = f'<label for="{fid}">{label}{opt}</label>'
    h = f'<span class="hint">{hint}</span>' if hint else ""
    if kind == "select":
        ctl = f'<select id="{fid}" name="{name}"{req}{desc}{extra}>{options}</select>'
    elif kind == "textarea":
        ctl = f'<textarea id="{fid}" name="{name}" rows="3"{req}{desc}{extra}></textarea>'
    else:
        ctl = f'<input id="{fid}" name="{name}"{req}{desc}{extra}>'
    return f'<div>{lab}{ctl}{h}{err}</div>'

def upload(fid, label, name, required=True, hint="PDF, JPG or PNG, up to 3 MB"):
    return field(fid, label, name, required, extra=' type="file" accept=".pdf,.jpg,.jpeg,.png" data-max-mb="3"', hint=hint)

regform = f'''
<form class="form reg" data-cpau-form data-preview enctype="multipart/form-data" data-success="Thank you. This draft site does not send registrations yet. Once it is live, your MyCPAU account is created straight away and the Membership and Welfare Committee reviews your application." novalidate aria-labelledby="reg-h">
  <h2 id="reg-h" class="sr-only">Registration Form</h2>
  <ol class="reg-steps" aria-label="Form sections"><li><a href="#sec-type">Membership</a></li><li><a href="#sec-you">Your Details</a></li><li><a href="#sec-edu">Education and Work</a></li><li><a href="#sec-docs">Documents</a></li><li><a href="#sec-acc">MyCPAU Account</a></li></ol>

  <fieldset id="sec-type"><legend>1. Membership Type</legend>
    <div class="type-cards">{type_cards}</div><span id="t-e" class="field-error"></span>
  </fieldset>

  <fieldset id="sec-you"><legend>2. Your Details</legend>
    <div class="two" data-when-not="membership_type=Corporate Member">
      {field("r-name", "Full Names", "name", extra=' autocomplete="name"')}
      {field("r-country", "Country of Origin", "country", kind="select", options=COUNTRY_OPTIONS)}
      {field("r-id", "National ID or Passport Number", "id_number")}
      {field("r-phone", "Phone Number", "phone", extra=' type="tel" autocomplete="tel" placeholder="2567…"', hint="With the country code, e.g. 256712345678")}
      {field("r-office", "Office Telephone", "phone_office", required=False, extra=' type="tel"')}
      {field("r-address", "Physical Address", "address", extra=' autocomplete="street-address"')}
    </div>
    <div class="two" data-when="membership_type=Corporate Member">
      {field("r-org", "Organisation Name", "org_name", extra=' autocomplete="organization"')}
      {field("r-orgtype", "Type of Organisation", "org_type", kind="select", options='<option value="">Choose one</option><option>Hospital</option><option>Mental health clinic</option><option>University or training institution</option><option>NGO</option><option>Other</option>')}
      {field("r-orgreg", "Registration Number", "org_reg_no", required=False)}
      {field("r-cname", "Contact Person's Full Name", "name", extra=' autocomplete="name"')}
      {field("r-crole", "Contact Person's Role", "contact_role")}
      {field("r-cphone", "Phone Number", "phone", extra=' type="tel" autocomplete="tel" placeholder="2567…"', hint="With the country code, e.g. 256712345678")}
      {field("r-caddress", "Physical Address", "address", extra=' autocomplete="street-address"')}
    </div>
    <div class="two">
      {field("r-region", "Where Are You Based?", "region", kind="select", options='<option value="">Choose a region</option><option>Central</option><option>Eastern</option><option>Northern</option><option>Western</option><option>Outside Uganda</option>')}
      <div data-when-not="region=Outside Uganda">{field("r-district", "District or City", "district", kind="select", extra=' data-filter-by="region"', options=district_options())[5:-6]}</div>
      <div data-when="region=Outside Uganda">{field("r-abroad", "City and Country", "city_country")[5:-6]}</div>
    </div>
  </fieldset>

  <fieldset id="sec-edu" data-when-not="membership_type=Corporate Member"><legend>3. Education and Work</legend>
    <div class="two">
      {field("r-degree", "Highest Degree Attained", "degree_level", kind="select", options=DEGREE_OPTIONS)}
      {field("r-degname", "Name of Degree", "degree_name", hint="e.g. Master of Science in Clinical Psychology")}
      {field("r-qual", "Highest Qualification", "qualification", hint="e.g. MSc Clinical Psychology")}
      <div data-when-not="degree_level={STUDENT_LEVELS}">{field("r-year", "Year of Graduation", "graduation_year", kind="select", options='<option value="">Choose a year</option>' + GRAD_YEARS)[5:-6]}</div>
      <div data-when="degree_level={STUDENT_LEVELS}">{field("r-expected", "Expected Year of Completion", "expected_year", kind="select", options='<option value="">Choose a year</option>' + EXPECTED_YEARS)[5:-6]}</div>
      {field("r-uni", "University", "university")}
      {field("r-occ", "Current Occupation", "occupation")}
      {field("r-employer", "Employer or Place of Work", "employer", required=False)}
      {field("r-regno", "Professional Registration or Practising Certificate Number", "registration_no", required=False)}
    </div>
    <div data-when="membership_type=Full Member" class="committee-pick">
      <p><b>Committees You'd Like to Serve On</b> <span class="hint">(optional, choose any)</span></p>
      <div class="two">{COMMITTEE_BOXES}</div>
      <p class="small">Ticking a committee sends an expression of interest to the Executive Committee. <a href="committees.html">What each committee does</a></p>
    </div>
  </fieldset>

  <fieldset id="sec-docs"><legend>4. Documents</legend>
    <div class="two" data-when-not="membership_type=Corporate Member">
      {upload("r-d-id", "National ID or Passport", "doc_id")}
      {upload("r-d-tr", "Transcripts", "doc_transcripts")}
      {upload("r-d-photo", "Passport Photo", "doc_photo", hint="JPG or PNG, up to 3 MB")}
      {upload("r-d-sig", "Signature", "doc_signature", hint="JPG or PNG, up to 3 MB")}
      {upload("r-d-cv", "CV", "doc_cv")}
      <div data-when-not="degree_level={STUDENT_LEVELS}">{upload("r-d-deg", "Degree Certificate", "doc_degree")[5:-6]}</div>
      <div data-when="degree_level={STUDENT_LEVELS}">{upload("r-d-letter", "School Letter Confirming You're Enrolled", "doc_degree")[5:-6]}</div>
    </div>
    <div class="two" data-when="membership_type=Corporate Member">
      {upload("r-d-orgreg", "Certificate of Registration or Incorporation", "doc_org_registration")}
      {upload("r-d-auth", "Letter Authorising the Contact Person", "doc_authorisation")}
    </div>
    <div class="two">{upload("r-d-other", "Any Other Relevant Document", "doc_other", required=False)}</div>
  </fieldset>

  <fieldset id="sec-acc"><legend>5. Create Your MyCPAU Account</legend>
    <div class="two">
      {field("r-email", "Email Address", "email", extra=' type="email" autocomplete="email"', hint="You'll sign in to MyCPAU with this")}
      <div></div>
      {field("r-pass", "Set Password", "password", extra=' type="password" autocomplete="new-password" minlength="8"', hint="At least 8 characters")}
      {field("r-pass2", "Confirm Password", "password_confirm", extra=' type="password" autocomplete="new-password" data-match="password"')}
    </div>
  </fieldset>

  <div class="hp" aria-hidden="true"><label for="r-web">Leave this empty</label><input id="r-web" name="website" tabindex="-1" autocomplete="off"></div>
  <label class="check" for="r-true"><input id="r-true" name="declaration" type="checkbox" required data-msg="Please confirm the declaration." aria-describedby="r-true-e"><span>The information I've given is true and accurate, and I'll keep to CPAU's Code of Ethics and professional standards</span></label>
  <span id="r-true-e" class="field-error"></span>
  <label class="check" for="r-ok"><input id="r-ok" name="consent" type="checkbox" required data-msg="Please tick this box so we can process your registration." aria-describedby="r-ok-e"><span>I agree that CPAU can use these details and documents to process my application and run my account, as set out in CPAU's <a href="privacy.html">Privacy Policy</a></span></label>
  <span id="r-ok-e" class="field-error"></span>
  <button class="btn btn-main" type="submit" style="justify-self:start">Create Account and Apply</button>
  <p class="form-status" role="status"></p>
</form>'''

register = hero("Register Now",
  "Apply for membership and create your MyCPAU account in one go", "Register Now") + f'''
<section class="band" aria-labelledby="reg-h">
  <div class="wrap reg-wrap">
    <p>It takes about 15 minutes. Have your documents ready as PDF or photo files, each under 3 MB. After you send it, the Membership and Welfare Committee reviews your application, and once you're approved we'll email you payment details. Your receipt comes with your membership certificate</p>
    <p class="small">Already have an account? <a href="mycpau.html">Sign in to MyCPAU</a></p>
    {regform}
  </div>
</section>
'''
page("register", "register.html", "Register Now",
     "Apply for CPAU membership and create your MyCPAU account: Full, Student, Affiliate or Corporate Member.", register)

# ---------------------------------------------------------------- MyCPAU
mycpau = hero("MyCPAU",
  "Your CPAU account, for your membership, payments, receipts and CPD record", "MyCPAU") + f'''
<section class="band" aria-labelledby="signin">
  <div class="wrap cols">
    <div>
      <h2>What You Can Do in MyCPAU</h2>
      <ul class="ticks">
        <li>See your membership status and anything you owe</li>
        <li>Pay your subscription, and download receipts and your membership certificate</li>
        <li>Keep your CPD record and supervision hours in one place</li>
        <li>Find member-only resources, from CPD materials to the Code of Ethics</li>
        <li>Keep your contact details up to date</li>
      </ul>
      <p class="small">Some of these arrive with the full member portal {C("Confirm launch")}</p>
    </div>
    <form class="form signin" data-cpau-form data-preview data-success="This draft site doesn't have accounts yet. Once it is live, you'll go straight to your MyCPAU dashboard." novalidate aria-labelledby="signin">
      <h2 id="signin">Sign in to MyCPAU</h2>
      {field("s-email", "Email Address", "log", extra=' type="email" autocomplete="email"')}
      {field("s-pass", "Password", "pwd", extra=' type="password" autocomplete="current-password"')}
      <label class="check" for="s-keep"><input id="s-keep" name="rememberme" type="checkbox" value="forever"><span>Keep me signed in on this device</span></label>
      <button class="btn btn-main" type="submit" style="justify-self:start">Sign In</button>
      <p class="small"><a href="contact.html">Forgotten your password?</a> · New to CPAU? <a href="register.html">Register Now</a></p>
      <p class="form-status" role="status"></p>
    </form>
  </div>
</section>

<section class="band tint" id="renew" aria-labelledby="renew-h">
  <div class="wrap">
    <span class="meta">MyCPAU Portal</span>
    <h2 id="renew-h">Membership Renewal and Payment Options</h2>
    <p>Membership runs from January to December. Sign in to MyCPAU to renew, pay and download your documents. {C("Confirm the renewal deadline for 2027")}</p>
    <div class="portal-actions">
      <div class="pa"><span class="obj-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 4v7h-7"/></svg></span><h3>Renew My Membership</h3><p>Check your membership type and start your renewal for the new year</p><a class="arrow-link" href="#signin">Renew Now →</a></div>
      <div class="pa"><span class="obj-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/></svg></span><h3>Pay My Subscription</h3><p>See what you owe, choose how to pay, and quote your reference number</p><a class="arrow-link" href="#signin">Pay Now →</a></div>
      <div class="pa"><span class="obj-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg></span><h3>Receipts and Certificate</h3><p>Download your official receipts and your membership certificate</p><a class="arrow-link" href="#signin">Get My Documents →</a></div>
      <div class="pa"><span class="obj-ic"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/></svg></span><h3>Update My Details</h3><p>Keep your contact details, workplace and CPD record up to date</p><a class="arrow-link" href="#signin">Update Details →</a></div>
    </div>
    <h3 style="margin-top:40px">Ways to Pay</h3>
    <div class="pay-options">
      <div class="po"><b>Mobile Money</b><span>MTN Mobile Money or Airtel Money</span><span class="small">{C("Add the CPAU merchant code or number")}</span></div>
      <div class="po"><b>Bank Transfer</b><span>EFT, RTGS or cheque to CPAU's account</span><span class="small">{C("Add bank and account details")}</span></div>
      <div class="po"><b>Card</b><span>Visa or Mastercard</span><span class="small">{C("Confirm card payments are available")}</span></div>
      <div class="po"><b>Cash</b><span>At CPAU events or the office, always against an official receipt</span><span class="small">{C("Confirm cash is accepted")}</span></div>
    </div>
    <p class="help-callout">Always quote your Ref/ID number when you pay, so we can match your payment to your membership quickly</p>
    <p class="small" style="margin-top:12px">Yearly fees: Full Member UGX 150,000 · Student Member UGX 100,000 · Affiliate Member UGX 100,000 · Corporate Member UGX 500,000 · Life Member exempt</p>
  </div>
</section>
'''
page("mycpau", "mycpau.html", "MyCPAU",
     "Sign in to MyCPAU, the CPAU member account: membership status, payments, receipts, certificates and CPD.", mycpau)

# ---------------------------------------------------------------- RESOURCES
resources = hero("Resources",
  "Fact sheets, guides and policy documents on mental health and clinical psychology in Uganda", "Resources") + f'''
<section class="band" aria-labelledby="pub-res">
  <div class="wrap">
    <h2 id="pub-res">Understanding Mental Health</h2>
    <h3 style="margin-top:8px">Free Mental Health Guides</h3>
    <div class="flips">
      <div class="flip" id="guide-1">
        <div class="flip-in">
          <div class="face front"><span class="meta">Free Guide</span><h3>Understanding Clinical Psychology</h3><p>A plain-language guide on what a clinical psychologist does, and when to reach out</p><button type="button" class="flip-btn" aria-controls="guide-1-back" aria-expanded="false">Flip to Read the Guide →</button></div>
          <div class="face back" id="guide-1-back"><h3>Understanding Clinical Psychology</h3><h4>What Is a Clinical Psychologist?</h4><p>A clinical psychologist is a trained mental health specialist who helps people understand and manage emotional, behavioural and psychological challenges, from anxiety, depression and grief to trauma and relationship stress. Unlike psychiatrists, clinical psychologists do not prescribe medication. Instead, they use evidence-based talking therapies and psychological assessments to help you build lasting coping skills.</p><h4>When Should You Reach Out?</h4><p>You do not need to be in a crisis to talk to a psychologist. Consider reaching out if persistent worry, low mood, sleep problems or overwhelming stress are affecting your work, studies or family life.</p><button type="button" class="flip-btn flip-back">← Back to Summary</button></div>
        </div>
      </div>
      <div class="flip" id="guide-2">
        <div class="flip-in">
          <div class="face front"><span class="meta">Free Guide</span><h3>Caring for Your Mental Health</h3><p>Everyday habits that support well-being, plus signs it may be time to talk to someone</p><button type="button" class="flip-btn" aria-controls="guide-2-back" aria-expanded="false">Flip to Read the Guide →</button></div>
          <div class="face back" id="guide-2-back"><h3>Caring for Your Mental Health</h3><h4>Everyday Habits That Help</h4><ul class="ticks"><li><b>Stay connected:</b> talk regularly with trusted friends, family or community members</li><li><b>Protect your rest:</b> keep a steady sleep routine and take short breaks during stressful days</li><li><b>Move your body:</b> regular walking, stretching or physical activity helps release built-up tension</li><li><b>Limit alcohol and substances:</b> relying on substances to cope often deepens stress over time</li></ul><h4>Signs It May Be Time to Talk to Someone</h4><p>Feeling hopeless for a long time, withdrawing from people you care about, sudden changes in appetite or sleep, or feeling unable to handle daily responsibilities are gentle signals to seek professional support.</p><button type="button" class="flip-btn flip-back">← Back to Summary</button></div>
        </div>
      </div>
      <div class="flip" id="guide-3">
        <div class="flip-in">
          <div class="face front"><span class="meta">Free Guide</span><h3>Supporting Someone Who's Struggling</h3><p>Practical ways families, friends and colleagues can show up and help</p><button type="button" class="flip-btn" aria-controls="guide-3-back" aria-expanded="false">Flip to Read the Guide →</button></div>
          <div class="face back" id="guide-3-back"><h3>Supporting Someone Who's Struggling</h3><h4>How to Show Up for Someone You Care About</h4><ul class="ticks"><li><b>Listen without judging:</b> you don't need to fix their problem. Simply sitting with them and saying "I'm here for you" makes a huge difference</li><li><b>Don't minimise their feelings:</b> phrases like "just cheer up" or "others have it worse" can make people shut down</li><li><b>Offer practical help:</b> help with small daily tasks, go with them to an appointment, or check in with a simple message</li><li><b>Encourage professional care:</b> gently remind them that talking to a qualified clinical psychologist, or calling a free helpline, is a sign of strength</li></ul><p class="small">If someone is in danger right now, call 999 or 112. <a href="get-help.html">See free Uganda helplines →</a></p><button type="button" class="flip-btn flip-back">← Back to Summary</button></div>
        </div>
      </div>
    </div>
    <p class="help-callout"><b>Need immediate support?</b> <a href="get-help.html">Check Out Free Uganda Helplines →</a></p>
  </div>
</section>

<section class="band tint" aria-labelledby="law">
  <div class="wrap cols">
    <div>
      <h2 id="law">Laws and Policy</h2>
      <ul class="ticks">
        <li><a href="https://ulii.org/en/akn/ug/act/2018/15/eng@2023-12-31" rel="noopener">The Mental Health Act, 2018</a>: Uganda's main law on mental health care, patient rights, treatment standards and the protection of people with mental illness</li>
        <li><a href="https://ulii.org/en/akn/ug/act/2019/9/eng@2019-05-03" rel="noopener">The Data Protection and Privacy Act, 2019</a>: how personal and sensitive health data in Uganda must be collected, kept confidential and handled securely</li>
        <li>CPAU position statements, on our <a href="advocacy.html">Advocacy</a> page</li>
      </ul>
    </div>
    <div>
      <h2>For Members</h2>
      <p>CPD materials, supervision templates and the Code of Ethics are in MyCPAU</p>
      <div class="actions"><a class="btn btn-main" href="mycpau.html">Sign in to MyCPAU</a></div>
    </div>
  </div>
</section>
'''
page("resources", "resources.html", "Resources",
     "Mental health fact sheets, guides, laws and policy documents from the Clinical Psychologists Association Uganda.", resources)

nf = hero("Page Not Found",
  "Sorry, we can't find that page; it may have moved", "Page Not Found") + '''
<section class="band" aria-label="Where to go next">
  <div class="wrap">
    <div class="actions"><a class="btn btn-help" href="get-help.html">Get Help Now</a><a class="btn btn-main" href="index.html">Go to the Home Page</a></div>
  </div>
</section>
'''
page("404", "404.html", "Page Not Found", "This page could not be found.", nf)

# ---------------------------------------------------------------- SEO files
files = ["", "about.html", "what-we-do.html", "get-help.html", "find-a-psychologist.html", "membership.html",
         "cpd-supervision.html", "advocacy.html", "news-events.html", "resources.html", "committees.html",
         "merch.html", "gallery.html", "register.html", "mycpau.html", "contact.html", "privacy.html"]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in files:
        f.write(f"  <url><loc>{DOMAIN}/{p}</loc></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
print("built")
