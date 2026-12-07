# Rules for this repository

This is the public website kalpaantar.com, served by GitHub Pages from `main`. Read `README.md`, `docs/updating.md` and `docs/brand.md` before changing anything.

## Hard rules

- **Public repository, public site.** Never add client names, client data, Salesforce org details, dashboards, personal phone numbers, addresses or secrets. Client work never appears here.
- **Keep it static.** Plain HTML and CSS; no tracking scripts, analytics or third-party embeds without the owner's OK. Fonts may load from Google Fonts.
- **Do not touch `CNAME`** (must stay `kalpaantar.com`) **or DNS.** For DNS changes, tell the owner which GoDaddy record to add.
- **Brand:** follow `docs/brand.md`. Kalachakra is the logo; the Dawn of Ages emblem is only a hero image.
- **No invented facts:** no made-up clients, numbers, testimonials, dates or contact details. Ask, or leave a clearly marked placeholder out of the published page.

## Working practice

- Run `python -I scripts/validate.py` before every commit.
- Check the page at desktop and 390 px phone width.
- Update `CHANGELOG.md`, and `sitemap.xml` for new pages.
- Commit to `main` only when the owner has asked for the change.
