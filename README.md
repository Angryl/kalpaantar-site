# kalpaantar.com

[![CI](https://github.com/Angryl/kalpaantar-site/actions/workflows/ci.yml/badge.svg)](https://github.com/Angryl/kalpaantar-site/actions/workflows/ci.yml)

The website at **<https://kalpaantar.com>**: currently a coming-soon page for Kalpaantar (कल्पान्तर), a studio for enterprise architecture, Salesforce, agentic AI and data.

| | |
|---|---|
| **Hosting** | GitHub Pages from this repository's `main` branch, root folder |
| **Domain** | `kalpaantar.com` (GoDaddy), `www.kalpaantar.com` redirects to it |
| **Stack** | Static HTML and CSS; no build step, no framework, no JavaScript needed |
| **Cost** | Free (public repository on GitHub Free) |
| **Owner** | Rudra Pratap Singh |

## Related

| Site | Repository | Purpose |
|---|---|---|
| kalpaantar.com | this one | Brand site |
| dashboard.kalpaantar.com | `Angryl/Angryl.github.io` | Dashboards hub |

## How the domain is wired

```mermaid
flowchart LR
    U[Visitor] --> D{GoDaddy DNS<br/>kalpaantar.com}
    D -->|"@ → 4 A records"| GP[GitHub Pages]
    D -->|"www → CNAME angryl.github.io"| GP
    D -->|"dashboard → CNAME angryl.github.io"| GP
    GP -->|kalpaantar.com| S[kalpaantar-site<br/>this repository]
    GP -->|dashboard.kalpaantar.com| H[Angryl.github.io<br/>dashboards hub]
```

GitHub tells the two sites apart by the `CNAME` file in each repository.

## Setup (one time)

### 1. GitHub

1. Push this repository to `main` (public).
2. **Settings → Pages → Build and deployment**: Source **Deploy from a branch**, branch `main`, folder `/ (root)`.
3. **Custom domain** fills in from the `CNAME` file (`kalpaantar.com`). After DNS resolves, tick **Enforce HTTPS**.
4. **Settings → Branches**: protect `main`, requiring a pull request and the `CI` check (optional for a one-person site).
5. **Settings → Secrets and variables → Actions → Variables**: add `BLOCKED_TERMS`, a comma-separated list of client and project names that must never appear on the site. CI fails if any page contains one. The list stays out of the public code.

`kalpaantar.com` is already a verified domain on the `Angryl` account, which stops anyone else from claiming it on GitHub Pages.

### 2. GoDaddy DNS (kalpaantar.com → DNS)

| Type | Name | Value | TTL |
|---|---|---|---|
| A | `@` | `185.199.108.153` | 1 hour |
| A | `@` | `185.199.109.153` | 1 hour |
| A | `@` | `185.199.110.153` | 1 hour |
| A | `@` | `185.199.111.153` | 1 hour |
| CNAME | `www` | `angryl.github.io` | 1 hour |
| CNAME | `dashboard` | `angryl.github.io` | 1 hour |

Delete GoDaddy's default `@` A record ("Parked") and any **Forwarding** set on the domain, or they will override these. Keep the `TXT` record GitHub gave for domain verification.

### 3. Check

- `https://kalpaantar.com` shows the page with a padlock.
- `https://www.kalpaantar.com` redirects to `https://kalpaantar.com`.
- `https://kalpaantar.com/anything` shows the custom 404 page.

DNS changes usually apply in minutes, sometimes up to 24 hours; the HTTPS certificate follows within about an hour.

## Updating the site

Edit, commit, push to `main`. GitHub Pages republishes in about a minute. See [docs/updating.md](docs/updating.md) for adding sections and pages, the social preview image and the checklist before a push.

Brand rules (colours, fonts, logo use) are in [docs/brand.md](docs/brand.md).

## Repository layout

```text
.
├── .github/
│   ├── workflows/ci.yml        # Checks links, assets, domain and personal data on every push
│   ├── CODEOWNERS
│   ├── dependabot.yml
│   └── pull_request_template.md
├── assets/
│   ├── kalpaantar-logo.svg      # Horizontal logo, for dark backgrounds
│   ├── kalpaantar-emblem.svg    # Dawn of Ages emblem
│   ├── og-image.png             # 1200 × 630 social share image
│   ├── favicon.svg, apple-touch-icon.png, icon-192.png, icon-512.png
├── docs/
│   ├── brand.md
│   └── updating.md
├── scripts/
│   └── validate.py              # Guard-rails used by CI
├── .editorconfig
├── .nojekyll                    # Serve files as they are, no Jekyll build
├── 404.html
├── CHANGELOG.md
├── CLAUDE.md                    # Rules for AI assistants editing this site
├── CNAME                        # kalpaantar.com
├── LICENSE
├── README.md
├── favicon.ico
├── index.html                   # The coming-soon page (logo and emblem inlined)
├── robots.txt
└── sitemap.xml
```

## License

Content, logo and design: all rights reserved. See [LICENSE](LICENSE).
