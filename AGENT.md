# AGENT.md: guide for AI agents working on this repo

This repo holds the personal portfolio of **Matiullah Aziz** (brand: **mati-tech**).
The live site is **https://mati-tech.onrender.com**, with English at `/` and Russian at `/ru/`.

Read this file first. Then check `IMPROVEMENT.md` for the task backlog, and update both files when you finish a task.

---

## 1. What is deployed

The live site is **plain static HTML and CSS in `public/`**. It has no framework, no JavaScript and no build step on the server.

| Path | What it is | Edit by hand? |
|---|---|---|
| `website/content.py` | **All site text** in English and Russian, plus projects, certificates, skills and contacts | Yes, this is where content changes go |
| `website/build.py` | Generator: writes `public/` from `content.py`, with inline CSS, templates, SEO tags and JSON-LD | Yes, for design and SEO changes |
| `public/` | Generated site that Render serves. Commit it. | No, regenerate it with the build script |
| `public/img/` | Optimised WebP and JPEG images: photo, Open Graph image, certificates | Replace files if needed |
| `public/files/Matiullah_Aziz_CV.pdf` | CV download (English, with the M.Sc.) | Replace the file to update the CV |
| `render.yaml` | Render Blueprint: static site, publishes `public/` | Only if deploy settings change |
| `lib/`, `web/`, `pubspec.yaml`, `android/`, `ios/`, ... | **Old Flutter version, not deployed** | No |
| `site/`, `directus/` | **Old Jaspr + Directus version, not deployed** | No |

The certificate originals are in `site/web/images/*.png`, and the original photo is `assets/profile.jpg`.

## 2. How to change the site

```bash
# 1. edit website/content.py (text) or website/build.py (design/SEO)
python3 website/build.py          # regenerates public/ (Python 3 only, no packages)
python3 -m http.server 8765 -d public   # preview at http://localhost:8765 and /ru/
git add website public && git commit -m "..." && git push
```

Rules:
- **Every text change goes in both languages** (`T["en"]` and `T["ru"]` and each project's `en`/`ru`).
- **Use only true facts about Matiullah.** Don't invent numbers, clients, awards or skills. The sources of truth are his CV (`public/files/Matiullah_Aziz_CV.pdf`), the certificates, and what he says.
- **Never publish** his home street address, his passport details or his date of birth. The site shows "Moscow, Russia" only.
- After rebuilding, check that the JSON-LD still parses:
  `python3 -c "import json,re;h=open('public/index.html').read();json.loads(re.search(r'ld\+json\">(.*?)</script>',h).group(1));print('ok')"`
- Keep the pages light: no web fonts, no JS frameworks, images in WebP, below-the-fold images with `loading="lazy"`.
- Work on a branch and open a PR. Merging to `main` deploys.

## 3. Deploying on Render

Render auto-deploys from `main`. `render.yaml` defines:

```yaml
type: web, runtime: static, name: mati-tech
buildCommand: echo "Static site, nothing to build"
staticPublishPath: public
```

### Known open issue (December 2026): check this first

After PR #2 was merged (commit `0cdd25c`), **mati-tech.onrender.com still served the old Flutter build** (page title `mati_tech`).

- The Render service behind `mati-tech.onrender.com` is **not** in the Render workspace that was connected during that session ("Matiullah's workspace", `tea-dci703k9v7es739fhasg`, login mati.aziz2002@gmail.com). That workspace only has `nova_store`, `mati-tech-academy`, `mati-tech-jobs-*`. The portfolio service lives in **another Render account** of the owner.
- That service was probably created manually, not from the Blueprint. If so, it ignores `render.yaml` and still runs the old Flutter build command with publish directory `build/web`. The Flutter source is still in the repo, so that build still succeeds and serves the old site.

**Fix (needs the owner's Render account):** open the static site that serves mati-tech.onrender.com, then go to **Settings**:
- Build Command: `echo "Static site"`
- Publish Directory: `public`
- Then **Manual Deploy → Deploy latest commit**.

Alternative: connect the repo as a **Blueprint** (New → Blueprint → this repo) so `render.yaml` manages the service. A new service can't take the `mati-tech` subdomain while the old service holds it. Either delete or rename the old one first (only with the owner's OK), or attach a custom domain.

### How to verify a deploy

```bash
curl -s https://mati-tech.onrender.com/ | grep -o '<title>[^<]*</title>'
# expected: <title>Matiullah Aziz — Software Engineer in Moscow | Python, Kotlin, Android, Flutter</title>
# old Flutter build: <title>mati_tech</title>
curl -s -o /dev/null -w "%{http_code}\n" https://mati-tech.onrender.com/ru/          # 200
curl -s -o /dev/null -w "%{http_code}\n" https://mati-tech.onrender.com/sitemap.xml  # 200
curl -s -o /dev/null -w "%{http_code}\n" https://mati-tech.onrender.com/files/Matiullah_Aziz_CV.pdf  # 200
```

Also open the page in a browser at phone width (390 px) and desktop width (1366 px), in both light and dark mode. Check that there's no horizontal scroll and that the images load.

## 4. SEO setup

Already in the pages: per-language `<title>` and description, canonical, `hreflang` (en, ru, x-default), Open Graph and Twitter tags (`/img/og-matiullah-aziz.jpg`), schema.org `ProfilePage` + `Person` JSON-LD, `sitemap.xml` and `robots.txt`.

Search engine verification files: `public/google0a22d95c5e774585.html` (Google) and `public/yandex_9c8c64f3ffe4f44a.html` (Yandex), with copies in `web/` for the old Flutter build. **Never delete or rename them**, or verification is lost. `build.py` doesn't touch them.

Still needs the owner (see `IMPROVEMENT.md`): clicking Verify in Google Search Console once the site is live, and clicking Check in Yandex Webmaster. Put the verification `<meta>` tags in `head()` in `website/build.py`, rebuild, deploy, and then submit `https://mati-tech.onrender.com/sitemap.xml`.

## 5. Facts about the owner, for content

- Matiullah Aziz (Матиулла Азиз), software engineer in Moscow, Afghan citizen.
- M.Sc. Applied Informatics, RUDN University, 09/2026 – 07/2028 (full-time).
- B.Sc. Software Engineering, RTU MIREA, 09/2022 – 07/2026. Thesis on a mobile app for an electronics online store (Storely), graded Excellent. MIREA is rated H+ in anabin.
- Founder of mati-tech, his own software studio (09/2022 – present). IT support and hardware technician in Kabul (2018–2021).
- Languages: Dari/Persian (native), English (EF SET C1, 2022), Russian (B2).
- Contacts: azizmatiullah@yahoo.com, +7 968 469-48-73, github.com/mati-tech, linkedin.com/in/mati-tech.
- Looking for Junior/Middle Backend (Python) or Android roles: Moscow, remote, or Germany (EU Blue Card).

## 6. Work log

Add one line per task, newest first.

- 2026-12-27: Added the Yandex Webmaster verification file `public/yandex_9c8c64f3ffe4f44a.html` (and in `web/`).
- 2026-12-27: Added the Google Search Console verification file `public/google0a22d95c5e774585.html`.
- 2026-12-25: Added AGENT.md and IMPROVEMENT.md.
- 2026-12-25: PR #2. Replaced Flutter site with static `public/` (EN + RU), SEO, new content. Deploy not yet confirmed live (see §3).
