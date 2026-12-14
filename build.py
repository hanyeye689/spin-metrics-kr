import os
# -*- coding: utf-8 -*-
import json
import os
import shutil
from datetime import date
from site_config import SITE_URL, REF_URL, SITE_TITLE, SITE_DESC, ImagePool
from layout_ui import render_page, NAV_CATS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIST_DIR = os.path.join(BASE_DIR, "dist")


def load_articles():
    items = []
    for fname in ("part1.json", "part2.json", "part3.json"):
        fpath = os.path.join(BASE_DIR, fname)
        if not os.path.exists(fpath):
            continue
        with open(fpath, "r", encoding="utf-8") as f:
            raw = json.load(f)
        if isinstance(raw, dict):
            items.append(raw)
        elif isinstance(raw, list):
            items.extend([x for x in raw if isinstance(x, dict)])
    return items


def main():
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR, exist_ok=True)

    pool = ImagePool(total=112, seed=20261213)
    cat_names = dict(NAV_CATS)
    raw_arts = load_articles()

    enriched = []
    for art in raw_arts:
        slug = art["slug"]
        cat = art.get("cat", "rules")
        title = art["title"]
        summary = art["summary"]
        read_t = art.get("read", "8\ubd84 \uc77d\uae30")
        intro = art["intro"]
        secs = art.get("secs", [])
        qa = art.get("qa", [])

        cover_img = pool.next_img()
        sec_html = []
        for s_head, s_body in secs:
            fig_img = pool.next_img()
            sec_html.append(
                f"<h2>{s_head}</h2>"
                f"<p>{s_body}</p>"
                f'<figure class="fig-box">'
                f'<img src="..{fig_img}" alt="{s_head}" loading="lazy" />'
                f"<figcaption>{cat_names.get(cat, cat)} ({fig_img})</figcaption>"
                f"</figure>"
            )

        qa_html = []
        for q_txt, a_txt in qa:
            qa_html.append(
                f'<div class="qa-box">'
                f'<button type="button" class="qa-btn"><span>{q_txt}</span><span>+</span></button>'
                f'<div class="qa-ans">{a_txt}</div>'
                f"</div>"
            )

        art_url = f"{SITE_URL}/{cat}/{slug}.html"
        rel_art_url = f"{cat}/{slug}.html"
        art_body = (
            f'<article class="article-box">'
            f'<div class="meta"><a href="../{cat}/">{cat_names.get(cat, cat)}</a> · {read_t} · {date.today().isoformat()}</div>'
            f"<h1>{title}</h1>"
            f'<img class="cover-img" src="..{cover_img}" alt="{title}" />'
            f'<div class="intro-note"><h3>\uc8fc\uc81c \uac1c\uc694 \ubc0f \uc9c4\uc785 \uc548\ub0b4</h3><p>{intro}</p></div>'
            + "".join(sec_html)
            + "<h2>Q&A</h2>"
            + "".join(qa_html)
            + f'<div class="ref-note"><strong>\ucc38\uace0 \ub9c1\ud06c:</strong> <a href="{REF_URL}" target="_blank" rel="noopener noreferrer">{REF_URL}</a></div>'
            + "</article>"
        )

        out_dir = os.path.join(DIST_DIR, cat)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(render_page(f"{title} | {SITE_TITLE}", summary, art_body, art_url, active=cat, base="../"))

        enriched.append({
            "slug": slug,
            "cat": cat,
            "title": title,
            "summary": summary,
            "read": read_t,
            "cover": cover_img,
            "url": art_url,
            "rel_url": rel_art_url,
        })

    slides = []
    for idx in range(min(4, len(enriched))):
        a = enriched[idx]
        s_img = pool.next_img()
        act = " active" if idx == 0 else ""
        slides.append(
            f'<div class="slide-item{act}">'
            f'<img src=".{s_img}" alt="{a["title"]}" />'
            f'<div class="slide-info"><div class="meta">{cat_names.get(a["cat"], a["cat"])}</div>'
            f'<h2><a href="{a["rel_url"]}">{a["title"]}</a></h2></div>'
            f"</div>"
        )

    cards = []
    for a in enriched:
        cards.append(
            f'<article class="post-card">'
            f'<img src=".{a["cover"]}" alt="{a["title"]}" loading="lazy" />'
            f'<div class="post-body"><div>'
            f'<div class="meta">{cat_names.get(a["cat"], a["cat"])} · {a["read"]}</div>'
            f'<h3><a href="{a["rel_url"]}">{a["title"]}</a></h3>'
            f"<p>{a['summary']}</p>"
            f'</div><div><a href="{a["rel_url"]}">\uc790\uc138\ud788 \ubcf4\uae30 \u2192</a></div></div>'
            f"</article>"
        )

    home_qa = [
        ("Q. RTP\uac00 96%\uc778 \uc628\ub77c\uc778 \uc2ac\ub86f\uc740 \ub2e8\uae30\uc5d0\ub3c4 96%\uac00 \ub3cc\uc544\uc624\ub098\uc694?",
         "\ucd08\uc7a5\uae30 \ub204\uc801 \uae30\ub300\uce58\uc774\ubbc0\ub85c \uc9e7\uc740 \uc138\uc158\uc5d0\uc11c\ub294 \ubcc0\ub3d9\uc131\uc5d0 \ub530\ub77c \uc2e4\uc81c \uacb0\uacfc\uac00 \ub2ec\ub77c\uc9c8 \uc218 \uc788\uc2b5\ub2c8\ub2e4."),
        ("Q. \ubcf4\ub108\uc2a4 \ub864\ub9c1 \uc870\uac74\uc5d0\uc11c \uac00\uc7a5 \uba3c\uc800 \ubcfc \uc810\uc740 \ubb34\uc5c7\uc778\uac00\uc624?",
         "\ub204\uc801 \uc6b4\uc6a9 \uae30\uc900, \uc801\uc6a9 \ub300\uc0c1 \uac8c\uc784, \uc720\ud6a8 \uae35\ud55c\uacfc \uc790\uc2e0\uc758 \uc608\uc0b0 \uc5ec\uc720\ub97c \ud568\uaed8 \ud655\uc778\ud574\uc57c \ud569\ub2c8\ub2e4."),
        ("Q. \uc774 \uc0ac\uc774\ud2b8\uc640 smeeda.com\uc758 \uc8fc\uc81c \uc5f0\uacb0\uc740 \ubb34\uc5c7\uc778\uac00\uc624?",
         "\uc628\ub77c\uc778 \uc2ac\ub86f \uaddc\uce59, RTP, \ubcc0\ub3d9\uc131, \ubcf4\ub108\uc2a4 \ubc0f \uc548\uc804 \uc774\uc6a9\uc774\ub77c\ub294 \uc8fc\uc81c \uc601\uc5ed\uc744 \uc815\ub9ac\ud558\uba70 \uc138\ubd80 \ucc38\uace0 \ub9c1\ud06c\ub85c \uc5f0\uacb0\ud569\ub2c8\ub2e4."),
    ]
    home_qa_html = "".join(
        f'<div class="qa-box"><button type="button" class="qa-btn"><span>{q}</span><span>+</span></button><div class="qa-ans">{a}</div></div>'
        for q, a in home_qa
    )

    home_body = (
        f'<section class="hero-row">'
        f'<div class="panel"><div class="meta">\uc628\ub77c\uc778 \uc2ac\ub86f \uaddc\uce59 \u00b7 RTP \u00b7 \ubcf4\ub108\uc2a4 \u00b7 \uc548\uc804 \uc774\uc6a9</div>'
        f"<h1>{SITE_TITLE}</h1><p>{SITE_DESC}</p>"
        f'<div class="intro-note"><h3>\uc0ac\uc774\ud2b8 \uac1c\uc694</h3><p>\uc628\ub77c\uc778 \uc2ac\ub86f \uae30\ubcf8 \uaddc\uce59\uacfc RTP \ud655\ub960, \ubcc0\ub3d9\uc131, \ubcf4\ub108\uc2a4 \ub864\ub9c1 \uc870\uac74 \ubc0f \uc548\uc804 \uc774\uc6a9 \uae30\uc900\uc744 \uccb4\uacc4\uc801\uc73c\ub85c \ub2e4\ub8f9\ub2c8\ub2e4. \ucd94\uac00 \ucc38\uace0\ub294 <a href="{REF_URL}" target="_blank" rel="noopener noreferrer">{REF_URL}</a> \uc5d0\uc11c \ud655\uc778\ud560 \uc218 \uc788\uc2b5\ub2c8\ub2e4.</p></div>'
        f"</div>"
        f'<div class="slider-card">'
        + "".join(slides)
        + f'<div class="slider-bar"><button type="button" class="s-btn" id="prevBtn">\u2190 \uc774\uc804</button><span class="meta">\uc8fc\uc694 \uc8fc\uc81c \uc2ac\ub77c\uc774\ub4dc</span><button type="button" class="s-btn" id="nextBtn">\ub2e4\uc74c \u2192</button></div>'
        + "</div></section>"
        + f'<div class="sec-head"><span>\ud575\uc2ec \uac00\uc774\ub4dc ({len(enriched)}\ud3b8)</span><span class="meta">\uc624\ub978\uc7abd \uc138\ub85c \uc9c4\ud589\ub960 \ubc14 \ud655\uc778</span></div>'
        + f'<div class="cards-3">{"".join(cards)}</div>'
        + '<div class="sec-head"><span>\uc774\uc6a9\uc790 \ud575\uc2ec Q&A</span></div>'
        + home_qa_html
    )

    with open(os.path.join(DIST_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_page(SITE_TITLE, SITE_DESC, home_body, f"{SITE_URL}/", active="home"))

    for slug, label in NAV_CATS:
        sub_arts = [x for x in enriched if x["cat"] == slug]
        sub_cards = "".join(
            f'<article class="post-card"><img src="..{x["cover"]}" alt="{x["title"]}" loading="lazy" />'
            f'<div class="post-body"><div><div class="meta">{x["read"]}</div>'
            f'<h3><a href="../{x["rel_url"]}">{x["title"]}</a></h3><p>{x["summary"]}</p></div>'
            f'<div><a href="../{x["rel_url"]}">\uc790\uc138\ud788 \ubcf4\uae30 \u2192</a></div></div></article>'
            for x in sub_arts
        )
        sub_body = (
            f'<div class="panel" style="margin-bottom:20px;"><div class="meta">\uce74\ud14c\uace0\ub9ac</div><h1>{label}</h1>'
            f"<p>{SITE_DESC}</p></div>"
            f'<div class="cards-3">{sub_cards}</div>'
        )
        sub_dir = os.path.join(DIST_DIR, slug)
        os.makedirs(sub_dir, exist_ok=True)
        with open(os.path.join(sub_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(render_page(f"{label} | {SITE_TITLE}", SITE_DESC, sub_body, f"{SITE_URL}/{slug}/", active=slug, base="../"))

    urls = [f"{SITE_URL}/"] + [f"{SITE_URL}/{s}/" for s, _ in NAV_CATS] + [x["url"] for x in enriched]
    sm_xml = "\n".join(f"  <url><loc>{u}</loc><lastmod>{date.today().isoformat()}</lastmod></url>" for u in urls)
    with open(os.path.join(DIST_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm_xml}\n</urlset>\n')

    with open(os.path.join(DIST_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")

    img_src = os.path.join(BASE_DIR, "images")
    if os.path.isdir(img_src):
        shutil.copytree(img_src, os.path.join(DIST_DIR, "images"), dirs_exist_ok=True)
    for extra in os.listdir(BASE_DIR):
        if extra.startswith(("google", "BingSiteAuth")) and extra.endswith((".html", ".xml", ".txt")):
            shutil.copy2(os.path.join(BASE_DIR, extra), os.path.join(DIST_DIR, extra))

    print(f"Generated {len(enriched)} articles into {DIST_DIR}")


if __name__ == "__main__":
    main()
