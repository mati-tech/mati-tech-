# IMPROVEMENT.md: backlog for the portfolio site

Work top to bottom. When a task is done, tick it, add the PR number, and add a line to the work log in `AGENT.md`.
Items marked **(owner)** need Matiullah himself: his Render or Google account, a decision, or facts only he knows.

## P0: make the new site live

- [ ] **Confirm the static site is live on mati-tech.onrender.com.** Run the checks in `AGENT.md` §3.
      If the title is still `mati_tech`, the Render service still builds Flutter.
- [ ] **(owner) Fix the Render service settings:** Build Command `echo "Static site"`, Publish Directory `public`, then Manual Deploy.
      The service is in a Render account other than the `mati.aziz2002@gmail.com` workspace.
- [ ] After it's confirmed live, check every link on the page: the demo links, the GitHub links, the CV download and the certificate images.
- [ ] After it's confirmed live for a week, consider deleting the old Flutter files (`lib/`, `web/`, `pubspec.*`, `android/`, `ios/`, `linux/`, `macos/`, `windows/`, `test/`). Do this in a separate PR, and only with the owner's OK.

## P1: get found by search engines

- [ ] **(owner)** Finish **Google Search Console**: the verification file `public/google0a22d95c5e774585.html` is in place. Once the site is live, click **Verify** in Search Console, then submit `/sitemap.xml`.
- [ ] **(owner)** Finish **Yandex Webmaster**: the verification file `public/yandex_9c8c64f3ffe4f44a.html` is in place (with a copy in `web/`). Click **Check** in Yandex Webmaster, then submit `/sitemap.xml`.
- [ ] Put the website link on every profile: GitHub profile and its README, LinkedIn, hh.ru CV, Habr Career, Telegram. These backlinks help ranking.
- [ ] **(owner)** Decide on a custom domain. The old `mati-tech.info` is still listed in some places. If it's connected in Render, update `BASE_URL` in `website/content.py` and rebuild.
- [ ] Add one page per main project (`/projects/btc-forecast/` and so on, in EN and RU), with screenshots and a longer write-up. That means more indexable text and keywords such as "Python FastAPI developer Moscow".
- [ ] Add `BreadcrumbList` and `SoftwareSourceCode` / `CreativeWork` JSON-LD for the project pages.

## P2: content

- [ ] Add screenshots or GIFs for BTC Forecast, Nova Market, Mati-Tech Jobs and BitCollector. Use WebP, lazy-load them, and keep each under about 80 KB.
- [ ] **(owner)** Add a Telegram contact (username) to the contact section.
- [ ] Offer a Russian CV download on `/ru/`. The current Russian CV contains the home address, so make a version without it first.
- [ ] Update the BTC Forecast description when the deep-learning (LSTM/Transformer) version ships.
- [ ] Mark the robot remote-control project as done, with a demo, when the M.Sc. project is ready.
- [ ] Keep `content.py` in sync with the newest CV after each change in his job search.

## P3: features and quality

- [ ] Contact form without a backend: Formspree, or a small endpoint that forwards to his Telegram bot. Keep `mailto:` as a fallback.
- [ ] Privacy-friendly analytics, such as Yandex Metrica (good for Russia) or Plausible. It should load async and not slow the page.
- [ ] Optional light/dark toggle button. The site currently follows the system setting only.
- [ ] Lighthouse audit (mobile). Target 95+ for Performance, Accessibility, Best Practices and SEO. Fix anything it flags.
- [ ] Give the certificate thumbnails their real `width`/`height` attributes. The current 480×360 is a placeholder ratio; CSS crops the images, so this is not visible.
- [ ] CI with GitHub Actions: run `python3 website/build.py` and `git diff --exit-code public/`, so `public/` can never drift from `content.py`. Also check the JSON-LD parses and run a link checker.
- [ ] Optional: a Dari/Persian version (`/fa/`, right-to-left layout). Use Afghan Dari phrasing, not Iranian Persian.

## Done

- [x] PR #2: static site in `public/` (EN + RU), new content, SEO tags, JSON-LD, sitemap, robots, 404, manifest, optimised images, `render.yaml` for a static publish.
- [x] AGENT.md and IMPROVEMENT.md added.
