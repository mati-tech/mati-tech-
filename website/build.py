"""Builds the static portfolio into ../public. Run: python3 website/build.py

No dependencies, no build step on the server: Render serves the files in public/ as they are.
"""
import json
import os
from datetime import date
from html import escape as e

from content import BASE_URL, CERTS, PERSON, PROJECTS, SKILLS, T

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC = os.path.join(ROOT, "public")

ICONS = {
    "mail": '<path d="M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="m22 6-10 7L2 6"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>',
    "arrow": '<path d="M7 17 17 7"/><path d="M7 7h10v10"/>',
    "pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    "code": '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    "phone2": '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    "spark": '<path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
}


def icon(name, size=18):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


CSS = r"""
:root{--bg:#f7f8fb;--bg2:#ffffff;--text:#0f172a;--muted:#475569;--line:#e2e8f0;--accent:#0d9488;--accent2:#4f46e5;
--chip:#eef2f7;--shadow:0 1px 2px rgba(15,23,42,.06),0 8px 24px rgba(15,23,42,.06);--radius:18px;color-scheme:light}
@media (prefers-color-scheme:dark){:root{--bg:#0b0f19;--bg2:#121826;--text:#e6e9f0;--muted:#9aa4b8;--line:#232c3d;
--accent:#2dd4bf;--accent2:#818cf8;--chip:#1a2233;--shadow:0 1px 2px rgba(0,0,0,.3),0 10px 30px rgba(0,0,0,.25);color-scheme:dark}}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
a{color:inherit}img{max-width:100%;height:auto;display:block}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-999px}.skip:focus{left:16px;top:12px;z-index:99;background:var(--bg2);padding:8px 12px;border-radius:8px}
header.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 82%,transparent);backdrop-filter:saturate(1.4) blur(12px);-webkit-backdrop-filter:saturate(1.4) blur(12px);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;gap:16px;height:62px}
.brand{font-weight:800;letter-spacing:-.02em;text-decoration:none;font-size:18px;white-space:nowrap}
.brand b{color:var(--accent)}
nav.links{display:flex;gap:4px;margin-left:auto;overflow-x:auto;scrollbar-width:none}nav.links::-webkit-scrollbar{display:none}
nav.links a{text-decoration:none;color:var(--muted);font-size:14.5px;padding:6px 10px;border-radius:999px;white-space:nowrap}
nav.links a:hover{color:var(--text);background:var(--chip)}
.lang{font-size:13px;font-weight:700;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:5px 11px;white-space:nowrap}
.lang:hover{border-color:var(--accent);color:var(--accent)}
@media (max-width:860px){nav.links{display:none}.lang{margin-left:auto}}
.hero{padding:72px 0 40px;position:relative;overflow:hidden}
.hero:before{content:"";position:absolute;top:0;right:-180px;width:520px;height:520px;border-radius:50%;
background:radial-gradient(closest-side,color-mix(in srgb,var(--accent) 22%,transparent),transparent);pointer-events:none}
.hero-grid{display:grid;grid-template-columns:1.25fr .75fr;gap:48px;align-items:center;position:relative}
.eyebrow{display:inline-flex;align-items:center;gap:8px;color:var(--accent);font-weight:700;font-size:14px;letter-spacing:.02em;text-transform:uppercase}
.eyebrow:before{content:"";width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 4px color-mix(in srgb,var(--accent) 22%,transparent)}
h1{font-size:clamp(40px,7vw,72px);line-height:1.02;letter-spacing:-.035em;margin:14px 0 18px;font-weight:850}
.lead{font-size:clamp(18px,2.2vw,21px);color:var(--muted);max-width:620px;margin:0 0 18px}
.open{display:inline-block;font-size:14.5px;padding:8px 14px;border-radius:12px;background:var(--chip);border:1px solid var(--line);margin-bottom:26px}
.ctas{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 18px;border-radius:12px;font-weight:650;text-decoration:none;border:1px solid var(--line);background:var(--bg2);transition:transform .15s,border-color .15s}
.btn:hover{transform:translateY(-1px);border-color:var(--accent)}
.btn.primary{background:var(--text);color:var(--bg);border-color:var(--text)}
.photo{position:relative;justify-self:center;width:min(360px,100%)}
.photo img{border-radius:28px;aspect-ratio:1;object-fit:cover;box-shadow:var(--shadow);border:1px solid var(--line)}
.photo:after{content:"";position:absolute;inset:-10px;border-radius:34px;z-index:-1;background:linear-gradient(135deg,var(--accent),var(--accent2));opacity:.35;filter:blur(18px)}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:44px}
.fact{background:var(--bg2);border:1px solid var(--line);border-radius:16px;padding:16px 18px}
.fact b{display:block;font-size:22px;letter-spacing:-.02em}.fact span{color:var(--muted);font-size:14px}
@media (max-width:860px){.hero{padding-top:40px}.hero-grid{grid-template-columns:1fr;gap:28px}.photo{order:-1;width:180px;justify-self:start}
.photo img{border-radius:24px}.facts{grid-template-columns:repeat(2,1fr)}}
section{padding:56px 0;scroll-margin-top:64px}
h2{font-size:clamp(28px,4vw,38px);letter-spacing:-.03em;line-height:1.15;margin:0 0 8px}
.sub{color:var(--muted);margin:0 0 28px}
.about p{font-size:18px;max-width:780px;margin:0 0 14px}
.grid{display:grid;gap:16px}.g2{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
@media (max-width:960px){.g3,.g4{grid-template-columns:repeat(2,1fr)}}@media (max-width:640px){.g2,.g3,.g4{grid-template-columns:1fr}}
.card{background:var(--bg2);border:1px solid var(--line);border-radius:var(--radius);padding:22px;box-shadow:var(--shadow);display:flex;flex-direction:column}
.card h3{margin:0 0 6px;font-size:19px;letter-spacing:-.01em;line-height:1.3}
.card p{margin:0;color:var(--muted);font-size:15.5px}
.svc .ic{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:color-mix(in srgb,var(--accent) 14%,transparent);color:var(--accent);margin-bottom:14px}
.tag{display:flex;flex-wrap:wrap;align-items:center;gap:6px 0;font-size:12.5px;font-weight:700;color:var(--accent);text-transform:uppercase;letter-spacing:.04em;margin-bottom:8px}
.status{white-space:nowrap;display:inline-block;font-size:12px;font-weight:700;padding:2px 8px;border-radius:999px;border:1px solid var(--line);color:var(--muted);margin-left:6px;text-transform:none;letter-spacing:0;vertical-align:1px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 0;padding:0;list-style:none}
.chips li{font-size:13px;padding:3px 10px;border-radius:999px;background:var(--chip);color:var(--text)}
.plinks{display:flex;gap:14px;margin-top:auto;padding-top:16px}
.plinks a{display:inline-flex;align-items:center;gap:4px;font-weight:650;font-size:14.5px;text-decoration:none;color:var(--accent)}
.plinks a:hover{text-decoration:underline}
.more{margin-top:20px}.more h3{font-size:17px;margin:0 0 12px}
.tl{list-style:none;margin:0;padding:0;position:relative}
.tl:before{content:"";position:absolute;left:7px;top:8px;bottom:8px;width:2px;background:var(--line)}
.tl>li{position:relative;padding:0 0 26px 34px}
.tl>li:before{content:"";position:absolute;left:0;top:7px;width:16px;height:16px;border-radius:50%;background:var(--bg);border:3px solid var(--accent)}
.tl h3{margin:0;font-size:18px}.meta{color:var(--muted);font-size:14.5px;margin:2px 0 8px}
.when{font-size:13px;font-weight:700;color:var(--accent);white-space:nowrap}
.tl .head{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
.tl ul{margin:6px 0 0;padding-left:18px;color:var(--muted)}.tl ul li{margin:3px 0}
.tl p{margin:0;color:var(--muted)}
.two{display:grid;grid-template-columns:1.4fr .6fr;gap:32px}@media (max-width:860px){.two{grid-template-columns:1fr}}
.skillgrp h3{font-size:15px;margin:0 0 8px;color:var(--muted);font-weight:700}
.langs{list-style:none;padding:0;margin:0}.langs li{display:flex;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}
.langs span{color:var(--muted)}
.cert{text-decoration:none;padding:0;overflow:hidden}
.cert .thumb{background:var(--chip);aspect-ratio:4/3;display:grid;place-items:center;overflow:hidden}
.cert img{width:100%;height:100%;object-fit:cover;object-position:top;transition:transform .3s}
.cert:hover img{transform:scale(1.04)}
.cert .cap{padding:14px 16px}.cert h3{font-size:15.5px;margin:0 0 2px}.cert p{font-size:13.5px}
.contact{background:linear-gradient(135deg,color-mix(in srgb,var(--accent) 16%,var(--bg2)),color-mix(in srgb,var(--accent2) 14%,var(--bg2)));
border:1px solid var(--line);border-radius:28px;padding:clamp(24px,5vw,48px)}
.contact .rows{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-top:22px}@media (max-width:640px){.contact .rows{grid-template-columns:1fr}}
.contact a.row{display:flex;align-items:center;gap:12px;padding:14px 16px;border-radius:14px;background:var(--bg2);border:1px solid var(--line);text-decoration:none;font-weight:600;word-break:break-word}
.contact a.row:hover{border-color:var(--accent)}.contact a.row small{display:block;color:var(--muted);font-weight:500;font-size:13px}
footer{padding:36px 0 48px;color:var(--muted);font-size:14px}
footer .wrap{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
footer a{color:var(--muted)}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px;border-radius:6px}
@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important}}
"""


def jsonld(t):
    en = t["lang"] == "en"
    url = BASE_URL + t["path"]
    person = {
        "@type": "Person",
        "@id": BASE_URL + "/#person",
        "name": PERSON["name_en"],
        "alternateName": [PERSON["name_ru"], "Mati Aziz", "Matiulla Aziz"],
        "url": BASE_URL + "/",
        "image": BASE_URL + "/img/matiullah-aziz-640.jpg",
        "jobTitle": "Software Engineer" if en else "Разработчик программного обеспечения",
        "description": t["description"],
        "email": "mailto:" + PERSON["email"],
        "telephone": PERSON["phone_href"],
        "address": {"@type": "PostalAddress", "addressLocality": "Moscow", "addressCountry": "RU"},
        "worksFor": {"@type": "Organization", "name": "mati-tech", "url": BASE_URL + "/"},
        "alumniOf": [
            {"@type": "CollegeOrUniversity", "name": "MIREA – Russian Technological University", "url": "https://www.mirea.ru/"},
            {"@type": "CollegeOrUniversity", "name": "RUDN University", "url": "https://www.rudn.ru/"},
            {"@type": "EducationalOrganization", "name": "Samsung IT Academy"},
        ],
        "knowsAbout": ["Python", "FastAPI", "Kotlin", "Ktor", "Android development", "Flutter", "PostgreSQL",
                       "Docker", "REST API", "Machine learning", "ROS2", "Robotics", "Backend development"],
        "knowsLanguage": ["fa-AF", "en", "ru"],
        "sameAs": [PERSON["github"], PERSON["linkedin"], PERSON["x"], PERSON["instagram"]],
    }
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebSite", "@id": BASE_URL + "/#website", "url": BASE_URL + "/", "name": "mati-tech — Matiullah Aziz",
             "inLanguage": ["en", "ru"]},
            {"@type": "ProfilePage", "@id": url + "#page", "url": url, "name": t["title"], "inLanguage": t["lang"],
             "isPartOf": {"@id": BASE_URL + "/#website"}, "mainEntity": {"@id": BASE_URL + "/#person"},
             "dateModified": date.today().isoformat()},
            person,
        ],
    }
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def head(t, title=None, desc=None, noindex=False):
    url = BASE_URL + t["path"]
    title = title or t["title"]
    desc = desc or t["description"]
    alt = "ru_RU" if t["lang"] == "en" else "en_US"
    loc = "en_US" if t["lang"] == "en" else "ru_RU"
    robots = '<meta name="robots" content="noindex">' if noindex else (
        '<meta name="robots" content="index,follow,max-image-preview:large">'
        f'<link rel="canonical" href="{url}">'
        f'<link rel="alternate" hreflang="en" href="{BASE_URL}/">'
        f'<link rel="alternate" hreflang="ru" href="{BASE_URL}/ru/">'
        f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}/">')
    ld = "" if noindex else f'<script type="application/ld+json">{jsonld(t)}</script>'
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Matiullah Aziz">
{robots}
<meta name="theme-color" content="#0b0f19" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#f7f8fb" media="(prefers-color-scheme: light)">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="mati-tech">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE_URL}/img/og-matiullah-aziz.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Matiullah Aziz — Software Engineer">
<meta property="og:locale" content="{loc}"><meta property="og:locale:alternate" content="{alt}">
<meta property="profile:first_name" content="Matiullah"><meta property="profile:last_name" content="Aziz">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@mati_aziz2127">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{BASE_URL}/img/og-matiullah-aziz.jpg">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" as="image" href="/img/matiullah-aziz-640.webp" imagesrcset="/img/matiullah-aziz-320.webp 320w, /img/matiullah-aziz-640.webp 640w" imagesizes="(max-width: 860px) 180px, 360px" fetchpriority="high">
<style>{CSS.strip()}</style>
{ld}
</head>"""


def header(t):
    nav = "".join(f'<a href="#{k}">{e(v)}</a>' for k, v in t["nav"])
    href, label, title = t["switch"]
    home = t["path"]
    hl = "ru" if label == "RU" else "en"
    return f"""<body>
<a class="skip" href="#main">{'Skip to content' if t['lang'] == 'en' else 'К содержимому'}</a>
<header class="top"><div class="wrap bar">
<a class="brand" href="{home}">mati<b>-</b>tech</a>
<nav class="links" aria-label="{'Main' if t['lang'] == 'en' else 'Меню'}">{nav}</nav>
<a class="lang" href="{href}" hreflang="{hl}" lang="{hl}" title="{e(title)}">{label}</a>
</div></header>"""


def hero(t):
    facts = "".join(f'<div class="fact"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in t["facts"])
    return f"""<section class="hero" aria-labelledby="name"><div class="wrap">
<div class="hero-grid">
<div>
<span class="eyebrow">{e(t['eyebrow'])}</span>
<h1 id="name">{e(t['name'])}</h1>
<p class="lead">{e(t['lead'])}</p>
<p class="open">{e(t['open'])}</p>
<div class="ctas">
<a class="btn primary" href="{PERSON['cv']}" download>{icon('download')}{e(t['cta_cv'])}</a>
<a class="btn" href="#contact">{icon('mail')}{e(t['cta_contact'])}</a>
<a class="btn" href="{PERSON['github']}" rel="me noopener" target="_blank">{icon('code')}GitHub</a>
</div>
</div>
<div class="photo"><img src="/img/matiullah-aziz-640.webp" srcset="/img/matiullah-aziz-320.webp 320w, /img/matiullah-aziz-640.webp 640w"
sizes="(max-width: 860px) 180px, 360px" width="640" height="640" alt="{e(t['name'])}" fetchpriority="high"></div>
</div>
<div class="facts">{facts}</div>
</div></section>"""


def about(t):
    ps = "".join(f"<p>{e(p)}</p>" for p in t["about"])
    icons = ["code", "phone2", "globe", "spark"]
    svcs = "".join(
        f'<div class="card svc"><div class="ic">{icon(icons[i], 20)}</div><h3>{e(a)}</h3><p>{e(b)}</p></div>'
        for i, (a, b) in enumerate(t["services"]))
    return f"""<section id="about" class="about"><div class="wrap">
<h2>{e(t['about_h'])}</h2>{ps}
<h2 style="margin-top:40px">{e(t['services_h'])}</h2><p class="sub">{e(t['services_sub'])}</p>
<div class="grid g4">{svcs}</div>
</div></section>"""


def project_card(p, t):
    L = p[t["lang"]]
    status = f'<span class="status">{e(L["status"])}</span>' if L.get("status") else ""
    chips = "".join(f"<li>{e(s)}</li>" for s in p["stack"])
    links = "".join(
        f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t["link"][k])}{icon("arrow", 15)}</a>' for k, u in p["links"])
    links = f'<div class="plinks">{links}</div>' if links else ""
    return (f'<article class="card"><div class="tag">{e(L["tag"])}{status}</div><h3>{e(L["title"])}</h3>'
            f'<p>{e(L["text"])}</p><ul class="chips" aria-label="Stack">{chips}</ul>{links}</article>')


def projects(t):
    feat = "".join(project_card(p, t) for p in PROJECTS if p["featured"])
    more = "".join(project_card(p, t) for p in PROJECTS if not p["featured"])
    return f"""<section id="projects"><div class="wrap">
<h2>{e(t['projects_h'])}</h2><p class="sub">{e(t['projects_sub'])}</p>
<div class="grid g3">{feat}</div>
<div class="more"><h3>{e(t['more_h'])}</h3><div class="grid g2">{more}</div></div>
</div></section>"""


def experience(t):
    items = ""
    for role, org, when, bullets in t["experience"]:
        lis = "".join(f"<li>{e(b)}</li>" for b in bullets)
        items += (f'<li><div class="head"><h3>{e(role)}</h3><span class="when">{e(when)}</span></div>'
                  f'<div class="meta">{e(org)}</div><ul>{lis}</ul></li>')
    return f"""<section id="experience"><div class="wrap">
<h2>{e(t['experience_h'])}</h2><p class="sub"></p><ol class="tl">{items}</ol>
</div></section>"""


def education(t):
    items = ""
    for deg, org, when, note in t["education"]:
        note = f"<p>{e(note)}</p>" if note else ""
        items += (f'<li><div class="head"><h3>{e(deg)}</h3><span class="when">{e(when)}</span></div>'
                  f'<div class="meta">{e(org)}</div>{note}</li>')
    groups = "".join(
        f'<div class="skillgrp"><h3>{e(g)}</h3><ul class="chips" style="margin:0 0 18px">'
        + "".join(f"<li>{e(s)}</li>" for s in items_) + "</ul></div>"
        for g, items_ in SKILLS[t["lang"]])
    langs = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in t["languages"])
    return f"""<section id="education"><div class="wrap two">
<div><h2>{e(t['education_h'])}</h2><p class="sub"></p><ol class="tl">{items}</ol></div>
<div><h2>{e(t['skills_h'])}</h2><p class="sub"></p>{groups}
<h2 style="font-size:24px;margin-top:12px">{e(t['languages_h'])}</h2><ul class="langs">{langs}</ul></div>
</div></section>"""


def certificates(t):
    cards = ""
    for key, tx in CERTS:
        title, sub = tx[t["lang"]]
        cards += (f'<a class="card cert" href="/img/cert-{key}.webp" target="_blank" rel="noopener">'
                  f'<div class="thumb"><img src="/img/cert-{key}-thumb.webp" loading="lazy" decoding="async" width="480" height="360" alt="{e(title)}"></div>'
                  f'<div class="cap"><h3>{e(title)}</h3><p>{e(sub)}</p></div></a>')
    return f"""<section id="certificates"><div class="wrap">
<h2>{e(t['certs_h'])}</h2><p class="sub">{e(t['certs_sub'])}</p>
<div class="grid g4">{cards}</div>
</div></section>"""


def contact(t):
    rows = [
        (f"mailto:{PERSON['email']}", "mail", "Email", PERSON["email"]),
        (f"tel:{PERSON['phone_href']}", "phone", "Phone" if t["lang"] == "en" else "Телефон", PERSON["phone"]),
        (PERSON["linkedin"], "arrow", "LinkedIn", "linkedin.com/in/mati-tech"),
        (PERSON["github"], "code", "GitHub", "github.com/mati-tech"),
        (PERSON["x"], "arrow", "X (Twitter)", "@mati_aziz2127"),
        (PERSON["instagram"], "arrow", "Instagram", "@mati.aziz2"),
    ]
    html = ""
    for href, ic, label, val in rows:
        ext = ' target="_blank" rel="me noopener"' if href.startswith("http") else ""
        html += f'<a class="row" href="{href}"{ext}>{icon(ic, 20)}<span><small>{e(label)}</small>{e(val)}</span></a>'
    return f"""<section id="contact"><div class="wrap"><div class="contact">
<h2>{e(t['contact_h'])}</h2><p class="sub" style="margin:0">{e(t['contact_sub'])}</p>
<p class="meta" style="display:flex;align-items:center;gap:6px;margin-top:10px">{icon('pin', 16)}{e(t['loc'])}</p>
<div class="rows">{html}</div>
<div class="ctas" style="margin-top:22px"><a class="btn primary" href="{PERSON['cv']}" download>{icon('download')}{e(t['cta_cv'])}</a></div>
</div></div></section>"""


def footer(t):
    href, label, title = t["switch"]
    return f"""<footer><div class="wrap"><span>© {date.today().year} {e(t['footer'])}</span>
<a href="{href}">{e(title)}</a></div></footer>
</body>
</html>
"""


def page(t):
    return (head(t) + header(t) + '<main id="main">' + hero(t) + about(t) + projects(t) + experience(t)
            + education(t) + certificates(t) + contact(t) + "</main>" + footer(t))


def notfound(t):
    body = (f'<main id="main"><section class="hero"><div class="wrap"><h1>404</h1><p class="lead">{e(t["notfound_h"])}. '
            f'{e(t["notfound_p"])}</p><a class="btn primary" href="/">{e(t["home"])}</a></div></section></main>')
    return head(t, title="404 — mati-tech", desc=t["notfound_h"], noindex=True) + header(t) + body + footer(t)


def write(rel, text):
    path = os.path.join(PUBLIC, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    today = date.today().isoformat()
    write("index.html", page(T["en"]))
    write("ru/index.html", page(T["ru"]))
    write("404.html", notfound(T["en"]))
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")
    urls = ""
    for path in ("/", "/ru/"):
        urls += (f"<url><loc>{BASE_URL}{path}</loc><lastmod>{today}</lastmod>"
                 f'<xhtml:link rel="alternate" hreflang="en" href="{BASE_URL}/"/>'
                 f'<xhtml:link rel="alternate" hreflang="ru" href="{BASE_URL}/ru/"/>'
                 f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE_URL}/"/></url>\n')
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + urls + "</urlset>\n")
    write("manifest.webmanifest", json.dumps({
        "name": "mati-tech — Matiullah Aziz", "short_name": "mati-tech", "start_url": "/", "display": "standalone",
        "background_color": "#0b0f19", "theme_color": "#0d9488",
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2))
    print("Built:", ", ".join(sorted(os.listdir(PUBLIC))))


if __name__ == "__main__":
    main()
