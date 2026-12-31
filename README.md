# Mati-Tech Portfolio

Live site: https://mati-tech.github.io/mati-tech-/ (English) · https://mati-tech.github.io/mati-tech-/ru/ (Russian)

> **AI agents and contributors:** start with [`AGENT.md`](AGENT.md), which covers structure, rules, deploy and verification. The task backlog is in [`IMPROVEMENT.md`](IMPROVEMENT.md).

## Live website: static HTML in `public/`

The live portfolio is plain static HTML and CSS, with no framework and no JavaScript, so it opens instantly and search engines can read every word.

- **Edit the content** in `website/content.py` (all texts in English and Russian, projects, certificates, skills).
- **Rebuild** with `python3 website/build.py`. This regenerates `public/` (pages, `sitemap.xml`, `robots.txt`, manifest). It needs only Python 3, with no packages.
- **Deploy**: push to `main`. GitHub Actions runs `website/build.py`, adjusts paths for the repository's GitHub Pages project URL, and deploys `public/` automatically. The workflow is `.github/workflows/deploy-pages.yml`.
- **SEO** included: title and description per language, canonical and `hreflang` links, Open Graph and Twitter cards (`public/img/og-matiullah-aziz.jpg`), schema.org `Person`/`ProfilePage` JSON-LD, sitemap and robots.txt.
- **CV** download: `public/files/Matiullah_Aziz_CV.pdf`. Replace the file to update it.

## Older versions

This repository also keeps two earlier versions of the portfolio. They are not deployed:

1. A Flutter portfolio application at the repository root.
2. A server-rendered Jaspr site in `site/`, backed by an optional Directus CMS.

## Repository layout

| Path | Purpose |
|---|---|
| `public/` | **Live static website** (generated and deployed to GitHub Pages) |
| `website/` | Content and generator for `public/` |
| `lib/` | Flutter portfolio application and page sections (older version) |
| `assets/` | Portfolio images, certification images and CV document |
| `site/` | Jaspr server-rendered website, localized content, contact handler and Directus client (older version) |
| `directus/` | Local Directus CMS Docker Compose setup and environment template |
| `.github/workflows/deploy-pages.yml` | Automatic GitHub Pages build and deployment |

The server-rendered implementation has a more detailed guide in [site/README.md](site/README.md).

## Flutter application

### Requirements

- Flutter stable with Dart SDK 3.9 or newer.
- A supported Flutter target (web, Android, iOS or desktop as configured in Flutter).

### Run locally

```bash
flutter pub get
flutter run -d chrome
```

To build the Flutter web version:

```bash
flutter build web --release
```

The Flutter version is no longer deployed; GitHub Pages publishes the generated static site in `public/`.

## Server-rendered Jaspr site

The `site/` directory contains a Jaspr server application. It renders HTML on the server and can load editable portfolio content from Directus, with built-in fallback content when Directus is not configured.

For local development:

```bash
dart pub global activate jaspr_cli
cd site
dart pub get
jaspr serve
```

Open http://localhost:8080.

### Optional Directus CMS

A local Directus instance can be started from `directus/`:

```bash
cd directus
cp .env.example .env
# Replace every placeholder in .env with local development values.
docker compose up -d
```

Then seed the content schema and sample content from the `site/` directory:

```bash
cd ../site
dart pub get
dart run tool/seed_directus.dart http://localhost:8055 <admin-email> <admin-password>
```

Configure `DIRECTUS_URL` when running the Jaspr site to load CMS content. See [site/README.md](site/README.md) for all supported environment variables and deployment details.

## Privacy and configuration

- The repository contains a CV document and portfolio photos under `assets/`. Review those files before sharing or publishing the repository, and keep only information intended to be public.
- Do not commit Directus secrets, admin passwords, API tokens or production configuration. Use `directus/.env.example` as a template and keep the real `.env` file untracked.
- Contact-form credentials belong in server-side environment variables, never in Flutter or browser code.

## Further documentation

- [Jaspr site setup and deployment](site/README.md)
- [Directus local environment template](directus/.env.example)
