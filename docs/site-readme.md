# CPAU Website

Website for the **Clinical Psychologists Association Uganda (CPAU)**: *Excellence in Clinical Psychology*.

This is a draft for CPAU's review. It is plain HTML, CSS and a little JavaScript, with no build step, so anyone can open it in VS Code, run it locally, or put it on GitHub.

## Pages

| File | Page | In the menu |
|---|---|---|
| `index.html` | Home, with the How's the Day Going? check-in | Logo |
| `about.html` | Who we are, objectives, Leadership and Governance (Executive Committee, Board, Service in CPAU), partners | About |
| `what-we-do.html` | Our work, who does what in mental health care | What We Do |
| `membership.html` | Benefits, membership types and fees, how to join | Membership |
| `cpd-supervision.html` | CPD sessions and clinical supervision | Membership › CPD & Supervision |
| `advocacy.html` | Workforce figures and policy work | Advocacy + Events › Advocacy and Policy |
| `news-events.html` | News, statements, events and The CPAU Brief newsletter signup | Advocacy + Events › Events |
| `resources.html` | Public resources | Resources |
| `get-help.html` | Emergency numbers, helplines, worried about someone | Resources › Get Help Now |
| `contact.html` | Contact details and form | Contact |
| `register.html` | Membership application and MyCPAU account | Register Now button |
| `mycpau.html` | Member sign-in | MyCPAU, top bar |
| `committees.html` | The nine committees and the expression of interest form | Linked from About |
| `find-a-psychologist.html` | Directory (switched off until members opt in) | Footer |
| `merch.html` | Merchandise order form | Footer |
| `gallery.html` | Photo gallery (photos to come) | Footer |
| `privacy.html` | Privacy policy | Footer |
| `404.html` | Page not found | — |

## Folder Layout

```
cpau-website/
├── *.html                 one file per page
├── assets/
│   ├── css/styles.css     all styles; colours from the CPAU logo
│   ├── js/main.js         form checks only; the site works without it
│   ├── fonts/             Inter, the site's one font (free, licence in OFL.txt)
│   └── img/               logo, favicon, hero illustration
├── docs/
│   ├── confirm-list.md    every fact CPAU must sign off before launch
│   ├── decisions.md       technical choices and what is still open
│   ├── design-tokens.json colours, type and spacing, with contrast notes
│   ├── editor-guide.md    how to update content
├── sitemap.xml
└── robots.txt
```

## Maker's Mark

The footer shows the MidāsRDT credit ("Created & Gifted by MidāsRDT") beside the copyright line. It lives in `assets/midasrdt/` and is embedded with an iframe, so its animation stays inside its own small box. Keep the brand spelling MidāsRDT (no space, macron on the ā).

## Run It Locally

0. If you downloaded a zip, **right-click it and choose Extract All** first. Opening a page from inside the zip shows it without styles or images, because Windows copies out only that one file.
1. Open the `cpau-website` folder in VS Code.
2. Install the **Live Server** extension, right-click `index.html` and choose **Open with Live Server**.
   Or, with Python installed, run `python -m http.server 8000` in the folder and open http://localhost:8000.

## Put It on GitHub

```bash
cd cpau-website
git init
git add .
git commit -m "First draft of the CPAU website"
git branch -M main
git remote add origin https://github.com/<your-account>/cpau-website.git
git push -u origin main
```

To preview it online for free, open the repository on GitHub, go to **Settings → Pages**, choose **Deploy from a branch**, then `main` and `/ (root)`. GitHub gives you a link within a few minutes.

## Publishing Options

See `docs/hosting-options.md` for GitHub Pages compared with WordPress. A ready-made WordPress theme, `CPAU WordPress Theme.zip`, is supplied alongside this folder: it creates every page and the menu, and its forms email CPAU.

## Before Launch

- Work through `docs/confirm-list.md`. Every yellow **Confirm** tag on the site comes from that list.
- Remove the draft notice bar at the top of each page, and the **Sample** events and news.
- On GitHub Pages the forms (Register Now, Contact, Committees, Merch, The CPAU Brief) check the fields but send nothing. Connect them to a form service, or use the WordPress theme, where they email CPAU (see `docs/decisions.md`).
- Replace `https://www.cpau.example` in every page, `sitemap.xml` and `robots.txt` with CPAU's real domain.
- Run the checks in the `cpau-qa-launch` skill: accessibility, speed on a real phone, links, privacy.

## Full Address of Every Page

See PAGE-URLS.txt for the full web address of all 17 pages on GitHub Pages, WordPress and any web host.
