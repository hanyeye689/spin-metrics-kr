from site_config import SITE_URL, REF_URL, SITE_TITLE, KEYWORDS, SITE_DESC

NAV_CATS = [
    ("rules", "\uc2ac\ub86f \uaddc\uce59 \u00b7 \uad6c\uc870"),
    ("rtp", "RTP \u00b7 \ubcc0\ub3d9\uc131"),
    ("bonus", "\ubcf4\ub108\uc2a4 \u00b7 \ub864\ub9c1"),
    ("safety", "\uc548\uc804 \uc774\uc6a9 \u00b7 \uc790\uae08\uad00\ub9ac"),
]

def render_page(title, desc, body_html, canonical, active="home"):
    _ui_v0 = ' class="active"' if active == "home" else "" 
    links = [f'<a href="{SITE_URL}/"{_ui_v0}>\uc804\uccb4 \uac00\uc774\ub4dc</a>']
    for slug, label in NAV_CATS:
        cls = ' class="active"' if active == slug else ""
        links.append(f'<a href="{SITE_URL}/{slug}/"{cls}>{label}</a>')
    nav_html = "\n      ".join(links)

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="keywords" content="{KEYWORDS}" />
  <link rel="canonical" href="{canonical}" />
  <style>
    :root {{
      --bg: #f6f8fb;
      --card: #ffffff;
      --ink: #16202a;
      --muted: #526071;
      --line: #e2e8f0;
      --pri: #1e40af;
      --pri-bg: #eff6ff;
      --warn: #92400e;
      --warn-bg: #fffbeb;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      font-family: "Malgun Gothic", "Apple SD Gothic Neo", sans-serif;
      background: var(--bg);
      color: var(--ink);
      line-height: 1.8;
      font-size: 16px;
    }}
    a {{ color: var(--pri); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}

    .side-progress-rail {{
      position: fixed;
      right: 14px;
      top: 50%;
      transform: translateY(-50%);
      z-index: 95;
      width: 34px;
      padding: 12px 6px;
      background: rgba(255, 255, 255, 0.95);
      border: 1px solid var(--line);
      border-radius: 999px;
      box-shadow: 0 10px 28px rgba(15, 23, 42, 0.1);
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 8px;
    }}
    .rail-top-text {{
      writing-mode: vertical-rl;
      font-size: 10px;
      font-weight: 700;
      color: var(--muted);
      letter-spacing: 0.06em;
    }}
    .rail-bar-bg {{
      position: relative;
      width: 7px;
      height: 360px;
      background: #e2e8f0;
      border-radius: 999px;
      overflow: hidden;
    }}
    .rail-bar-fill {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 0%;
      background: linear-gradient(180deg, #1d4ed8 0%, #0284c7 55%, #d97706 100%);
      border-radius: 999px;
      transition: height 0.08s linear;
    }}
    .rail-pct-text {{
      font-size: 11px;
      font-weight: 800;
      color: var(--pri);
    }}
    @media (max-width: 768px) {{
      .side-progress-rail {{ right: 5px; width: 26px; padding: 8px 4px; }}
      .rail-bar-bg {{ height: 220px; width: 5px; }}
    }}

    header {{
      background: var(--card);
      border-bottom: 1px solid var(--line);
      position: sticky;
      top: 0;
      z-index: 80;
    }}
    .nav-wrap {{
      max-width: 1140px;
      margin: 0 auto;
      padding: 14px 20px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }}
    .logo {{
      font-size: 18px;
      font-weight: 800;
      color: var(--ink);
    }}
    .nav-links {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }}
    .nav-links a {{
      font-size: 14px;
      font-weight: 600;
      color: var(--muted);
      padding: 6px 12px;
      border-radius: 8px;
    }}
    .nav-links a.active, .nav-links a:hover {{
      background: var(--pri-bg);
      color: var(--pri);
      text-decoration: none;
    }}

    main {{
      max-width: 1140px;
      margin: 0 auto;
      padding: 26px 20px 64px;
    }}
    .hero-row {{
      display: grid;
      grid-template-columns: 1.3fr 1fr;
      gap: 20px;
      margin-bottom: 28px;
    }}
    @media (max-width: 900px) {{
      .hero-row {{ grid-template-columns: 1fr; }}
    }}
    .panel {{
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 24px;
    }}
    .panel h1 {{ font-size: 24px; line-height: 1.4; margin: 8px 0 12px; }}
    .panel p {{ color: var(--muted); font-size: 15px; margin-bottom: 12px; }}

    .slider-card {{
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 14px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
    }}
    .slide-item {{ display: none; flex-direction: column; flex: 1; }}
    .slide-item.active {{ display: flex; }}
    .slide-item img {{ width: 100%; height: 230px; object-fit: cover; background: #e2e8f0; }}
    .slide-info {{ padding: 14px 18px; flex: 1; }}
    .slide-info h2 {{ font-size: 16px; line-height: 1.45; margin-top: 4px; }}
    .slider-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 10px 18px;
      border-top: 1px solid var(--line);
      background: #f8fafc;
    }}
    .s-btn {{
      border: 1px solid var(--line);
      background: #fff;
      padding: 5px 11px;
      border-radius: 7px;
      cursor: pointer;
      font-size: 13px;
      font-weight: 600;
    }}

    .sec-head {{
      font-size: 19px;
      font-weight: 800;
      margin: 28px 0 14px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
    }}
    .cards-3 {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 18px;
    }}
    @media (max-width: 900px) {{ .cards-3 {{ grid-template-columns: repeat(2, 1fr); }} }}
    @media (max-width: 600px) {{ .cards-3 {{ grid-template-columns: 1fr; }} }}

    .post-card {{
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 12px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
    }}
    .post-card img {{ width: 100%; height: 170px; object-fit: cover; background: #e2e8f0; }}
    .post-body {{
      padding: 15px;
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 10px;
    }}
    .meta {{ font-size: 12px; color: var(--muted); font-weight: 600; }}
    .post-card h3 {{ font-size: 16px; line-height: 1.45; margin: 4px 0 6px; }}
    .post-card p {{ font-size: 14px; color: var(--muted); }}

    .intro-note {{
      background: var(--pri-bg);
      border-left: 4px solid var(--pri);
      padding: 16px 18px;
      border-radius: 10px;
      margin: 16px 0;
    }}
    .intro-note h3 {{ font-size: 15px; color: var(--pri); margin-bottom: 6px; }}

    .ref-note {{
      background: var(--warn-bg);
      border: 1px solid #fde68a;
      padding: 15px 18px;
      border-radius: 10px;
      margin: 20px 0;
      font-size: 14.5px;
    }}
    .ref-note strong {{ color: var(--warn); }}

    .qa-box {{
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 10px;
      margin-bottom: 10px;
    }}
    .qa-btn {{
      width: 100%;
      background: none;
      border: none;
      padding: 14px 16px;
      text-align: left;
      font-size: 15px;
      font-weight: 700;
      color: var(--ink);
      cursor: pointer;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
    }}
    .qa-ans {{
      display: none;
      padding: 12px 16px 15px;
      border-top: 1px dashed var(--line);
      color: #334155;
      font-size: 14.5px;
    }}
    .qa-box.open .qa-ans {{ display: block; }}

    .article-box {{
      max-width: 820px;
      margin: 0 auto;
      background: var(--card);
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 26px;
    }}
    .article-box h1 {{ font-size: 24px; line-height: 1.4; margin: 10px 0; }}
    .article-box h2 {{ font-size: 18px; margin: 22px 0 10px; padding-bottom: 6px; border-bottom: 1px solid var(--line); }}
    .article-box p {{ margin-bottom: 14px; color: #243040; }}
    .cover-img {{ width: 100%; max-height: 360px; object-fit: cover; border-radius: 10px; margin: 14px 0 18px; }}
    .fig-box {{ margin: 16px 0; padding: 10px; background: #f8fafc; border: 1px solid var(--line); border-radius: 10px; }}
    .fig-box img {{ width: 100%; max-height: 250px; object-fit: cover; border-radius: 8px; }}
    .fig-box figcaption {{ font-size: 12px; color: var(--muted); margin-top: 6px; }}

    footer {{
      background: var(--card);
      border-top: 1px solid var(--line);
      padding: 24px 20px;
      font-size: 13.5px;
      color: var(--muted);
    }}
    .foot-wrap {{
      max-width: 1140px;
      margin: 0 auto;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 12px;
    }}
  </style>
</head>
<body>
  <aside class="side-progress-rail" aria-label="\uc77d\uae30 \uc9c4\ud589\ub960">
    <span class="rail-top-text">SCROLL</span>
    <div class="rail-bar-bg">
      <div class="rail-bar-fill" id="railFill"></div>
    </div>
    <span class="rail-pct-text" id="railPct">0%</span>
  </aside>

  <header>
    <div class="nav-wrap">
      <a class="logo" href="{SITE_URL}/">{SITE_TITLE}</a>
      <nav class="nav-links">
        {nav_html}
      </nav>
    </div>
  </header>

  <main>
    {body_html}
  </main>

  <footer>
    <div class="foot-wrap">
      <div>
        <strong>{SITE_TITLE}</strong><br />
        <span>\uc628\ub77c\uc778 \uc2ac\ub86f \uad6c\uc870, RTP, \ubcf4\ub108\uc2a4 \ub864\ub9c1 \ubc0f \uc548\uc804 \uc774\uc6a9 \uc815\ubcf4\ub97c \uc81c\uacf5\ud569\ub2c8\ub2e4.</span>
      </div>
      <div>
        <span>\ucc38\uace0 \ub9c1\ud06c: <a href="{REF_URL}" target="_blank" rel="noopener noreferrer">{REF_URL}</a></span>
      </div>
    </div>
  </footer>

  <script>
    (function() {{
      var fill = document.getElementById("railFill");
      var pct = document.getElementById("railPct");
      function onScroll() {{
        var top = window.scrollY || document.documentElement.scrollTop || 0;
        var maxH = document.documentElement.scrollHeight - window.innerHeight;
        var p = maxH > 0 ? Math.min(100, Math.max(0, Math.round((top / maxH) * 100))) : 0;
        if (fill) fill.style.height = p + "%";
        if (pct) pct.textContent = p + "%";
      }}
      window.addEventListener("scroll", onScroll, {{ passive: true }});
      window.addEventListener("resize", onScroll);
      onScroll();

      document.querySelectorAll(".qa-btn").forEach(function(btn) {{
        btn.addEventListener("click", function() {{
          btn.parentElement.classList.toggle("open");
        }});
      }});

      var slides = document.querySelectorAll(".slide-item");
      var cur = 0;
      function setSlide(n) {{
        if (!slides.length) return;
        slides.forEach(function(s) {{ s.classList.remove("active"); }});
        cur = (n + slides.length) % slides.length;
        slides[cur].classList.add("active");
      }}
      var prev = document.getElementById("prevBtn");
      var next = document.getElementById("nextBtn");
      if (prev) prev.addEventListener("click", function() {{ setSlide(cur - 1); }});
      if (next) next.addEventListener("click", function() {{ setSlide(cur + 1); }});
      if (slides.length > 1) setInterval(function() {{ setSlide(cur + 1); }}, 5000);
    }})();
  </script>
</body>
</html>
"""
