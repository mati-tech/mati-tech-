# Mati-Tech Portfolio

This repository contains two versions of the Mati-Tech portfolio website:

1. A Flutter portfolio application at the repository root.
2. A server-rendered Jaspr site in `site/`, backed by an optional Directus CMS.

The two implementations share the goal of presenting profile information, education, skills, certifications, projects and a contact section, but they have separate build and run workflows.

## Repository layout

| Path | Purpose |
|---|---|
| `lib/` | Flutter portfolio application and page sections |
| `assets/` | Portfolio images, certification images and CV document |
| `site/` | Jaspr server-rendered website, localized content, contact handler and Directus client |
| `directus/` | Local Directus CMS Docker Compose setup and environment template |
| `render.yaml` | Render Static Site build for the Flutter web application |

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

The Render Blueprint downloads the pinned Flutter SDK, enables web support, resolves packages and builds the web output in `build/web`.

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
