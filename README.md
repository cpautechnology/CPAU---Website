# CPAU Website

Website of the Clinical Psychologists Association Uganda (CPAU): 17 pages, the MyCPAU member area, forms, and a WordPress plugin and theme.

**Live site:** https://cpautechnology.github.io/CPAU---Website/
**Every page address:** see [PAGE-URLS.txt](PAGE-URLS.txt)

## Folders

| Folder | What It Holds |
|---|---|
| `site/` | The website itself: 17 pages, 404 page, sitemap, styles, scripts, logo and fonts. This is what GitHub Pages publishes |
| `wordpress/plugin/cpau-site/` | The CPAU Website plugin. One upload installs the theme, all pages, the menu and forms |
| `wordpress/theme/cpau/` | The CPAU WordPress theme (uses the same styles and images as `site/`) |
| `docs/` | Confirm Log, decisions, design tokens, editor guide, ERP connection, hosting options |
| `tools/` | Scripts that build the pages and package the WordPress files |
| `.github/workflows/` | Publishes the site and builds the WordPress zips on every change |

## How Publishing Works

Every change pushed to `main` runs **Publish Website** (Actions tab):

1. Builds `CPAU WordPress Plugin.zip` and `CPAU WordPress Theme.zip`
2. Publishes `site/` to GitHub Pages

The WordPress zips can be downloaded from the finished run under **Artifacts › CPAU WordPress Packages**.

**One-time setup:** Settings › Pages › Source: **GitHub Actions**.

## Editing Pages

Pages are generated from `tools/build.py` (shared header, menu and footer):

```
python3 tools/extras.py          # rebuilds site/, the standalone pages and the WordPress content
bash tools/package-wordpress.sh  # makes the WordPress zips in dist/
```

## Forms

On GitHub Pages the forms show but cannot send emails. For working forms, use the WordPress plugin.

## Before Launch

Open items are on the Confirm Log: `docs/confirm-list.md`.
