# mati-tech site (Jaspr + Directus)

A server-rendered version of the portfolio. Every page is real HTML on first load,
so search engines can index it (the Flutter web app in the repo root renders into a canvas).

```
site/                 Jaspr app (Dart, server mode)
  lib/main.server.dart   entrypoint: renders pages + POST /api/contact
  lib/app.dart           home page, loads content from Directus
  lib/components/        page sections (header, about, education, ...)
  lib/data/              models + built-in fallback content
  lib/services/          Directus client, contact form → Telegram
  web/                   static files (styles.css, images)
  tool/seed_directus.dart  creates the Directus schema and fills it
directus/             docker-compose for a local Directus CMS
```

## Run it

Needs the Dart SDK (3.8+) and the Jaspr CLI:

```
dart pub global activate jaspr_cli
cd site
dart pub get
jaspr serve
```

Open http://localhost:8080. With no Directus configured it shows the built-in content.

## Hook up Directus

```
cd directus
copy .env.example .env      # edit SECRET / ADMIN_EMAIL / ADMIN_PASSWORD
docker compose up -d        # admin UI on http://localhost:8055
cd ../site
dart run tool/seed_directus.dart http://localhost:8055 <admin-email> <admin-password>
```

Then start the site pointing at Directus:

```
$env:DIRECTUS_URL = "http://localhost:8055"
jaspr serve
```

Edit anything in the Directus admin; the site picks it up within `CONTENT_CACHE_SECONDS` (default 60).
If Directus is down, the site keeps serving the last content it fetched, or the fallback.

## Environment variables

| Variable | Purpose |
|---|---|
| `DIRECTUS_URL` | Directus base URL. Unset → fallback content only |
| `DIRECTUS_TOKEN` | Optional static token (not needed: the seed script makes the collections publicly readable) |
| `CONTENT_CACHE_SECONDS` | How long fetched content is reused (default 60) |
| `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | Where the contact form sends messages. Kept on the server |
| `PORT` | Port to listen on (default 8080) |

## Deploy

`jaspr build` produces `build/jaspr/app` (server executable) plus `build/jaspr/web`; keep them together.
Or use the `Dockerfile` in this folder (e.g. a Render "Web Service" with root directory `site`).
Directus needs its own host (Directus Cloud, or the docker-compose on a VPS with Postgres instead of SQLite).
