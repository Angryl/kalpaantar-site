# Updating kalpaantar.com

The site is plain HTML. Every push to `main` republishes it in about a minute.

## Before every push

- [ ] `python -I scripts/validate.py` passes (CI runs it too).
- [ ] The page looks right at desktop width and at phone width (390 px).
- [ ] No client names, client data, personal phone numbers or secrets anywhere. This repository and site are public.
- [ ] Internal links start with `/` and point to files that exist.
- [ ] `CHANGELOG.md` has a line for the change; `sitemap.xml` lists any new page with today's date.

## Common changes

| Change | Where |
|---|---|
| Headline, intro text, focus areas | `index.html`, inside `<main>` |
| Add a contact email | `index.html` footer, as `<a href="mailto:hello@kalpaantar.com">`, only once that mailbox works |
| Colours, spacing, fonts | The `<style>` block in `index.html` (`:root` holds the colours) |
| Logo or emblem | `assets/` and the inline `<svg>` copies in `index.html`; regenerate from the logo pack |
| Social share image | `assets/og-image.png`, 1200 × 630 px |
| Search engine settings | `robots.txt`, `sitemap.xml`, the `<meta name="description">` in `index.html` |

## Adding a page

1. Create `name/index.html` (so the address is `kalpaantar.com/name/`), copying the `<head>`, header and footer from `index.html`.
2. Link it from the home page or footer with a relative link: `<a href="/name/">`.
3. Add `https://kalpaantar.com/name/` to `sitemap.xml`.
4. Run the validation script, then commit and push.

## Replacing "Coming soon" with the full site

When the site grows beyond a few pages, keep it static. Either keep hand-written HTML with one shared stylesheet in `assets/site.css`, or move to a static site generator (Astro or Eleventy) that builds with GitHub Actions. Record the decision in `CHANGELOG.md`.

## Rolling back

Every version is in git history. To undo the last change: `git revert HEAD` and push.
