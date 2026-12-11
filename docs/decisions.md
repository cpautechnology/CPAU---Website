# Technical Decisions

## 1. Plain Static HTML for the Draft (Decided, 4 December 2026)

The draft is plain HTML, CSS and a little JavaScript. There is no framework and no build step.

**Why:** the site can be reviewed right away, it opens in any editor, and it can be hosted for free on GitHub Pages. Its pages, styles and copy carry over unchanged to whichever platform CPAU chooses for launch.

## 2. Launch Platform (Open: CPAU to Decide)

| Option | Best when | Trade-offs |
|---|---|---|
| **WordPress** with a lightweight theme and few plugins | Staff need easy editing, and membership, events or payments are needed soon. Ugandan developers and hosts know it well. | Needs regular security updates. Too many plugins slow it down. |
| **Static site (Astro or Eleventy) plus a simple editing tool (Decap CMS or similar)** | The site is mostly information, and speed and security matter most. | Membership and payments need outside services. Editors learn a new tool. |
| **Next.js or another full framework** | Only if a custom member portal is confirmed. | Heavier to host and maintain than CPAU needs at launch. |

Record the choice and the reasons here.

## 3. Forms (Open)

The contact and membership forms check that the fields are filled in, then show a message. They do not send anything yet.

Before launch, connect them to one of these:
- the form tool of the chosen platform (for example a WordPress form plugin), or
- a form service for static sites.

Rules for whichever is chosen:
- Send submissions to an official CPAU address, never a personal Gmail account.
- Keep the unticked consent box and the link to the privacy policy.
- Keep the hidden spam trap field (`.hp`). Add a CAPTCHA only if spam becomes a problem.

## 4. Fonts

Inter is the one font for the whole website: headings, text, menus, buttons, forms and tables. CPAU asked on 5 December 2026 for the look of Bain & Company's website. Bain's own typeface is licensed to Bain, so we use Inter, a free, clean, neutral grotesk sans that's close in feel, and kept CPAU's logo colours instead of Bain red. This replaced Catamaran and Lato (chosen 4 December).

Inter is free for any use under the SIL Open Font License (the licence is in `assets/fonts/OFL.txt`). It's hosted with the site, in `assets/fonts/`, as one variable file that holds every weight. The main file is 48 KB and covers English and Ugandan names. A second file for rarer accented letters only downloads if a page needs it. The site makes no calls to Google, and the standalone pages carry the font inside them, so they show Inter even offline.

## 5. Phase 2 Features (to Confirm with CPAU)

- Online membership applications, renewals and fee payment. Check current fees and support for MTN MoMo and Airtel Money with each payment provider before choosing one.
- A members-only area for CPD records and supervision resources.
- The live psychologist directory, listing only members who opt in, with a last-checked date on each entry.
- Event registration.

## 6. Domain and Hosting (Open)

- The domain must be registered in CPAU's name, not an individual's.
- Choose a host with good routes to East Africa, automatic HTTPS and daily backups.
- Replace the placeholder `https://www.cpau.example` everywhere.
