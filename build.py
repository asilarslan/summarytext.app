#!/usr/bin/env python3
"""Static site generator for summarytext.app (GitHub Pages).

    python3 build.py         # build all pages from content/
    python3 build.py --ping  # after deploying: tell IndexNow (Bing, Yandex, ...) about all URLs

App: Text Summary — App Store id6737719503 (iPhone + iPad, iOS 17.5+). iOS only.
content/app.json holds App Store data (iTunes lookup API). Ratings are only shown with >= MIN_RATINGS reviews.
content/home_<lang>.py = UI strings + tools, content/pages_<lang>.py = what to summarize (k1) / who it's for (k2) / guides (k3).
Privacy policy and support pages live on Google Sites (linked from the App Store) and are linked, not generated.
"""
import datetime
import hashlib
import html
import importlib
import json
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

SITE = "https://summarytext.app"
APP_ID = "6737719503"
APP_NAME = "Text Summary"
BRAND = "Text Summary"
MIN_RATINGS = 10
INDEXNOW_KEY = "14347222bb199472cef75b03020b57e0"
PRIVACY = "https://sites.google.com/view/text-summary-privacy-policy"
SUPPORT = "https://sites.google.com/view/text-summary"
TODAY = datetime.date.today().isoformat()
LANGS = ["en", "de", "es", "fr", "tr", "pt", "it", "ja"]
esc = html.escape

UI_LANG = {"en": "Language", "de": "Sprache", "es": "Idioma", "fr": "Langue", "tr": "Dil", "pt": "Idioma", "it": "Lingua", "ja": "言語"}


def mod(name, attr):
    try:
        return getattr(importlib.import_module(f"content.{name}"), attr)
    except ModuleNotFoundError:
        return None
    except SyntaxError as e:  # a language file still being written
        print(f"skip content.{name}: {e}", file=sys.stderr)
        return None


LANGS = [l for l in LANGS if mod(f"home_{l}", "HOME") and mod(f"pages_{l}", "PAGES") and (l == "en" or len(mod(f"pages_{l}", "PAGES")) == len(mod("pages_en", "PAGES")))]
HOME = {l: mod(f"home_{l}", "HOME") for l in LANGS}
PAGES = {l: mod(f"pages_{l}", "PAGES") for l in LANGS}
BY = {l: {p["key"]: p for p in PAGES[l]} for l in LANGS}
KINDS = ("k1", "k2", "k3")


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def version(path):
    return hashlib.sha1(read(path).encode()).hexdigest()[:8]


def store_url(campaign):
    return f"https://apps.apple.com/app/apple-store/id{APP_ID}?ct={campaign}&mt=8"


def badges(lang, campaign, h=54):
    return (f'<div class="badges"><a class="badge" href="{store_url(campaign)}" rel="noopener">'
            f'<img src="/assets/img/app-store-{HOME[lang]["badge"]}.svg" alt="Download on the App Store" height="{h}" style="height:{h}px;width:auto"></a></div>')


def app_link(campaign, cls, inner, lang="en"):
    return f'<a class="{cls}" href="{store_url(campaign)}" rel="noopener">{inner}</a>'


def home_path(lang):
    return "/" if lang == "en" else f"/{lang}/"


def hub(lang, kind):
    return HOME[lang]["hubs"][kind]


def slug(path):
    return path.strip("/").replace("/", "-") or "home"


def qr(text, cls="qr", size=84):
    return (f'<div class="{cls}"><img src="/assets/img/qr.svg" alt="QR code" width="{size}" height="{size}" '
            f'loading="lazy"><span>{esc(text)}</span></div>')


def pg(lang, key):
    return BY[lang].get(key) or BY["en"][key]


def device(src, alt, extra=""):
    """Real app screenshot inside a CSS iPhone 15/16 Pro frame (titanium edge, side buttons, glass glare)."""
    return (f'<div class="device"><img src="/assets/img/{src}.webp" alt="{esc(alt)}" width="643" height="1393" {extra or 'loading="lazy"'}>'
            '<span class="glare"></span><span class="btn-side act"></span><span class="btn-side vu"></span>'
            '<span class="btn-side vd"></span><span class="btn-side pw"></span></div>')


def ucards(lang, keys):
    out = []
    for k in keys:
        p = pg(lang, k)
        out.append(f'<a href="{p["path"]}"><span class="emo" aria-hidden="true">{p.get("emoji", "📝")}</span>'
                   f'<span>{esc(p["h1"])}<span>{esc(p["desc"][:80].rsplit(" ", 1)[0])}…</span></span></a>')
    return f'<div class="ucards">{"".join(out)}</div>'


def of_kind(lang, kind):
    return [p["key"] for p in PAGES[lang] if p["kind"] == kind]


def header(lang, alts):
    n = HOME[lang]["nav"]
    opts = "".join(f'<option value="{alts.get(l, home_path(l))}"{" selected" if l == lang else ""}>{HOME[l]["name"]}</option>'
                   for l in LANGS)
    return f"""<header class="top"><div class="wrap">
<a class="brand" href="{home_path(lang)}"><img src="/assets/img/icon-64.png" alt="" width="32" height="32">{BRAND}</a>
<nav><a class="hide-sm" href="{hub(lang, 'k1')}">{n['k1']}</a>
<a class="hide-sm" href="{hub(lang, 'k2')}">{n['k2']}</a>
<a class="hide-sm" href="{hub(lang, 'k3')}">{n['k3']}</a>
<a class="hide-sm" href="{hub(lang, 't1')}">{n['t1']}</a>
<select class="lang" aria-label="{UI_LANG[lang]}">{opts}</select>
{app_link('web-nav-' + lang, 'get', n['get'], lang)}
</nav></div></header>"""


def footer(lang):
    t = HOME[lang]
    li = lambda keys: "".join(f'<li><a href="{pg(lang, k)["path"]}">{esc(pg(lang, k)["h1"])}</a></li>' for k in keys)
    langs = "".join(f'<li><a href="{home_path(l)}" hreflang="{l}">{HOME[l]["name"]}</a></li>' for l in LANGS)
    return f"""<footer><div class="wrap cols">
<div><div class="h">{t['footer_app']}</div><ul>
<li><a href="{store_url('web-footer-' + lang)}" rel="noopener">App Store</a></li>
<li><a href="{hub(lang, 't1')}">{esc(t['t1']['h1'])}</a></li>
<li><a href="{hub(lang, 't2')}">{esc(t['t2']['h1'])}</a></li></ul>
<div class="h" style="margin-top:14px">{UI_LANG[lang]}</div><ul>{langs}</ul></div>
<div><div class="h">{t['footer_k1']}</div><ul>{li(of_kind(lang, 'k1'))}</ul></div>
<div><div class="h">{t['footer_more']}</div><ul>{li(of_kind(lang, 'k2') + of_kind(lang, 'k3'))}</ul></div>
<div><div class="h">{t['footer_legal']}</div><ul>
<li><a href="{PRIVACY}" rel="noopener">{t['privacy']}</a></li>
<li><a href="{SUPPORT}" rel="noopener">{t['support']}</a></li>
<li><a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">Terms of Use (EULA)</a></li></ul>
<p style="margin-top:12px">© {datetime.date.today().year} {t['copyright']}</p>
<p style="margin-top:8px;max-width:260px;font-size:.82rem">{esc(t['disclaimer'])}</p></div>
</div></footer>"""


def sticky(lang, where):
    return f'<div class="sticky-cta">{app_link("web-sticky-" + where, "btn btn-primary", esc(HOME[lang]["sticky"]), lang)}</div>'


def cta_band(lang, where, extra=""):
    t = HOME[lang]
    return f"""<section><div class="wrap"><div class="cta-band">
<h2>{esc(t['cta_h2'])}</h2><p>{esc(t['cta_p'])}</p>
<div class="ctas">{badges(lang, 'web-bottom-' + where)}{extra}</div>
</div></div></section>"""


def faq_html(title, rows):
    body = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in rows)
    return f'<h2>{esc(title)}</h2><div class="faq">{body}</div>'


def faq_ld(rows):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in rows]}


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")}</script>'


def page(lang, title, desc, path, body, *, alternates=None, jsonld=(), preload="", scripts=(), og_type="website",
         robots="index, follow, max-image-preview:large", image=None):
    t = HOME[lang]
    url = SITE + path
    alt = ""
    if alternates and len(alternates) > 1:
        alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in alternates.items())
        if "en" in alternates:
            alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alternates["en"]}">'
    js = "".join(f'<script src="/assets/{s}?v={version("assets/" + s)}" defer></script>' for s in ("site.js", *scripts))
    img = image or f"{SITE}/assets/img/og.jpg"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{alt}
<meta name="robots" content="{robots}">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:locale" content="{t['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img}">
<link rel="icon" href="/assets/img/icon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<link rel="manifest" href="/manifest.json">
{preload}
<style>{read('assets/site.css')}</style>
{''.join(ld(j) for j in jsonld)}
</head>
<body>
{body}
{js}
</body>
</html>
"""


def crumbs(lang, trail):
    t = HOME[lang]
    parts = [f'<a href="{home_path(lang)}">{t["home"]}</a>'] + [f'<a href="{p}">{esc(n)}</a>' if p else esc(n) for n, p in trail]
    items = [{"@type": "ListItem", "position": 1, "name": t["home"], "item": SITE + home_path(lang)}]
    items += [{"@type": "ListItem", "position": i, "name": n, **({"item": SITE + p} if p else {})}
              for i, (n, p) in enumerate(trail, 2)]
    return (f'<nav class="crumbs">{" › ".join(parts)}</nav>',
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})


def article_ld(lang, title, desc, path, image=None):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
            "inLanguage": lang, "dateModified": TODAY, "mainEntityOfPage": SITE + path,
            "image": image or f"{SITE}/assets/img/og.jpg",
            "author": {"@type": "Organization", "name": BRAND, "url": SITE + "/"},
            "publisher": {"@type": "Organization", "name": BRAND,
                          "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/img/icon-512.png"}}}


def app_ld(app, lang):
    d = {"@context": "https://schema.org", "@type": "MobileApplication", "name": APP_NAME,
         "operatingSystem": f"iOS {app['min_os']} or later", "applicationCategory": "ProductivityApplication",
         "url": SITE + home_path(lang), "downloadUrl": f"https://apps.apple.com/app/id{APP_ID}",
         "image": f"{SITE}/assets/img/icon-512.png",
         "screenshot": [f"{SITE}/assets/img/screen-{i}.webp" for i in (6, 2, 3)],
         "softwareVersion": app["version"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    if app["count"] >= MIN_RATINGS:
        d["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": str(app["rating"]),
                                "ratingCount": str(app["count"]), "bestRating": "5", "worstRating": "1"}
    return d


def build_home(lang, app):
    t = HOME[lang]
    steps = "".join(f'<div class="card"><div class="num">{i}</div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>'
                    for i, (a, b) in enumerate(t["steps"], 1))
    feats = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in t["features"])
    shots = "".join(f'<figure>{device(f"screen-{i}", t["shots_alt"][n])}'
                    f'<figcaption>{esc(name)}</figcaption></figure>' for n, (i, name) in enumerate(t["ex"]))
    alts = {l: home_path(l) for l in LANGS}
    guides = [p for p in PAGES[lang] if p["kind"] == "k3"]
    body = f"""{header(lang, alts)}
<main>
<section class="hero" data-hero><div class="wrap">
<div>
<span class="eyebrow">📝 {esc(t['eyebrow'])}</span>
<h1>{esc(t['h1'])}</h1>
<p class="sub">{esc(t['sub'])}</p>
<div class="ctas">{badges(lang, 'web-hero-' + lang)}</div>
<div class="ctas" style="margin-top:14px"><a class="btn btn-ghost" href="{hub(lang, 't1')}">{esc(t['t1_btn'])}</a></div>
<p class="compat">{esc(t['compat'])}</p>
{qr(t['qr'])}
</div>
<div class="media"><div class="ts-hero">
{device("screen-6", t['shots_alt'][0], 'fetchpriority="high"')}
{device("screen-3", t['shots_alt'][2], 'fetchpriority="high"')}
</div></div>
</div></section>

<section class="alt"><div class="wrap">
<h2>{esc(t['ex_h2'])}</h2><p class="lead">{esc(t['ex_lead'])}</p>
<div class="ex-shots three">{shots}</div>
<p class="center" style="font-size:.85rem;color:var(--muted);margin-top:14px">{esc(t['example'])}</p>
<div class="ctas" style="justify-content:center">{app_link('web-ex-' + lang, 'btn btn-primary', esc(t['sticky']), lang)}</div>
</div></section>

<section><div class="wrap">
<h2>{esc(t['k1_h2'])}</h2><p class="lead">{esc(t['k1_lead'])}</p>
{ucards(lang, of_kind(lang, 'k1'))}
</div></section>

<section class="alt"><div class="wrap">
<h2>{esc(t['k2_h2'])}</h2><p class="lead">{esc(t['k2_lead'])}</p>
{ucards(lang, of_kind(lang, 'k2'))}
</div></section>

<section><div class="wrap">
<h2>{esc(t['tools_h2'])}</h2>
<div class="grid2" style="margin-top:20px">
<div class="quiz-band"><div><h2>{esc(t['t1_h2'])}</h2><p>{esc(t['t1_p'])}</p></div><a class="btn btn-primary" href="{hub(lang, 't1')}">{esc(t['t1_btn'])}</a></div>
<div class="quiz-band b2"><div><h2>{esc(t['t2_h2'])}</h2><p>{esc(t['t2_p'])}</p></div><a class="btn btn-primary" href="{hub(lang, 't2')}">{esc(t['t2_btn'])}</a></div>
</div></div></section>

<section class="alt"><div class="wrap">
<h2>{esc(t['k3_h2'])}</h2>
<div class="brands" style="margin-top:20px">{''.join(f'<a href="{p["path"]}">{esc(p["h1"])}<span>{esc(p["desc"][:90].rsplit(" ", 1)[0])}…</span></a>' for p in guides)}</div>
</div></section>

<section id="how"><div class="wrap">
<h2>{esc(t['how_h2'])}</h2>
<div class="grid3" style="margin-top:24px">{steps}</div>
<h2 style="margin-top:56px">{esc(t['features_h2'])}</h2>
<div class="grid3" style="margin-top:24px">{feats}</div>
</div></section>
<section id="faq" class="alt"><div class="wrap narrow">{faq_html(t['faq_h2'], t['faq'])}</div></section>
{cta_band(lang, lang)}
</main>
{footer(lang)}
{sticky(lang, lang)}"""
    jsonld = [app_ld(app, lang), faq_ld(t["faq"]),
              {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND,
               "url": SITE + home_path(lang), "inLanguage": lang}]
    write("index.html" if lang == "en" else f"{lang}/index.html",
          page(lang, t["title"], t["desc"], home_path(lang), body, alternates=alts, jsonld=jsonld,
               preload='<link rel="preload" as="image" href="/assets/img/screen-6.webp" fetchpriority="high">'))


def article_page(lang, *, path, title, desc, h1, intro, top, body_html, faq, alts, trail, related_html="",
                 related_title="", scripts=(), extra_ld=(), kind="article", hero_img=None):
    t = HOME[lang]
    where = slug(path)
    cr, cr_ld = crumbs(lang, trail + [(h1, None)])
    inline = (f'<div class="inline-cta"><p>{esc(t["inline_cta"])}</p>'
              f'{app_link("web-inline-" + where, "btn btn-primary", esc(t["sticky"]), lang)}</div>')
    hero = f'<div class="art-emo" aria-hidden="true">{hero_img}</div>' if hero_img else ""
    updated = f'<p style="font-size:.85rem;color:var(--muted);margin-top:10px">{t["updated"]}: {TODAY}</p>' if kind == "article" else ""
    rel = (f'<section class="alt"><div class="wrap"><h2>{esc(related_title or t["related"])}</h2>'
           f'<div style="margin-top:20px">{related_html}</div></div></section>') if related_html else ""
    body = f"""{header(lang, alts)}
<main>
<section class="article" data-hero><div class="wrap narrow{' with-hero' if hero else ''}">
<div>{cr}
<h1>{esc(h1)}</h1>
<p class="intro">{esc(intro)}</p>
{updated}</div>{hero}
</div></section>
{top}
<section style="padding-top:24px"><div class="wrap narrow prose">
{body_html}
{inline}
<p class="note-box">{esc(t['disclaimer'])}</p>
<div id="faq">{faq_html(t['faq_h2'], faq) if faq else ''}</div>
</div></section>
{rel}
{cta_band(lang, where, f'<a class="btn btn-ghost" href="{home_path(lang)}">{esc(t["back"])}</a>')}
</main>
{footer(lang)}
{sticky(lang, where)}"""
    img = None
    jsonld = [cr_ld, *extra_ld]
    if faq:
        jsonld.append(faq_ld(faq))
    if kind == "article":
        jsonld.append(article_ld(lang, title, desc, path, img))
    write(path.strip("/") + "/index.html",
          page(lang, title, desc, path, body, alternates=alts, jsonld=jsonld, scripts=scripts, image=img,
               og_type="article" if kind == "article" else "website"))


def build_page(p):
    lang, t, key = p["lang"], HOME[p["lang"]], p["key"]
    alts = {l: BY[l][key]["path"] for l in LANGS if key in BY[l]}
    top = ""
    rel = ucards(lang, [k for k in p["related"] if k in BY["en"]])
    article_page(lang, path=p["path"], title=p["title"], desc=p["desc"], h1=p["h1"], intro=p["intro"], top=top,
                 body_html=p["body"], faq=p["faq"], alts=alts, trail=[(t["nav"][p["kind"]], hub(lang, p["kind"]))],
                 related_html=rel, hero_img=p.get("emoji"))


def tool_ld(lang, name, path):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "url": SITE + path,
            "applicationCategory": "ProductivityApplication", "operatingSystem": "Any (web browser)", "isAccessibleForFree": True,
            "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}


def upsell(lang, where):
    t = HOME[lang]
    return (f'<div class="upsell"><strong>{esc(t["inline_cta"])}</strong>'
            f'{app_link("web-" + where + "-" + lang, "btn btn-primary", esc(t["sticky"]), lang)}{qr(t["qr"], "qr-mini", 72)}</div>')


def build_t1(lang):
    """Free extractive summarizer (assets/tools.js): scores sentences by keyword frequency, keeps the best in order."""
    t = HOME[lang]
    c = t["t1"]
    data = {k: c[k] for k in ("sample", "result", "keywords", "stats", "empty", "copy", "copied")}
    top = f"""<section class="alt" style="padding:32px 0"><div class="wrap narrow"><div class="tool summ" data-tool data-summ>
<script type="application/json" class="summ-data">{json.dumps(data, ensure_ascii=False)}</script>
<textarea aria-label="{esc(c['placeholder'])}" placeholder="{esc(c['placeholder'])}"></textarea>
<div class="summ-row"><span style="font-weight:600;font-size:.92rem">{esc(c['length'])}</span>
<div class="seg2"><button type="button" data-len="0.2" aria-pressed="false">{esc(c['short'])}</button><button type="button" data-len="0.35" aria-pressed="true">{esc(c['medium'])}</button><button type="button" data-len="0.5" aria-pressed="false">{esc(c['long'])}</button></div></div>
<div class="ctas" style="margin-top:14px"><button type="button" class="btn btn-primary" data-go>{esc(c['btn'])}</button>
<button type="button" class="btn btn-ghost" data-sample>{esc(c['sample_btn'])}</button>
<button type="button" class="btn btn-ghost" data-clear>{esc(c['clear'])}</button></div>
<div class="result summ-out" data-out aria-live="polite" hidden></div>
<p style="font-size:.85rem;color:var(--muted);margin-top:10px">{esc(c['note'])}</p>
{upsell(lang, 't1')}
</div></div></section>"""
    article_page(lang, path=hub(lang, "t1"), title=c["title"], desc=c["desc"], h1=c["h1"], intro=c["intro"], top=top,
                 body_html=c["body"], faq=c["faq"], alts={l: hub(l, "t1") for l in LANGS}, trail=[],
                 related_html=ucards(lang, of_kind(lang, "k1")), related_title=t["k1_h2"],
                 scripts=("tools.js",), extra_ld=[tool_ld(lang, c["h1"], hub(lang, "t1"))], kind="tool")


def build_t2(lang):
    """Word & character counter with reading/speaking time (assets/tools.js)."""
    t = HOME[lang]
    c = t["t2"]
    data = {"minutes": c["minutes"], "seconds": c["seconds"]}
    cells = "".join(f'<div><b data-v="{k}">0</b><span>{esc(c[lbl])}</span></div>' for k, lbl in
                    (("words", "words"), ("chars", "chars"), ("ns", "chars_ns"), ("sent", "sentences"),
                     ("para", "paragraphs"), ("read", "reading"), ("speak", "speaking")))
    top = f"""<section class="alt" style="padding:32px 0"><div class="wrap narrow"><div class="tool summ" data-tool data-count>
<script type="application/json" class="count-data">{json.dumps(data, ensure_ascii=False)}</script>
<textarea aria-label="{esc(c['placeholder'])}" placeholder="{esc(c['placeholder'])}"></textarea>
<div class="stats-grid">{cells}</div>
<p style="font-size:.85rem;color:var(--muted);margin-top:10px">{esc(c['note'])}</p>
{upsell(lang, 't2')}
</div></div></section>"""
    article_page(lang, path=hub(lang, "t2"), title=c["title"], desc=c["desc"], h1=c["h1"], intro=c["intro"], top=top,
                 body_html=c["body"], faq=c["faq"], alts={l: hub(l, "t2") for l in LANGS}, trail=[],
                 related_html=ucards(lang, of_kind(lang, "k3")), related_title=t["k3_h2"],
                 scripts=("tools.js",), extra_ld=[tool_ld(lang, c["h1"], hub(lang, "t2"))], kind="tool")


def build_hub(lang, kind):
    t = HOME[lang]
    title, desc, h1, intro = t["hub"][kind]
    path = hub(lang, kind)
    keys = of_kind(lang, kind)
    alts = {l: hub(l, kind) for l in LANGS}
    cr, cr_ld = crumbs(lang, [(h1, None)])
    body = f"""{header(lang, alts)}
<main>
<section class="article" data-hero><div class="wrap">
{cr}
<h1>{esc(h1)}</h1><p class="intro">{esc(intro)}</p>
<div style="margin-top:28px;display:grid;gap:20px">{ucards(lang, keys)}</div>
</div></section>
{cta_band(lang, slug(path))}
</main>
{footer(lang)}
{sticky(lang, slug(path))}"""
    il = {"@context": "https://schema.org", "@type": "ItemList",
          "itemListElement": [{"@type": "ListItem", "position": n, "url": SITE + pg(lang, k)["path"], "name": pg(lang, k)["h1"]}
                              for n, k in enumerate(keys, 1)]}
    write(path.strip("/") + "/index.html", page(lang, title, desc, path, body, alternates=alts, jsonld=[cr_ld, il]))


def build_get():
    ios = store_url("web-qr")
    write("get/index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Get {BRAND}</title><meta name="robots" content="noindex">
<script>location.replace({json.dumps(ios)});</script>
</head><body style="font-family:-apple-system,sans-serif;text-align:center;padding:40px">
<p><a href="{esc(ios)}">{BRAND} on the App Store</a></p></body></html>
""")


def build_404():
    t = HOME["en"]
    h, p = t["not_found"]
    body = f"""{header('en', {})}
<main><section class="article"><div class="wrap narrow">
<h1>{esc(h)}</h1>
<p class="intro">{esc(p)}</p>
<div class="ctas"><a class="btn btn-primary" href="{hub('en', 't1')}">{esc(t['t1']['h1'])}</a><a class="btn btn-ghost" href="{hub('en', 'k3')}">{esc(t['nav']['k3'])}</a></div>
</div></section></main>
{footer('en')}"""
    write("404.html", page("en", f"{h} | {BRAND}", p, "/404.html", body, robots="noindex"))


def all_urls():
    e = [(home_path(l), "1.0" if l == "en" else "0.9", {x: home_path(x) for x in LANGS}) for l in LANGS]
    for kind, prio in (("t1", "0.9"), ("t2", "0.8"), ("k1", "0.8"), ("k2", "0.7"), ("k3", "0.7")):
        e += [(hub(l, kind), prio, {x: hub(x, kind) for x in LANGS}) for l in LANGS]
    for l in LANGS:
        for p in PAGES[l]:
            e.append((p["path"], "0.8", {x: BY[x][p["key"]]["path"] for x in LANGS if p["key"] in BY[x]}))
    return e


def build_meta():
    rows = []
    for path, prio, alts in all_urls():
        x = ""
        if len(alts) > 1:
            x = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{p}"/>' for l, p in alts.items())
            if "en" in alts:
                x += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{alts["en"]}"/>'
        rows.append(f"  <url>\n    <loc>{SITE}{path}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{prio}</priority>{x}\n  </url>")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(rows) + "\n</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    write("manifest.json", json.dumps({
        "name": BRAND, "short_name": BRAND,
        "description": "Summarize long text into a short summary, highlight and keywords, plus a free online summarizer and word counter.",
        "start_url": "/", "display": "browser", "background_color": "#ffffff", "theme_color": "#ffffff",
        "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}],
        "related_applications": [{"platform": "itunes", "url": f"https://apps.apple.com/app/id{APP_ID}"}],
    }, indent=2) + "\n")


def ping_indexnow():
    body = json.dumps({"host": urllib.parse.urlparse(SITE).netloc, "key": INDEXNOW_KEY,
                       "keyLocation": f"{SITE}/{INDEXNOW_KEY}.txt",
                       "urlList": [SITE + p for p, _, _ in all_urls()]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    print("IndexNow:", urllib.request.urlopen(req, timeout=20).status)


def main():
    if "--ping" in sys.argv:
        return ping_indexnow()
    with open(os.path.join(ROOT, "content", "app.json")) as f:
        app = json.load(f)
    for lang in LANGS:
        build_home(lang, app)
        build_t1(lang)
        build_t2(lang)
        for kind in KINDS:
            build_hub(lang, kind)
        for p in PAGES[lang]:
            build_page(p)
    build_get()
    build_404()
    build_meta()
    print(f"Built {len(LANGS)} languages ({', '.join(LANGS)}) · {sum(len(v) for v in PAGES.values())} content pages · {len(all_urls())} URLs")


if __name__ == "__main__":
    main()
