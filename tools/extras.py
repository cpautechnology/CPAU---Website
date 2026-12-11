#!/usr/bin/env python3
"""After build.py: makes standalone HTML pages and the WordPress theme content."""
import base64, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build  # noqa: E402  (runs the static build and fills build.PAGES)

SITE = os.path.join(ROOT, "site")
STAND = os.path.join(ROOT, "dist", "html-standalone")
THEME = os.path.join(ROOT, "wordpress", "theme", "cpau")

# ---------------------------------------------------------------- standalone pages
shutil.rmtree(STAND, ignore_errors=True)
os.makedirs(STAND)
css = open(f"{SITE}/assets/css/styles.css").read()
# Standalone pages carry Inter inside them, so they show the right font even offline.
# Only the main Latin file is embedded; it covers English and Ugandan names.
_font = "data:font/woff2;base64," + base64.b64encode(open(f"{SITE}/assets/fonts/inter-latin-wght-normal.woff2", "rb").read()).decode()
css = css.replace('url("../fonts/inter-latin-wght-normal.woff2")', f'url("{_font}")')
css = re.sub(r'@font-face \{[^}]*inter-latin-ext[^}]*\}\n', '', css)
js = open(f"{SITE}/assets/js/main.js").read()

def data_uri(path):
    ext = path.rsplit(".", 1)[1]
    mime = {"jpg": "image/jpeg", "png": "image/png", "svg": "image/svg+xml"}[ext]
    return f"data:{mime};base64," + base64.b64encode(open(f"{SITE}/{path}", "rb").read()).decode()

for _, filename, *_ in build.PAGES:
    html = open(f"{SITE}/{filename}").read()
    html = html.replace('<link rel="stylesheet" href="assets/css/styles.css">', f"<style>\n{css}</style>")
    html = html.replace('<script src="assets/js/main.js" defer></script>', f"<script>\n{js}</script>")
    html = re.sub(r'<link rel="preload" href="assets/fonts/[^"]+"[^>]*>\n?', '', html)
    html = re.sub(r'(src|href)="(assets/img/[^"]+)"', lambda m: f'{m.group(1)}="{data_uri(m.group(2))}"', html)
    # The maker's mark is its own small page; a standalone file carries it inside the iframe
    maker = open(f"{SITE}/assets/midasrdt/MidasRDT-interactive.html", encoding="utf-8").read()
    html = html.replace('src="assets/midasrdt/MidasRDT-interactive.html"', 'srcdoc="' + maker.replace("&", "&amp;").replace('"', "&quot;") + '"')
    open(f"{STAND}/{filename}", "w").write(html)

# ---------------------------------------------------------------- WordPress content
SLUGS = {"index.html": "home", "about.html": "about", "what-we-do.html": "what-we-do", "get-help.html": "get-help",
         "find-a-psychologist.html": "find-a-psychologist", "membership.html": "membership",
         "cpd-supervision.html": "cpd-supervision", "advocacy.html": "advocacy", "news-events.html": "news-events",
         "contact.html": "contact", "privacy.html": "privacy",
         "committees.html": "committees", "merch.html": "merch",
         "gallery.html": "gallery",
         "register.html": "register", "mycpau.html": "mycpau", "resources.html": "resources"}
TITLES = {"home": "Home", "about": "About Us", "what-we-do": "What We Do", "get-help": "Get Help Now",
          "find-a-psychologist": "Find a Clinical Psychologist", "membership": "Membership",
          "cpd-supervision": "CPD and Supervision", "advocacy": "Advocacy", "news-events": "News and Events",
          "contact": "Contact Us", "privacy": "Privacy Policy",
          "committees": "Committees", "merch": "Merch",
          "gallery": "Gallery",
          "register": "Register Now", "mycpau": "MyCPAU", "resources": "Resources"}

def wp_links(html):
    def fix(m):
        attr, target = m.group(1), m.group(2)
        path, _, frag = target.partition("#")
        if path == "news-events.html" and frag.startswith("cat-"):
            return f'{attr}="{{{{home}}}}/category/{frag[4:]}/"'
        if path in SLUGS:
            slug = SLUGS[path]
            url = "{{home}}/" if slug == "home" else "{{home}}/" + slug + "/"
            return f'{attr}="{url}{"#" + frag if frag else ""}"'
        return m.group(0)
    html = re.sub(r'(href)="([a-z0-9-]+\.html(?:#[^"]*)?)"', fix, html)
    html = html.replace('src="assets/', 'src="{{theme}}/assets/')
    return html

def form_part(html, ftype):
    m = re.search(r'<form class="form[^"]*" data-cpau-form data-preview[^>]*>.*?</form>', html, re.S)
    form = m.group(0)
    label = re.search(r'aria-labelledby="([^"]+)"', form).group(1)
    form = re.sub(r'^<form class="form[^"]*" data-cpau-form data-preview[^>]*>',
                  f'<form class="form{" reg" if "type=\"file\"" in form else ""}" id="cpau-form-{ftype}" data-cpau-form method="post" action="{{{{action}}}}"{" enctype=\"multipart/form-data\"" if "type=\"file\"" in form else ""} novalidate aria-labelledby="{label}"><!--cpau-hidden-->',
                  form)
    return html.replace(m.group(0), f'[cpau_form type="{ftype}"]'), form

os.makedirs(f"{THEME}/content", exist_ok=True)
os.makedirs(f"{THEME}/parts", exist_ok=True)
manifest = []
for key, filename, title, desc, body in build.PAGES:
    if filename not in SLUGS:
        continue
    slug = SLUGS[filename]
    body = wp_links(body)
    if slug == "mycpau":
        body = re.sub(r'<form class="form signin".*?</form>', '[cpau_mycpau]', body, flags=re.S)
    ftype = {"contact": "contact", "register": "membership", "committees": "committee", "merch": "merch", "news-events": "newsletter"}.get(slug)
    if ftype:
        body, form = form_part(body, ftype)
        open(f"{THEME}/parts/form-{ftype}.html", "w").write(form)
    sections = re.split(r"\n(?=<section)", body.strip())
    blocks = "\n\n".join(f"<!-- wp:html -->\n{s.strip()}\n<!-- /wp:html -->" for s in sections if s.strip())
    open(f"{THEME}/content/{slug}.html", "w").write(blocks + "\n")
    manifest.append({"slug": slug, "title": TITLES[slug], "file": f"{slug}.html", "description": desc})
json.dump(manifest, open(f"{THEME}/content/pages.json", "w"), indent=2)

shutil.rmtree(f"{THEME}/assets", ignore_errors=True)
shutil.copytree(f"{SITE}/assets", f"{THEME}/assets")
print("standalone:", len(os.listdir(STAND)), "| wp pages:", len(manifest))

# Read-me for the standalone zip (kept here so rebuilds don't drop it)
open(os.path.join(STAND, "READ-ME-FIRST.txt"), "w").write("""CPAU website, standalone pages

Right-click the zip and choose "Extract All" first, then open index.html in your browser.
Each page has its styles and pictures built in, so any single page also works on its own.
The font is Inter, built into each page, so it shows correctly even offline.

Anything marked "Confirm" is still waiting on CPAU before the site goes live.
Membership fees a year: Full Member UGX 150,000, Student Member UGX 100,000, Affiliate Member UGX 100,000, Corporate Member UGX 500,000.
The forms in these pages check what you type but do not send anything. On WordPress they email CPAU.
""")
