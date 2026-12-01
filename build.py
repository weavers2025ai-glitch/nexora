#!/usr/bin/env python3
"""Generate Creative Hub static pages with shared header/footer. Run: python3 build.py"""
import json, re, os, subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
_dump = subprocess.run(
    ["node", "-e", "const fs=require('fs');const src=fs.readFileSync(process.argv[1],'utf8');const expr=src.slice(src.indexOf('=')+1).trim().replace(/;$/,'');console.log(JSON.stringify(eval('('+expr+')')))",
     os.path.join(ROOT, "assets/data.js")], capture_output=True, text=True, check=True)
D = json.loads(_dump.stdout)

FONTS = ("https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800"
         "&family=Manrope:wght@600;700;800&family=Plus+Jakarta+Sans:wght@500;700;800"
         "&family=Playfair+Display:wght@600;700&family=Poppins:wght@500;600;700"
         "&family=Montserrat:wght@600;700;800&family=Oswald:wght@500;600"
         "&family=Pacifico&family=Cormorant+Garamond:wght@600&family=Amiri"
         "&family=Gulzar&family=Bebas+Neue&family=Dancing+Script:wght@600&display=swap")

NAV = [("Home","index.html"),("Services","services.html"),("Portfolio","portfolio.html"),
       ("AI Studio","studio.html"),("Library","library.html"),("Fonts","fonts.html"),
       ("Builders","builders.html"),("Marketplace","marketplace.html"),("Community","community.html"),
       ("Earn & Grow","earn.html"),("Blog","blog.html"),("Contact","contact.html")]
FULL_NAV = NAV + [("About Us","about.html"),("Referral & Rewards","rewards.html"),
                  ("Legal & Policies","legal.html"),("Login / Register","login.html")]
DROPS = {
  "Home": [("Home","index.html"),("About Us","about.html"),("Blog & Tutorials","blog.html"),("Contact Us","contact.html")],
  "Services": [("All Services","services.html"),("Our Portfolio","portfolio.html"),("Get a Quote","contact.html")],
  "AI Studio": [("AI Creative Studio","studio.html"),("Projects","projects.html"),("Logo Maker","studio.html#logo"),("Image Tools","studio.html")],
  "Library": [("PNG & Vector Library","library.html"),("Free Fonts","fonts.html")],
  "Builders": [("CV Builder","builders.html"),("Website Builder","builders.html#website"),("Portfolio","portfolio.html")],
  "Marketplace": [("Marketplace","marketplace.html"),("Community","community.html"),("Earn & Grow","earn.html")],
  "Community": [("Community","community.html"),("Blog & Tutorials","blog.html"),("Contact Us","contact.html")],
  "Earn & Grow": [("Earn & Grow","earn.html"),("Referral & Rewards","rewards.html"),("Marketplace","marketplace.html")],
}

def header(active, title, desc, extra=""):
    mega = """<div class="mega">
<div class="mega-col"><h4>Image</h4><a href="studio.html#ai">AI Image Generator</a><a href="studio.html">Image Editor</a><a href="studio.html#ai">Image Upscaler</a><a href="studio.html#ai">Image Extender</a><a href="studio.html#ai">Background Remover</a><a href="studio.html#ai">Relight</a><a href="studio.html#ai">Image Variations</a><a href="studio.html#ai">Camera Angle Changer</a></div>
<div class="mega-col"><h4>Video</h4><a href="studio.html#ai">AI Video Generator</a><a href="illusion.html">Video Project Editor</a><a href="studio.html#ai">Video Upscaler</a><a href="studio.html#ai">Video Relight</a><a href="illusion.html">Video Editing Tools</a></div>
<div class="mega-col"><h4>Audio</h4><a href="studio.html#ai">Text to Speech</a><a href="studio.html#ai">Voice Tools</a><a href="studio.html#ai">Sound Effect Generator</a><a href="studio.html#ai">Music Generator</a></div>
<div class="mega-col"><h4>3D</h4><a href="studio.html#ai">3D Scene Generator</a><a href="studio.html#ai">3D Asset Generator</a><a href="studio.html#ai">360 Visuals</a></div>
<div class="mega-col"><h4>Workspaces</h4><a href="projects.html">Creative Projects</a><a href="studio.html">Design Workspace</a><a href="projects.html">AI Workflow Studio</a><a href="login.html">Team Collaboration</a></div>
<div class="mega-col"><h4>Ecosystem</h4><a href="models.html">AI Agents</a><a href="api.html">Integrations</a><a href="api.html">Plugins</a><a href="api.html">API</a><a href="docs.html">Documentation</a></div>
<a class="mega-card" href="illusion.html"><video src="assets/img/clip-motorcycle.mp4" muted loop playsinline autoplay></video><b>Illusion Video</b><small>Cinematic motion, made locally</small></a></div>"""
    def drop(name, url, items):
        sub = "".join(f'<a href="{su}">{sn}</a>' for sn, su in items)
        cls = "active" if url == active else ""
        return f'<div class="nav-item has-drop"><a href="{url}" class="{cls}">{name}<span class="caret">▾</span></a><div class="drop-menu">{sub}</div></div>'
    cls_studio = "active" if active == "studio.html" else ""
    links = (
        f'<div class="nav-item has-mega"><a href="studio.html" class="{cls_studio}">Creative Suite<span class="caret">▾</span></a>{mega}</div>'
        + drop("Stock", "library.html", [("All Images","library.html"),("Photos","library.html?q=photo"),("Vectors","library.html?q=vector"),("Illustrations","library.html?q=illustration"),("Icons","library.html?q=icon"),("3D Assets","library.html?q=3d"),("Videos","illusion.html"),("Video Templates","library.html?q=template"),("Motion Graphics","library.html?q=motion"),("Sound Effects","studio.html#ai"),("Music","studio.html#ai"),("Templates","library.html?q=template"),("Mockups","portfolio.html"),("Fonts","fonts.html"),("PSD Resources","library.html?q=template")])
        + '<div class="nav-item has-drop"><a href="blog.html" class="">Resources<span class="caret">▾</span></a><div class="drop-menu res-menu"><div class="res-cols"><div class="res-col"><h5>COMPANY</h5><a class="res-item" href="about.html"><span class="res-ic">i</span><span><b>About us</b><small>Meet the Creative Hub team</small></span></a><a class="res-item" href="rewards.html"><span class="res-ic">◍</span><span><b>Creative Partners</b><small>Designers and affiliates program</small></span></a><a class="res-item" href="blog.html"><span class="res-ic">▦</span><span><b>Blog</b><small>Creativity news and tips</small></span></a><a class="res-item" href="help.html"><span class="res-ic">?</span><span><b>Get help</b><small>Get support from our team</small></span></a><a class="res-item" href="contact.html"><span class="res-ic">✉</span><span><b>Contact us</b><small>Press and partnerships</small></span></a></div><div class="res-col"><h5>MORE</h5><a href="docs.html">Academy</a><a href="portfolio.html">Creative Originals</a><a href="docs.html">Documentation</a><a href="api.html">API for developers</a><a href="models.html">AI Models</a><a href="api.html">Plugins <span class="new-badge">New</span></a><a href="studio.html">Desktop Studio <span class="new-badge">New</span></a><a href="sitemap.html">Mobile App</a></div><a class="res-card" href="blog.html"><img src="assets/img/menu-events.jpg" alt="Creative Hub events"><b>Events ›</b><small>Workshops and creative showcases</small></a></div></div></div>'
        + f'<div class="nav-item"><a href="illusion.html" class="{"active" if active=="illusion.html" else ""}">Illusion</a></div>'
        + f'<div class="nav-item"><a href="pricing.html" class="{"active" if active=="pricing.html" else ""}">Pricing</a></div>'
    )
    drawer = "".join(f'<a href="{u}">{n}</a>' for n,u in FULL_NAV) + '<a href="projects.html">Projects</a><a href="pricing.html">Pricing</a><a href="help.html">Help Centre</a><a href="docs.html">Documentation</a><a href="api.html">API</a><a href="models.html">AI Models</a><a href="sitemap.html">Sitemap</a>'
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — Creative Hub</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title} — Creative Hub"><meta property="og:description" content="{desc}">
<meta property="og:type" content="website"><link rel="icon" href="icon.svg">
<link rel="manifest" href="manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v=61">{extra}</head><body>
<header class="site">
<div class="brand-row"><div class="wrap brand-in">
<a class="logo" href="index.html"><span class="logo-mark">C</span><span class="logo-word">CREATIVE <em>HUB</em></span></a>
<nav class="main-nav top-nav">{links}</nav>
<div class="nav-cta">
<div class="searchbar"><span class="si">⌕</span><input type="search" placeholder="Search or create…" aria-label="Search"><div class="search-results"></div></div>
<button class="icon-btn" data-theme-toggle aria-label="Toggle dark mode">◐</button>
<a class="btn sm" href="studio.html" data-start-creating>Start Creating</a>
<button class="icon-btn burger" data-drawer-open aria-label="Menu">☰</button>
</div></div></div>
</header>
<div class="drawer" id="drawer"><div class="drawer-bg" data-drawer-close></div><div class="drawer-panel">
<div class="between"><b>Menu</b><button class="icon-btn" data-drawer-close>✕</button></div>
<div style="margin-top:14px">{drawer}</div>
<p style="margin-top:18px"><a class="btn block" href="studio.html" data-start-creating>Start Creating</a></p>
</div></div>
<div class="auth-modal" id="auth-modal" aria-hidden="true">
<div class="auth-bg" data-auth-close></div>
<div class="auth-box" role="dialog" aria-modal="true" aria-labelledby="auth-title">
<button class="auth-close" type="button" data-auth-close aria-label="Close">×</button>
<div class="auth-logo"><span class="logo-mark">C</span><span>CREATIVE HUB</span></div>
<h2 id="auth-title">Start creating</h2>
<p class="auth-sub">Sign up or log in to continue to Creative Hub.</p>
<button class="google-btn" id="google-auth-btn" type="button"><span class="gmark">G</span><span>Continue with Google</span></button>
<p class="auth-status" id="google-auth-status">Google sign-in is not connected yet. Connect Google/Supabase OAuth to show the real Google account chooser.</p>
<button class="google-btn" id="auth-email-toggle" type="button" style="margin-top:8px"><span>Continue with email</span></button>
<form id="auth-form">
<div class="field"><label class="f" for="auth-name">Full name</label><input class="input" id="auth-name" autocomplete="name" placeholder="Your name"></div>
<div class="field"><label class="f" for="auth-email">Email</label><input class="input" id="auth-email" type="email" autocomplete="email" required placeholder="you@example.com"></div>
<div class="field"><label class="f" for="auth-pass">Password</label><input class="input" id="auth-pass" type="password" autocomplete="current-password" required placeholder="Password"></div>
<button class="btn block" type="submit">Continue</button>
</form>
<p class="auth-note">Preview accounts are stored locally in this browser until production authentication is connected.</p>
</div></div>
"""

def footer():
    cols = {
      "Products": [("Creative Workspaces","projects.html"),("AI Assistant","studio.html#ai"),("AI Image Generator","studio.html#ai"),("AI Video Generator","illusion.html"),("AI Voice Generator","studio.html#ai"),("Stock Library","library.html"),("Font Studio","fonts.html"),("Logo Maker","studio.html#logo"),("Website Builder","builders.html"),("CV Builder","builders.html"),("API","api.html"),("All Creative Hub tools","studio.html")],
      "AI Tools": [("Image Generator","studio.html#ai"),("Image Editor","studio.html"),("Video Generator","studio.html#ai"),("Illusion Video","illusion.html"),("Upscaler","studio.html#ai"),("Background Remover","studio.html#ai"),("3D Generator","studio.html#ai"),("Text to Speech","studio.html#ai"),("AI Models","models.html")],
      "Get started": [("Documentation","docs.html"),("Support","help.html"),("Terms of use","legal.html"),("Privacy policy","legal.html"),("Originals","portfolio.html"),("Cookies policy","legal.html"),("Trust centre","legal.html"),("Affiliates","rewards.html"),("Enterprise","contact.html")],
      "Company": [("Pricing","pricing.html"),("About us","about.html"),("Reviews","portfolio.html"),("Careers","contact.html"),("Search trends","library.html"),("Blog","blog.html"),("Events","blog.html"),("Sell content","marketplace.html"),("Press room","about.html")],
      "Get in touch": [("Customer support","help.html"),("Contact","contact.html"),("WhatsApp","https://wa.me/971582145708"),("Email us","mailto:gr8weavers@gmail.com"),("Community","community.html"),("Sitemap","sitemap.html")],
    }
    colhtml = "".join("<div><h4>"+k+"</h4>"+"".join(f'<a href="{u}">{n}</a>' for n,u in v)+"</div>" for k,v in cols.items())
    return f"""<footer class="site"><div class="wrap">
<div class="foot-grid">
<div><a class="logo" href="index.html" style="color:#fff"><span class="logo-mark">C</span><span>CREATIVE HUB<small style="color:#9aa1cf">CREATE · DESIGN · CONNECT · GROW</small></span></a>
<p style="margin-top:14px;font-size:14px">Create designs, access resources, generate websites, build portfolios, find projects and grow — all from one professional platform.</p>
<p style="margin-top:16px;font-size:14px;line-height:1.9">✉️ <a href="mailto:gr8weavers@gmail.com" style="display:inline">gr8weavers@gmail.com</a><br>📱 <a href="https://wa.me/971582145708" target="_blank" rel="noopener" style="display:inline">+971 58 214 5708</a><br>📍 Dubai, United Arab Emirates</p></div>
{colhtml}
<div><h4>Newsletter</h4><p style="font-size:14px;margin-bottom:12px">Design tips, new resources and earning opportunities.</p>
<form class="news" data-store="newsletter" data-done="Subscribed. Welcome to Creative Hub!"><input type="email" name="email" required placeholder="Your email"><button class="btn sm" type="submit">Join</button></form>
<p style="margin-top:14px;font-size:14px"><a data-wa href="#" target="_blank" rel="noopener">WhatsApp us</a></p></div>
</div>
<div class="foot-bottom"><span>© 2026 Creative Hub. Sample demo content is labelled where used.</span>
<span><a href="legal.html" style="display:inline">Privacy</a> · <a href="legal.html" style="display:inline">Terms</a> · <a href="legal.html" style="display:inline">Licensing</a></span></div>
</div></footer>
<a class="wa-float" data-wa href="#" target="_blank" rel="noopener" aria-label="WhatsApp"><svg viewBox="0 0 32 32"><path d="M16 3C9.4 3 4 8.3 4 14.9c0 2.4.7 4.7 2 6.7L4 29l7.6-2c1.3.7 2.8 1.1 4.4 1.1 6.6 0 12-5.3 12-11.9S22.6 3 16 3zm5.9 16.9c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.9-1.1-4.7-4.1-4.9-4.3-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1.1 2.2 1.4 2.5 1.6.3.1.5.1.7-.1l1-1.2c.2-.3.4-.2.7-.1l2.1 1c.3.2.5.3.6.4 0 .1 0 .6-.2 1.1z"/></svg></a>
<nav class="bottomnav"><a href="index.html"><span class="bi">⌂</span>Home</a><a href="studio.html"><span class="bi">✦</span>Studio</a><a href="library.html"><span class="bi">▦</span>Library</a><a href="earn.html"><span class="bi">◎</span>Earn</a><a href="#" data-drawer-open><span class="bi">☰</span>Menu</a></nav>
<script src="assets/data.js?v=61"></script><script src="assets/app.js?v=61"></script>
<script>if("serviceWorker" in navigator){{navigator.serviceWorker.register("sw.js").catch(function(){{}})}}</script>
</body></html>"""

def page(active, title, desc, body, extra=""):
    return header(active, title, desc, extra) + body + footer()

PAGE_MEDIA = {
 "About Us": ("img", "team-business.jpg"), "Services": ("img", "studio-photo.jpg"), "Portfolio": ("img", "case-magazine.jpg"),
 "AI Tools": ("video", "clip-motorcycle.mp4"), "Design Assets": ("img", "page-marketplace.jpg"), "Fonts": ("img", "fonts.jpg"),
 "Builders": ("img", "page-earn.jpg"), "Design Marketplace": ("img", "page-marketplace.jpg"), "Community": ("img", "page-community.jpg"),
 "Earn & Grow": ("img", "page-earn.jpg"), "Referral & Rewards": ("img", "social.jpg"), "Blog & Tutorials": ("img", "page-blog.jpg"),
 "Contact Us": ("img", "team-enterprise.jpg"), "Legal & Policies": ("img", "print.jpg"), "Projects": ("img", "panel-3d.jpg"),
 "Illusion": ("video", "clip-car.mp4"), "Pricing": ("img", "final-cta.jpg"), "Help Centre": ("img", "menu-events.jpg"),
 "Documentation": ("img", "logo-desk.jpg"), "API": ("img", "filmset.jpg"), "AI Models": ("img", "panel-audio.jpg"),
 "Sitemap": ("img", "case-car.jpg"), "Account": ("img", "hero-cinematic.jpg"),
}
def phead(eyebrow, h1, p):
    kind, src = PAGE_MEDIA.get(eyebrow, ("img", "hero-cinematic.jpg"))
    media = f'<video src="assets/img/{src}" muted loop playsinline autoplay></video>' if kind == "video" else f'<img src="assets/img/{src}" alt="">'
    return f'<section class="page-hero cine-hero">{media}<div class="cine-hero-shade"></div><div class="wrap"><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p>{p}</p></div></section>'

SVC_IMG = {"Logo Design":"logo.jpg","Brand Identity":"branding.jpg","Social Media Design":"social.jpg","Advertising Campaigns":"studio-photo.jpg","Flyers & Brochures":"print.jpg","Business Cards":"fonts.jpg","Packaging Design":"packaging.jpg","Print Media":"print.jpg","Billboard Design":"filmset.jpg","AI Image Editing":"studio-photo.jpg","Website Design":"page-earn.jpg","Video & Motion":"filmset.jpg"}
CAT_IMG = {"Branding":"branding.jpg","Social Media":"social.jpg","Packaging":"packaging.jpg","Web Design":"page-earn.jpg","Print":"print.jpg","Advertising":"studio-photo.jpg","Business Objects":"studio-photo.jpg","Islamic Elements":"page-marketplace.jpg","Wedding Elements":"page-marketplace.jpg","Technology":"page-earn.jpg","Social Media Templates":"social.jpg","Backgrounds":"studio-photo.jpg","Furniture":"print.jpg","Logo Templates":"logo.jpg"}
def service_card(s):
    img = SVC_IMG.get(s["name"], "branding.jpg")
    return f'<div class="card reveal"><img class="card-img" src="assets/img/{img}" alt="{s["name"]}" loading="lazy"><h3>{s["name"]}</h3><p>{s["desc"]}</p><div class="between" style="margin-top:16px"><b>{s["price"]}</b><button class="btn sm ghost" data-quote="{s["name"]}">Get Quote</button></div></div>'

def resource_card(r):
    return f'''<div class="card reveal" data-cat="{r["cat"]}" data-type="{r["type"]}" data-search-item>
<img class="card-img" src="assets/img/{CAT_IMG.get(r["cat"], "page-marketplace.jpg")}" alt="{r["title"]}" loading="lazy">
<div class="between"><span class="pill">{r["type"]}</span><span class="small muted">{r["cat"]}</span></div>
<h3 style="margin-top:10px">{r["title"]}</h3>
<div class="meta"><span>{r["format"]}</span><span>{r["size"]}</span><span>{r["licence"]}</span></div>
<div class="chips"><button class="btn sm" data-dl-svg="{r["title"]}" data-grad="{r["grad"]}">SVG</button>
<button class="btn sm ghost" data-dl-png="{r["title"]}" data-grad="{r["grad"]}">PNG</button>
<button class="btn sm ghost" data-fav="{r["title"]}">♡ Save</button></div></div>'''

def project_card(p, i):
    return f'''<div class="card reveal" data-cat="{p["cat"]}" data-search-item>
<img class="card-img" src="assets/img/{CAT_IMG.get(p["cat"], "branding.jpg")}" alt="{p["title"]}" loading="lazy">
<span class="pill">{p["cat"]}</span><h3 style="margin-top:10px">{p["title"]}</h3><p>{p["desc"]}</p>
<p style="margin-top:14px"><button class="btn sm ghost" data-project="{i}">View Project</button></p></div>'''

def designer_card(d, i=0):
    ini = "".join(w[0] for w in d["name"].split()[:2])
    skills = "".join(f'<span class="pill grey">{s}</span>' for s in d["skills"])
    cover = ["studio-photo.jpg","branding.jpg","team.jpg","studio-photo.jpg"][i % 4]
    return f'''<div class="card reveal"><img class="card-img" src="assets/img/{cover}" alt="{d["name"]} workspace" loading="lazy"><div class="row"><div class="avatar">{ini}</div><div><h3 style="margin:0">{d["name"]}</h3><p class="small muted">{d["role"]}</p></div></div>
<div class="stars" style="margin:12px 0">{"★"*d["rating"]}{"☆"*(5-d["rating"])} <span class="muted small">· {d["jobs"]} jobs done</span></div>
<div class="chips">{skills}</div><div class="between" style="margin-top:16px"><b>{d["rate"]}</b><a class="btn sm ghost" href="marketplace.html">View Profile</a></div></div>'''

# ---------------- HOME ----------------
svc6 = "".join(service_card(s) for s in D["services"][:6])
res4 = "".join(resource_card(r) for r in D["resources"][:4])
proj3 = "".join(project_card(p, i) for i, p in enumerate(D["portfolio"][:3]))
des4 = "".join(designer_card(d, i) for i, d in enumerate(D["designers"]))
testi = "".join(f'<div class="card reveal"><div class="stars">★★★★★</div><p style="margin:12px 0">“{t["text"]}”</p><b>{t["name"]}</b><p class="small muted">{t["role"]}</p></div>' for t in D["testimonials"])
tasks2 = "".join(f'<div class="card reveal"><img class="card-img" src="assets/img/{"team.jpg" if i % 2 == 0 else "social.jpg"}" alt="{t["title"]}" loading="lazy"><span class="pill">{t["cat"]}</span><h3 style="margin-top:10px">{t["title"]}</h3><div class="meta"><span>Reward: {t["reward"]}</span><span>{t["slots"]} slots</span><span>Deadline: {t["deadline"]}</span></div><a class="btn sm" href="earn.html">Apply</a></div>' for i, t in enumerate(D["tasks"][:2]))
tools = [("studio-photo.jpg","AI Image Tools","Generate & enhance visuals","studio.html"),("logo.jpg","Logo Maker","Instant logo concepts","studio.html#logo"),("cv.jpg","CV Builder","Professional CVs in minutes","builders.html"),("page-earn.jpg","Website Builder","Generate & export ZIP","builders.html#website"),("page-marketplace.jpg","PNG Library","Transparent design assets","library.html"),("fonts.jpg","Free Fonts","Preview & download fonts","fonts.html"),("team.jpg","Earn & Grow","Tasks & opportunities","earn.html"),("social.jpg","Marketplace","Find designers & jobs","marketplace.html")]
toolcards = "".join(f'<a class="card reveal" href="{u}"><img class="card-img" src="assets/img/{i}" alt="{n}" loading="lazy"><h3>{n}</h3><p>{d}</p></a>' for i,n,d,u in tools)

home_body = f"""
<section class="mg-hero"><div class="wrap mg-hero-grid">
<div class="mg-hero-copy reveal"><h1>The creative platform for your best work</h1><p>Every tool for image, video and design. Intelligent workflows, professional control and collaboration in one place.</p><div class="hero-cta"><a class="btn lg dark" href="studio.html">Start creating →</a><a class="btn lg ghost light" href="#suite">Why Creative Hub</a></div><form class="promptbar mg-search" id="hero-search-form"><input id="hero-q" type="search" placeholder="Search PNGs, vectors, templates, fonts…"><button class="btn sm" type="submit">Search</button></form></div>
<div class="mg-hero-list reveal"><div class="mg-hero-track"><span>Generate images</span><span>Create cinematic videos</span><span>Build workflows</span><b>Video upscaling</b><span>Direct campaigns</span><span>Design brands</span><span>Stay consistent</span><span>Generate images</span><span>Create cinematic videos</span><span>Build workflows</span><b>Video upscaling</b><span>Direct campaigns</span><span>Design brands</span><span>Stay consistent</span></div></div>
</div><div class="wrap mg-trust reveal"><span>Built for creators, teams, agencies and studios</span></div></section>

<section class="mg-sec" id="suite"><div class="wrap">
<div class="mg-head reveal"><h2>One place to create anything</h2><p>Pick your starting point. Every tool, every format.</p></div>
<div data-tabs><div class="tabs mg-tabs"><button class="tab on">Creative Suite</button><button class="tab">Stock Library</button><button class="tab">AI Tools</button><button class="tab">Workspaces</button></div>
<div class="panel on mg-panel mg-cine"><div class="mg-panel-copy"><h3>Pro-level production, end to end</h3><p>Start with an idea. Direct the shoot. Add assets and refine every frame.</p><a href="studio.html">Take a tour →</a><div class="mg-cats"><button class="mg-cat on" data-cat="image">▦ Image<span>Generate, edit and refine visuals.</span></button><button class="mg-cat" data-cat="video">▸ Video<span>Transform clips and export.</span></button><button class="mg-cat" data-cat="audio">♪ Audio<span>Voice and sound tools status.</span></button><button class="mg-cat" data-cat="d3">⬡ 3D<span>Scenes and visual assets status.</span></button><button class="mg-cat" data-cat="spaces">✦ Spaces<span>Projects and repeatable workflows.</span></button></div></div><div class="mg-stage"><img class="mg-slide on" data-cat="image" src="assets/img/panel-motorcycle.jpg" alt="Cinematic action visual"><video class="mg-slide" data-cat="video" src="assets/img/clip-motorcycle.mp4" autoplay muted loop playsinline></video><img class="mg-slide" data-cat="audio" src="assets/img/panel-audio.jpg" alt="Audio production visual"><img class="mg-slide" data-cat="d3" src="assets/img/studio-photo.jpg" alt="3D visual"><img class="mg-slide" data-cat="spaces" src="assets/img/case-car.jpg" alt="Workspace visual"></div><div class="mg-tools-side"><div class="mg-tool-list on" data-cat="image"><a href="studio.html#ai"><b>Image Generator</b><span>Create visuals from prompts</span></a><a href="studio.html"><img src="assets/img/tool-editor.jpg" alt="Image Editor"><b>Image Editor</b><span>Resize, convert and refine</span></a><a href="studio.html"><b>Upscaler</b><span>Sharpen and enhance detail</span></a><a href="library.html"><b>Variations</b><span>Explore alternate looks</span></a><a href="studio.html"><b>Cinematic Shot</b><span>Frame dramatic compositions</span></a></div><div class="mg-tool-list" data-cat="video"><a href="illusion.html"><img src="assets/img/tool-video.jpg" alt="Illusion Video"><b>Illusion Video</b><span>Transform clips in browser</span></a><a href="studio.html"><b>Video Tools</b><span>Trim and export status</span></a></div><div class="mg-tool-list" data-cat="audio"><a href="models.html"><b>Audio Status</b><span>Provider connection status</span></a></div><div class="mg-tool-list" data-cat="d3"><a href="models.html"><b>3D Status</b><span>Provider connection status</span></a></div><div class="mg-tool-list" data-cat="spaces"><a href="projects.html"><b>Projects</b><span>Saved work and references</span></a><a href="builders.html"><b>Builders</b><span>CV and website builders</span></a></div></div></div>
<div class="panel mg-panel"><div class="mg-panel-copy"><h3>Stock library, ready to use</h3><p>Search original PNGs, vectors, templates and fonts with previews and downloads.</p><a href="library.html">Browse library →</a></div><div class="mg-panel-media"><img src="assets/img/page-marketplace.jpg" alt="Creative Hub library"></div></div>
<div class="panel mg-panel"><div class="mg-panel-copy"><h3>AI tools with honest status</h3><p>Browser tools work now. Cloud providers activate after connection.</p><a href="models.html">View model status →</a></div><div class="mg-panel-media"><img src="assets/img/studio-photo.jpg" alt="Creative Hub AI tools"></div></div>
<div class="panel mg-panel"><div class="mg-panel-copy"><h3>Workspaces for every project</h3><p>Save projects, references and creations, then return anytime.</p><a href="projects.html">Open projects →</a></div><div class="mg-panel-media"><img src="assets/img/page-earn.jpg" alt="Creative Hub workspace"></div></div>
</div></div></section>

<section class="mg-sec"><div class="wrap"><div class="mg-head reveal"><h2>With the tools you need</h2><p>Active browser tools now, cloud models clearly marked until connected.</p></div>
<div class="mg-models"><div class="mg-model-track"><a class="mg-model" href="studio.html#ai"><img src="assets/img/studio-photo.jpg" alt="Image Generator sample"><span class="mg-model-name">Image Generator</span><span class="mg-model-status">Not connected</span></a><a class="mg-model" href="illusion.html"><img src="assets/img/panel-motorcycle.jpg" alt="Illusion Video sample"><span class="mg-model-name">Illusion Video</span><span class="mg-model-status">Active</span></a><a class="mg-model" href="fonts.html"><img src="assets/img/fonts.jpg" alt="Font Studio sample"><span class="mg-model-name">Font Studio</span><span class="mg-model-status">Active</span></a><a class="mg-model" href="library.html"><img src="assets/img/page-marketplace.jpg" alt="Stock Library sample"><span class="mg-model-name">Stock Library</span><span class="mg-model-status">Active</span></a><a class="mg-model" href="studio.html"><img src="assets/img/logo.jpg" alt="Logo Maker sample"><span class="mg-model-name">Logo Maker</span><span class="mg-model-status">Active</span></a><a class="mg-model" href="builders.html"><img src="assets/img/page-earn.jpg" alt="Website Builder sample"><span class="mg-model-name">Website Builder</span><span class="mg-model-status">Active</span></a><a class="mg-model" href="models.html"><img src="assets/img/filmset.jpg" alt="Cloud Video sample"><span class="mg-model-name">Cloud Video</span><span class="mg-model-status">Not connected</span></a><a class="mg-model" href="models.html"><img src="assets/img/hero-cinematic.jpg" alt="Cloud 3D sample"><span class="mg-model-name">Cloud 3D</span><span class="mg-model-status">Not connected</span></a><a class="mg-model" href="studio.html#ai"><img src="assets/img/studio-photo.jpg" alt="Image Generator sample"><span class="mg-model-name">Image Generator</span><span class="mg-model-status">Not connected</span></a><a class="mg-model" href="illusion.html"><img src="assets/img/panel-motorcycle.jpg" alt="Illusion Video sample"><span class="mg-model-name">Illusion Video</span><span class="mg-model-status">Active</span></a><a class="mg-model" href="fonts.html"><img src="assets/img/fonts.jpg" alt="Font Studio sample"><span class="mg-model-name">Font Studio</span><span class="mg-model-status">Active</span></a><a class="mg-model" href="library.html"><img src="assets/img/page-marketplace.jpg" alt="Stock Library sample"><span class="mg-model-name">Stock Library</span><span class="mg-model-status">Active</span></a><a class="mg-model" href="studio.html"><img src="assets/img/logo.jpg" alt="Logo Maker sample"><span class="mg-model-name">Logo Maker</span><span class="mg-model-status">Active</span></a><a class="mg-model" href="builders.html"><img src="assets/img/page-earn.jpg" alt="Website Builder sample"><span class="mg-model-name">Website Builder</span><span class="mg-model-status">Active</span></a><a class="mg-model" href="models.html"><img src="assets/img/filmset.jpg" alt="Cloud Video sample"><span class="mg-model-name">Cloud Video</span><span class="mg-model-status">Not connected</span></a><a class="mg-model" href="models.html"><img src="assets/img/hero-cinematic.jpg" alt="Cloud 3D sample"><span class="mg-model-name">Cloud 3D</span><span class="mg-model-status">Not connected</span></a></div></div>
</div></section>

<section class="mg-sec"><div class="wrap">
<div class="mg-row-head reveal"><div><h2>Start simple.<br>Scale when you're ready</h2><p>From a single tool to a complete workflow, at your pace.</p></div><a class="btn sm dark" href="studio.html">Start creating →</a></div>
<div class="mg-bento mg-cine-bento">
<div class="mg-bento-card tall reveal mg-gallery-card"><h3>Every tool, ready to go</h3><p>Image, video, audio and design tools in one studio.</p><div class="mg-gal-tabs"><span class="on">ALL</span><span>IMAGE</span><span>VIDEO</span><span>AUDIO</span></div><div class="mg-gal"><a href="studio.html#ai"><img src="assets/img/studio-photo.jpg" alt="Image tools"><span>IMAGE GENERATOR</span></a><a href="illusion.html"><img src="assets/img/panel-motorcycle.jpg" alt="Video tools"><span>VIDEO</span></a><a href="library.html"><img src="assets/img/page-marketplace.jpg" alt="Library"><span>LIBRARY</span></a><a href="fonts.html"><img src="assets/img/fonts.jpg" alt="Fonts"><span>FONTS</span></a></div></div>
<div class="mg-bento-right"><a class="mg-bento-card wide dark reveal mg-canvas-card" href="projects.html"><h3>Your entire creative process on one canvas</h3><p>Organise projects, references and exports together.</p><div class="mg-nodes"><video class="mg-canvas-video" src="assets/img/clip-motorcycle.mp4" autoplay muted loop playsinline></video><span class="mg-node-line"></span><img class="mg-node-img n1" src="assets/img/branding.jpg" alt="Project visual"><span class="mg-tag t1">Design</span><img class="mg-node-img n2" src="assets/img/filmset.jpg" alt="Motion visual"><span class="mg-tag t2">Motion</span></div></a>
<div class="mg-bento-row"><a class="mg-bento-card red reveal mg-team-card" href="projects.html"><h3>One place, whole team</h3><p>Keep brand assets and projects organised.</p><div class="mg-thumbs"><img src="assets/img/branding.jpg" alt="Brand project"><img src="assets/img/social.jpg" alt="Campaign assets"></div></a>
<a class="mg-bento-card blue reveal mg-flow-card" href="illusion.html"><h3>Workflow in one click</h3><p>Open Illusion and export transformed video.</p><img src="assets/img/panel-motorcycle.jpg" alt="Workflow"><span class="mg-run">RUN APP</span></a></div></div>
</div></div></section>

<section class="mg-sec"><div class="wrap">
<div class="mg-head left reveal"><h2>Pick a tool, start creating</h2><p>Generate, upscale, edit — your creative workflow starts here.</p></div>
<div class="tabs mg-tabs" data-tool-tabs><button class="tab on" data-tool-filter="featured">Featured</button><button class="tab" data-tool-filter="image">Image</button><button class="tab" data-tool-filter="video">Video</button><button class="tab" data-tool-filter="audio">Audio</button><button class="tab" data-tool-filter="3d">3D</button></div>
<div class="mg-tools" id="tool-grid">
<a class="mg-tool" data-cat="image featured" href="studio.html#ai"><img src="assets/img/studio-photo.jpg" alt="AI Image Generator"><b>AI Image Generator</b><span>Create with provider status shown.</span></a>
<a class="mg-tool" data-cat="video featured" href="illusion.html"><img src="assets/img/tool-video.jpg" alt="Illusion Video"><b>Illusion Video</b><span>Transform clips locally and export.</span></a>
<a class="mg-tool" data-cat="image featured" href="studio.html"><img src="assets/img/tool-editor.jpg" alt="Image Editor"><b>Image Editor</b><span>Resize, convert and refine images.</span></a>
<a class="mg-tool" data-cat="image" href="studio.html#logo"><img src="assets/img/logo-desk.jpg" alt="Logo Maker"><b>Logo Maker</b><span>Design a logo and export SVG.</span></a>
<a class="mg-tool" data-cat="image featured" href="fonts.html"><img src="assets/img/tool-fonts.jpg" alt="Font Studio"><b>Font Studio</b><span>Preview and download fonts.</span></a>
<a class="mg-tool" data-cat="video" href="studio.html#ai"><img src="assets/img/filmset.jpg" alt="Video Generator"><b>Video Generator</b><span>Cloud provider status.</span></a>
<a class="mg-tool" data-cat="audio" href="studio.html#ai"><img src="assets/img/tool-audio.jpg" alt="Text to Speech"><b>Text to Speech</b><span>Audio provider status.</span></a>
<a class="mg-tool" data-cat="3d" href="studio.html#ai"><img src="assets/img/panel-3d.jpg" alt="3D Generator"><b>3D Generator</b><span>3D provider status.</span></a>
</div></div></section>

<section class="mg-sec"><div class="wrap">
<div class="mg-row-head reveal"><div><h2>From product shot to campaign</h2><p>On-brand campaigns, product shots and films in every format.</p></div><a class="btn sm dark" href="portfolio.html">Start creating →</a></div>
<div class="mg-use mg-cases">
<a class="mg-case reveal" href="portfolio.html"><img src="assets/img/case-car.jpg" alt="Advertising visual"><div class="mg-case-copy"><h3>Advertising</h3><p>Brief to final asset, ready to publish.</p></div></a>
<a class="mg-case reveal" href="studio.html"><img src="assets/img/case-boots.jpg" alt="Product shot visual"><div class="mg-case-copy"><h3>Product shots</h3><p>Studio-grade presentation, no scheduling.</p></div></a>
<a class="mg-case reveal" href="portfolio.html"><img src="assets/img/case-magazine.jpg" alt="Brand campaign visual"><div class="mg-case-copy"><h3>Brand campaigns</h3><p>Identity systems for every channel.</p></div></a>
</div><a class="mg-case mg-case-wide reveal" href="illusion.html"><video src="assets/img/clip-film.mp4" autoplay muted loop playsinline></video><div class="mg-case-copy"><h3>Filmmaking</h3><p>Scenes and concepts, ready to explore.</p></div></a></div></section>

<section class="mg-sec"><div class="wrap">
<div class="mg-row-head reveal"><div><h2>Made with Creative Hub</h2><p>Original demonstration projects created with Creative Hub tools.</p></div><a class="btn sm dark" href="portfolio.html">Explore Originals →</a></div>
<div class="mg-original reveal"><video class="mg-show on" data-title="Brand Identity System" data-desc="Logo, colour and campaign direction in one system." src="assets/img/clip-hero.mp4" autoplay muted loop playsinline></video><video class="mg-show" data-title="Motion Campaign" data-desc="Cinematic motion concepts for social and film." src="assets/img/clip-motorcycle.mp4" autoplay muted loop playsinline></video><video class="mg-show" data-title="Product Film" data-desc="Studio-grade product presentation for every channel." src="assets/img/clip-car.mp4" autoplay muted loop playsinline></video><video class="mg-show" data-title="Editorial Campaign" data-desc="Magazine-style visuals with a consistent identity." src="assets/img/clip-magazine.mp4" muted loop playsinline autoplay></video><div class="mg-show-copy"><small>Creative Hub Originals</small><h3 id="mgShowTitle">Brand Identity System</h3><p id="mgShowDesc">Logo, colour and campaign direction in one system.</p><a class="btn sm light" href="portfolio.html">View project</a></div><div class="mg-dots"><span class="on"></span><span></span><span></span><span></span></div></div></div>
</div></section>

<section class="mg-dark"><div class="wrap">
<div class="mg-head left reveal"><h2>Team plans built for creative work at scale</h2></div>
<div class="mg-team mg-team-cine">
<div class="mg-team-plan reveal"><img src="assets/img/team-business.jpg" alt="Creative team at work"><div><h3>Business</h3><p>For creative teams and agencies ready to move faster and produce more.</p><a class="btn sm light" href="pricing.html">Learn more</a></div></div>
<div class="mg-team-plan reveal"><img src="assets/img/team-enterprise.jpg" alt="Enterprise office"><div><h3>Enterprise</h3><p>For organisations where creative output is mission-critical.</p><a class="btn sm ghost light" href="contact.html">Talk to the team</a></div></div>
</div>
<div class="mg-data-cards">
<div class="mg-data-card reveal"><h3>All the AI tools in a single place</h3><p>Every Creative Hub tool with its real status.</p><table class="mg-table"><tr><th>Tool</th><th>Type</th><th>Status</th></tr><tr><td>Illusion Video</td><td>Video</td><td><span class="pill green">Active</span></td></tr><tr><td>Font Studio</td><td>Fonts</td><td><span class="pill green">Active</span></td></tr><tr><td>Stock Library</td><td>Assets</td><td><span class="pill green">Active</span></td></tr><tr><td>Logo Maker</td><td>Design</td><td><span class="pill green">Active</span></td></tr><tr><td>Image Generator</td><td>Image</td><td><span class="pill amber">Not connected</span></td></tr><tr><td>Cloud Video</td><td>Video</td><td><span class="pill amber">Not connected</span></td></tr></table></div>
<div class="mg-data-card reveal"><h3>Unlimited users, flexible credits</h3><p>Team seats and credits activate with the database.</p><ul class="mg-users"><li><span class="mg-ava">A</span><div><b>Admin</b><small>Workspace owner</small></div><span class="pill amber">Pending</span></li><li><span class="mg-ava">D</span><div><b>Designer seat</b><small>Team member</small></div><span class="pill amber">Pending</span></li><li><span class="mg-ava">E</span><div><b>Editor seat</b><small>Team member</small></div><span class="pill amber">Pending</span></li></ul><p class="mg-demo-note">Demo preview — real team data appears after database connection.</p></div>
</div>
<div class="mg-ent mg-ent-cine reveal"><h3>Enterprise features built for scale</h3><div class="grid g3"><p><b>Admin control</b><br>Manage content and integration status.</p><p><b>Security first</b><br>Production auth activates with the database.</p><p><b>Dedicated support</b><br>Contact Creative Hub for team help.</p></div></div>
</div></section>

<section class="mg-sec"><div class="wrap">
<div class="mg-head reveal"><h2>Start free. Upgrade when ready.</h2><p>Paid plans activate only when payments and credits are connected.</p></div>
<div class="mg-price">
<div class="mg-price-card reveal"><span class="pill green">Active</span><h3>Free</h3><div class="price">€0<span>/month</span></div><p>Browser tools, library previews, font downloads and local projects.</p><ul class="mg-feats"><li>✓ Browser image tools — resize, convert, compress</li><li>✓ 2,100+ fonts with direct downloads</li><li>✓ Stock library previews and downloads</li><li>✓ Logo maker with SVG export</li><li>✓ Local projects in your browser</li><li>✓ Community access</li><li class="no">✗ Cloud AI credits — soon</li><li class="no">✗ Team workspaces</li></ul><a class="btn sm dark" href="studio.html">Start Free</a></div>
<div class="mg-price-card reveal"><span class="pill amber">Checkout soon</span><h3>Creator</h3><div class="price">€6<span>/month</span></div><p>Cloud credits and expanded storage when checkout opens.</p><ul class="mg-feats"><li>✓ Everything in Free</li><li>✓ Cloud AI credits when checkout opens</li><li>✓ Expanded project storage</li><li>✓ Website builder ZIP exports</li><li>✓ CV and portfolio builder</li><li>✓ Priority feature access</li><li class="no">✗ Team workspaces</li><li class="no">✗ Admin controls</li></ul><a class="btn sm ghost" href="pricing.html">View Plan</a></div>
<div class="mg-price-card reveal"><span class="pill amber">Checkout soon</span><h3>Professional</h3><div class="price">€27<span>/month</span></div><p>Advanced workflows and team features when checkout opens.</p><ul class="mg-feats"><li>✓ Everything in Creator</li><li>✓ Team workspaces and shared projects</li><li>✓ Brand asset organisation</li><li>✓ Admin controls</li><li>✓ Priority support</li><li>✓ Early access to new tools</li></ul><a class="btn sm ghost" href="pricing.html">View Plan</a></div>
</div></div></section>

<section class="mg-sec"><div class="wrap mg-faq">
<div class="reveal"><h2>Answers to your top questions</h2><a class="btn sm ghost" href="help.html">Contact support</a></div>
<div>
<details><summary>How does Creative Hub work?</summary><p>Open a tool, create or upload your work, save it to Projects, and export final files.</p></details>
<details><summary>Are AI credits active?</summary><p>Not yet. Credits activate after cloud providers and payments are connected.</p></details>
<details><summary>Can I download files?</summary><p>Yes, where the tool supports export: library assets, fonts, logos, CVs, website ZIPs and Illusion videos.</p></details>
<details><summary>Who owns the content I create?</summary><p>Check each asset or font licence before commercial use.</p></details>
</div></div></section>

<section class="mg-final"><div class="wrap reveal"><h2>Be Creative Hub</h2><a class="btn lg dark" href="studio.html">Start creating →</a></div></section>
"""


about_body = phead("About Us","One hub for the whole creative journey","Creative Hub brings an agency, an AI studio, resource libraries, builders, a marketplace and an earning centre into a single professional platform.") + f"""
<section class="sec"><div class="wrap"><div class="grid g3">
<div class="card reveal"><div class="ic">◆</div><h3>Our Mission</h3><p>Give every designer and small business the tools, resources and opportunities that used to require a full agency team.</p></div>
<div class="card reveal"><div class="ic">⬣</div><h3>Honest Tools</h3><p>Every feature either works or clearly shows its integration status. We never fake AI results, earnings or payments.</p></div>
<div class="card reveal"><div class="ic">◎</div><h3>Grow Together</h3><p>Designers find clients, clients find designers, and the community learns and earns together.</p></div>
</div>
<div class="grid g4" style="margin-top:22px">
<div class="card stat center"><b><span data-count="12000" data-suffix="+">0</span></b><span class="muted">Resources</span></div>
<div class="card stat center"><b><span data-count="850" data-suffix="+">0</span></b><span class="muted">Designers</span></div>
<div class="card stat center"><b><span data-count="3200" data-suffix="+">0</span></b><span class="muted">Projects delivered</span></div>
<div class="card stat center"><b><span data-count="40" data-suffix="+">0</span></b><span class="muted">Creative tools</span></div>
</div></div></section>
<section class="sec" style="background:var(--surface2)"><div class="wrap"><div class="sec-head"><span class="eyebrow">Our Team</span><h2>Featured designers</h2></div><div class="grid g4">{des4}</div></div></section>
"""

# ---------------- SERVICES ----------------
svc_all = "".join(service_card(s) for s in D["services"])
services_body = phead("Services","Professional graphic design agency","Logo, branding, print, packaging, web and motion — with clear starting prices and print-ready delivery.") + f"""
<section class="sec"><div class="wrap"><div class="grid g3">{svc_all}</div>
<div class="sec-head" style="margin-top:64px"><span class="eyebrow">Process</span><h2>How it works</h2></div>
<div class="grid g4">
<div class="card reveal"><div class="ic">1</div><h3>Brief</h3><p>Tell us about your project through the quote form or WhatsApp.</p></div>
<div class="card reveal"><div class="ic">2</div><h3>Concepts</h3><p>We prepare design directions for your review.</p></div>
<div class="card reveal"><div class="ic">3</div><h3>Refine</h3><p>Your feedback shapes the final design.</p></div>
<div class="card reveal"><div class="ic">4</div><h3>Deliver</h3><p>Print-ready and web-ready files, organised and complete.</p></div>
</div><p class="center" style="margin-top:30px"><a class="btn" href="contact.html">Request a Quotation</a></p></div></section>
"""

# ---------------- PORTFOLIO ----------------
cats = ["All"] + sorted(set(p["cat"] for p in D["portfolio"]))
chips = "".join(f'<button class="chip{" on" if c=="All" else ""}" data-filter="{c}">{c}</button>' for c in cats)
proj_all = "".join(project_card(p, i) for i, p in enumerate(D["portfolio"]))
portfolio_body = phead("Portfolio","Work that speaks for itself","Branding, packaging, print, web and advertising projects. Sample projects are labelled.") + f"""
<section class="sec"><div class="wrap"><div data-filter-scope>
<div class="toolbar"><div class="chips">{chips}</div><div class="grow"></div><input class="input" style="max-width:280px" placeholder="Search projects…" data-live-search></div>
<div class="grid g3" data-search-scope>{proj_all}</div></div></div></section>
"""

# ---------------- STUDIO ----------------
studio_body = phead("AI Tools","Your creative workspace","Browser-powered tools run instantly. Cloud AI services show their real integration status — connect providers in the admin panel.") + """
<section class="sec"><div class="wrap"><div class="ws" data-tabs>
<aside class="ws-side">
<h3>Tools</h3>
<div class="ws-tools">
<button class="tab on">Image Editor</button><button class="tab">Logo Maker</button><button class="tab">Content Generator</button><button class="tab">Attention Heatmap</button><button class="tab">More Tools</button><button class="tab">AI Integrations</button>
</div>
<h3 style="margin-top:22px">Recent Projects</h3>
<div id="ws-recent"><p class="small muted">No projects yet.</p></div>
<p style="margin-top:12px"><a class="btn sm ghost" href="projects.html">Open Projects</a></p>
<h3 style="margin-top:22px">Saved Creations</h3>
<div id="ws-saved"><p class="small muted">Saved work appears in Projects.</p></div>
</aside>
<main class="ws-main">
<div class="panel on"><div class="work">
<h3>Image Editor</h3><p class="muted small">Upload an image to resize, compress and convert JPG/PNG/WebP — processed locally in your browser.</p>
<div class="field" style="margin-top:14px"><label class="f">Upload image</label><input class="input" type="file" id="img-file" accept="image/*"></div>
<canvas class="preview" id="img-canvas" width="640" height="400" style="width:100%"></canvas>
<p class="small muted" id="img-info" style="margin-top:10px">Your edited image will appear here.</p>
<div class="grid g3" style="gap:10px;margin-top:14px">
<div><label class="f">Max width (px)</label><input class="input" type="number" id="img-w" value="1200"></div>
<div><label class="f">Output format</label><select class="input" id="img-fmt"><option value="image/png">PNG</option><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select></div>
<div><label class="f">Quality (JPG/WebP)</label><input class="input" type="range" id="img-q" min="0.3" max="1" step="0.05" value="0.9"></div>
</div>
<div class="chips" style="margin-top:14px"><button class="btn sm ghost" id="img-apply">Apply Size</button><button class="btn sm" id="img-dl">Download</button></div>
</div></div>

<div class="panel" id="logo"><div class="tool-grid">
<div class="work"><h3>Logo Maker</h3><p class="muted small">Template-based logo generator with real SVG export. AI logo concepts activate when an AI provider is connected.</p>
<div class="field" style="margin-top:14px"><label class="f">Business name</label><input class="input" id="logo-name" value="Creative Hub"></div>
<div class="field"><label class="f">Mark style</label><select class="input" id="logo-style"><option value="rounded">Rounded square</option><option value="circle">Circle</option><option value="hex">Hexagon</option></select></div>
<div class="field"><label class="f">Gradient colours</label><div class="row"><input type="color" id="logo-c1" value="#7657FF"><input type="color" id="logo-c2" value="#25D9D0"></div></div>
<div class="chips"><button class="btn sm" id="logo-gen">Generate Logo</button><button class="btn sm ghost hidden" id="logo-dl">Download SVG</button></div></div>
<div class="work"><h3>Concept</h3><div id="logo-out" class="drop">Your logo will appear here</div></div>
</div></div>

<div class="panel"><div class="tool-grid">
<div class="work"><h3>Content Generator</h3><p class="muted small">Instant template-based copy. Full AI writing activates with a connected AI provider.</p>
<div class="field" style="margin-top:14px"><label class="f">Topic / product</label><input class="input" id="cg-topic" placeholder="e.g. Aurora Coffee"></div>
<div class="field"><label class="f">Content type</label><select class="input" id="cg-type"><option value="caption">Social media captions</option><option value="headline">Headlines</option><option value="description">Business description</option><option value="hashtags">Hashtags</option></select></div>
<button class="btn sm" id="cg-gen">Generate</button></div>
<div class="work"><h3>Results</h3><div id="cg-out"><p class="muted">Generated copy will appear here.</p></div></div>
</div></div>

<div class="panel"><div class="tool-grid">
<div class="work"><h3>Attention Heatmap</h3><p class="muted small">Upload a design to preview predicted attention hotspots. This is a prediction from colour/saturation analysis — not real eye-tracking.</p>
<div class="field" style="margin-top:14px"><label class="f">Upload design</label><input class="input" type="file" id="hm-file" accept="image/*"></div>
<p class="small" id="hm-tip"></p></div>
<div class="work"><h3>Heatmap preview</h3><canvas class="preview" id="hm-canvas" width="520" height="340"></canvas></div>
</div></div>

<div class="panel"><div class="grid g2">
<div class="work"><h3>Colour Palette Generator</h3><p class="muted small">Click any colour to copy its hex code.</p><div class="palette" id="palette" style="margin:14px 0"></div><button class="btn sm" id="palette-gen">New Palette</button></div>
<div class="work"><h3>QR Code Generator</h3><div class="field" style="margin-top:12px"><label class="f">Text or URL</label><input class="input" id="qr-text" placeholder="https://your-link.com"></div><div class="chips"><button class="btn sm" id="qr-gen">Generate QR</button><button class="btn sm ghost hidden" id="qr-dl">Download SVG</button></div><div id="qr-out" style="margin-top:14px"></div></div>
<div class="work"><h3>DPI &amp; Print Size Calculator</h3><div class="grid g3" style="gap:10px;margin-top:12px"><div><label class="f">Width (in)</label><input class="input" type="number" id="dpi-w" value="8.5"></div><div><label class="f">Height (in)</label><input class="input" type="number" id="dpi-h" value="11"></div><div><label class="f">DPI</label><input class="input" type="number" id="dpi-d" value="300"></div></div><button class="btn sm" id="dpi-calc" style="margin-top:12px">Calculate</button><p id="dpi-out" style="margin-top:10px"></p></div>
<div class="work"><h3>RGB → CMYK Reference</h3><div class="field" style="margin-top:12px"><label class="f">Hex colour</label><input class="input" id="cmyk-hex" value="#7657FF"></div><button class="btn sm" id="cmyk-calc">Convert</button><p id="cmyk-out" style="margin-top:10px"></p></div>
<div class="work"><h3>Font Pairing</h3><p style="font-family:'Playfair Display',serif;font-size:28px;margin-top:10px">Playfair Display</p><p class="muted">paired with Inter for clean body text — elegant headlines, readable paragraphs.</p><p style="font-family:'Bebas Neue',sans-serif;font-size:30px;margin-top:14px">BEBAS NEUE</p><p class="muted">paired with Manrope — bold posters with modern support text.</p></div>
<div class="work"><h3>AI Prompt Library</h3><p class="muted small">Tap to copy a ready prompt.</p>
<p style="margin-top:12px"><button class="btn sm ghost" data-prompt="Premium logo for a coffee brand, minimal geometric mark, deep indigo and gold, flat vector style, white background">Logo prompt</button>
<button class="btn sm ghost" data-prompt="Luxury skincare product photo on soft gradient background, studio lighting, ultra clean, premium advertising style">Product photo prompt</button>
<button class="btn sm ghost" data-prompt="Modern SaaS dashboard UI, glassmorphism cards, purple and cyan gradients, clean typography, dark navy background">UI prompt</button></p></div>
</div></div>

<div class="panel" id="ai"><div class="notice warn" style="margin-bottom:20px"><b>Integration status:</b> cloud AI providers are not connected yet, so these tools do not pretend to generate results. Connect a provider in the <a href="admin/admin.html" style="text-decoration:underline">admin panel</a> to activate them with credit tracking.</div>
<div class="field"><label class="f">Describe your image</label><input class="input" id="ai-prompt" placeholder="e.g. Luxury perfume product photo, studio lighting" disabled></div>
<div class="grid g3">
<div class="card"><h3>AI Image Generator</h3><p>Text-to-image and image-to-image with style presets and history.</p><p style="margin-top:12px"><span class="pill amber">API not connected</span></p></div>
<div class="card"><h3>Background Remover</h3><p>Transparent PNG output with before/after preview.</p><p style="margin-top:12px"><span class="pill amber">API not connected</span></p></div>
<div class="card"><h3>Image Upscaler</h3><p>2× and 4× enhancement with detail recovery.</p><p style="margin-top:12px"><span class="pill amber">API not connected</span></p></div>
<div class="card"><h3>AI Photo Enhancer</h3><p>Lighting, colour and sharpness enhancement.</p><p style="margin-top:12px"><span class="pill amber">API not connected</span></p></div>
<div class="card"><h3>Video Generator</h3><p>Short-form video creation from prompts and images.</p><p style="margin-top:12px"><span class="pill amber">API not connected</span></p></div>
<div class="card"><h3>Text to Speech</h3><p>Voiceovers for videos, ads and presentations.</p><p style="margin-top:12px"><span class="pill amber">API not connected</span></p></div>
</div>
<div class="card" style="margin-top:20px"><h3>AI Credits</h3><p>When a provider is connected, usage is metered per tool. Plans: Starter 50 credits · Creator 250 · Professional 1,000 · Elite unlimited fair-use. Admins control pricing and per-user limits.</p><p style="margin-top:12px"><a class="btn sm ghost" href="admin/admin.html">Configure in Admin</a></p></div>
</div>

<div class="ws-actions">
<button class="btn sm" id="ws-process">Process Image</button>
<button class="btn sm ghost" id="ws-save">Save to Projects</button>
<button class="btn sm ghost" id="ws-download">Download</button>
<span class="small muted">Image tools run locally in your browser.</span>
</div>
</main>
<aside class="ws-settings">
<h3>Settings</h3>
<div class="field"><label class="f">AI model</label><select class="input" disabled><option>Connect a provider to enable models</option></select></div>
<div class="field"><label class="f">Output width (px)</label><input class="input" type="number" id="ws-w" value="1200"></div>
<div class="field"><label class="f">Format</label><select class="input" id="ws-fmt"><option value="image/png">PNG</option><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select></div>
<div class="field"><label class="f">Quality</label><input class="input" type="range" id="ws-q" min="0.3" max="1" step="0.05" value="0.9"></div>
<div class="field"><label class="f">Variations</label><select class="input" disabled><option>Available with AI provider</option></select></div>
<p class="small muted">Settings apply to the Image Editor. AI generation settings unlock when a provider is connected.</p>
</aside>
</div></div></section>
"""

# ---------------- LIBRARY ----------------
res_all = "".join(resource_card(r) for r in D["resources"])
lib_body = phead("Design Assets","PNG, vector & template library","5,300 searchable Creative Hub design resources with real SVG/PNG downloads. Type any word — Islamic, wedding, logo, car — and matching resources appear instantly.") + f"""
<section class="sec"><div class="wrap">
<div class="trend lib-quick" id="lib-quick"><span>Popular:</span><button class="chip" data-lib-tag="islamic">Islamic</button><button class="chip" data-lib-tag="wedding">Wedding</button><button class="chip" data-lib-tag="logo">Logo</button><button class="chip" data-lib-tag="car">Car</button><button class="chip" data-lib-tag="background">Background</button><button class="chip" data-lib-tag="social media">Social Media</button><button class="chip" data-lib-tag="nature">Nature</button><button class="chip" data-lib-tag="food">Food</button><button class="chip" data-lib-tag="template">Templates</button><button class="chip" data-lib-tag="business card">Business Cards</button><button class="chip" data-lib-tag="flyer">Flyers</button><button class="chip" data-lib-tag="mockup">Mockups</button><button class="chip" data-lib-tag="resume">Resumes</button></div>
<div id="lib-cat-rows"></div>
<div class="between" style="margin:8px 0 14px"><div><h2 style="margin:0">All downloads</h2><p class="muted small" style="margin:4px 0 0">Latest graphic assets — templates, vectors, PNGs and mockups with format and size on every card.</p></div></div>
<div class="stock-layout">
<aside class="filter-box">
<h3>File Type</h3><div class="chips col" id="lib-chips">
<button class="chip on" data-lib-filter="All">All</button><button class="chip" data-lib-filter="PNG">PNG</button><button class="chip" data-lib-filter="Vector">Vector</button><button class="chip" data-lib-filter="Template">Templates</button>
</div>
<h3>Categories</h3><div id="lib-cats" class="filter-list"></div>
<h3>Styles</h3><div id="lib-styles" class="filter-list"></div>
<h3>Your Library</h3><label class="check"><input type="checkbox" id="lib-favonly"> Favourites only</label>
</aside>
<div>
<div class="toolbar"><input class="input grow" id="lib-search" placeholder="Search 5,300 resources…">
<select class="input" id="lib-sort" style="max-width:180px"><option value="featured">Featured</option><option value="az">Title A–Z</option><option value="za">Title Z–A</option><option value="type">File type</option></select>
<div class="chips"><button class="chip on" data-lib-view="grid">Grid</button><button class="chip" data-lib-view="compact">Compact</button></div></div>
<p class="muted small" id="lib-count" style="margin:6px 0 18px"></p>
<div class="grid g3" id="lib-grid"></div>
<p class="center" style="margin-top:28px"><button class="btn ghost" id="lib-more">Load More Resources</button></p>
<div class="notice" style="margin-top:26px"><b>Licensing:</b> downloads on this demo build are Creative Hub-generated sample assets. Production uploads keep licence and source records per asset in the admin panel, and downloads follow each asset's licence.</div>
</div></div></div></section>
"""

# ---------------- FONTS ----------------
def font_card(f):
    slug = f["name"].replace(" ", "+")
    return f'''<div class="font-card reveal" data-cat="{f["cat"]}" data-search-item>
<div class="between"><b>{f["name"]}</b><span class="pill">{f["cat"]}</span></div>
<div class="font-prev" style="font-family:{f["family"]}">Creative Hub Creative</div>
<p class="small muted">{f["licence"]} · via Google Fonts</p>
<p style="margin-top:12px"><a class="btn sm ghost" href="https://fonts.google.com/specimen/{slug}" target="_blank" rel="noopener">Download Font</a>
<button class="btn sm ghost" data-fav="{f["name"]} font">♡ Save</button></p></div>'''
font_cards = "".join(font_card(f) for f in D["fonts"])
fonts_body = phead("Fonts","Discover the Perfect Font","Explore beautiful typefaces for logos, branding, social media, packaging, websites and creative projects.") + f"""
<section class="sec"><div class="wrap">
<div class="font-hero-search"><input class="input" id="font-search" placeholder="Search fonts by name, style or category…"></div>
<div class="trend font-tags"><span>Trending:</span><button class="chip" data-font-tag="script">Script</button><button class="chip" data-font-tag="display">Display</button><button class="chip" data-font-tag="bold">Bold</button><button class="chip" data-font-tag="logo">Logo</button><button class="chip" data-font-tag="serif">Serif</button><button class="chip" data-font-tag="monospace">Monospace</button><button class="chip" data-font-tag="handwritten">Handwritten</button><button class="chip" data-font-tag="posters">Posters</button><button class="chip" data-font-tag="arabic">Arabic</button><button class="chip" data-font-tag="urdu">Urdu</button></div>
<div class="preview-bar">
<input class="input grow" id="font-text" placeholder="Type your own text to preview fonts..." value="The quick brown fox jumps over the lazy dog">
<input class="input" type="range" id="font-size" min="18" max="64" value="34" style="max-width:150px" aria-label="Preview size">
<div class="chips"><button class="chip on" data-case="normal">Aa</button><button class="chip" data-case="upper">AA</button><button class="chip" data-case="lower">aa</button></div>
<div class="chips"><button class="chip on" data-bg="light">Light</button><button class="chip" data-bg="dark">Dark</button><button class="chip" data-bg="check">Checker</button></div>
<button class="btn sm ghost" id="font-reset">Reset</button>
</div>
<div class="between" style="margin:8px 0 14px"><div><h2 style="margin:0">All downloads</h2><p class="muted small" style="margin:4px 0 0">Latest graphic assets — templates, vectors, PNGs and mockups with format and size on every card.</p></div></div>
<div class="stock-layout">
<aside class="filter-box font-side" id="font-side">
<button class="btn sm ghost font-close" id="font-filter-close">Close filters</button>
<h3>Font Style</h3><div class="chips col" id="font-chips">
<button class="chip on" data-font-filter="All">All Fonts</button><button class="chip" data-font-filter="Sans Serif">Sans Serif</button><button class="chip" data-font-filter="Serif">Serif</button><button class="chip" data-font-filter="Display">Display</button><button class="chip" data-font-filter="Script">Script</button><button class="chip" data-font-filter="Handwritten">Handwritten</button><button class="chip" data-font-filter="Monospace">Monospace</button><button class="chip" data-font-filter="Arabic">Arabic &amp; Urdu</button>
</div>
<h3>Properties</h3>
<label class="check"><input type="checkbox" data-prop="variable"> Variable</label>
<label class="check"><input type="checkbox" data-prop="italic"> Italic</label>
<label class="check"><input type="checkbox" data-prop="bold"> Bold</label>
<label class="check"><input type="checkbox" data-prop="light"> Light</label>
<label class="check"><input type="checkbox" data-prop="black"> Black</label>
<h3>Language</h3><div id="font-lang" class="filter-list">
<button class="fbtn on" data-val="All">All languages</button><button class="fbtn" data-val="English">English</button><button class="fbtn" data-val="Arabic">Arabic</button><button class="fbtn" data-val="Urdu">Urdu</button><button class="fbtn" data-val="Multilingual">Multilingual</button>
</div>
<h3>Usage</h3><div id="font-usage" class="filter-list">
<button class="fbtn on" data-val="All">All uses</button><button class="fbtn" data-val="Logo">Logo</button><button class="fbtn" data-val="Branding">Branding</button><button class="fbtn" data-val="Headlines">Headlines</button><button class="fbtn" data-val="Posters">Posters</button><button class="fbtn" data-val="Social Media">Social Media</button><button class="fbtn" data-val="Packaging">Packaging</button><button class="fbtn" data-val="Editorial">Editorial</button><button class="fbtn" data-val="Web Design">Web Design</button><button class="fbtn" data-val="Body Text">Body Text</button>
</div>
<h3>Your Fonts</h3>
<label class="check"><input type="checkbox" id="font-favonly"> Favourites only</label>
<p class="small muted" id="font-dl-count">0 downloads recorded</p>
<h3>Recently Previewed</h3><div id="font-recent" class="chips"></div>
<h3>Licence</h3><p class="small muted">Open-licence fonts via Google Fonts. Downloads open the official font page — confirm the licence there before commercial use.</p>
</aside>
<div>
<div class="toolbar"><button class="btn sm ghost font-open" id="font-filter-open">Filters</button><p class="muted small grow" id="font-count" style="margin:0">Loading fonts…</p>
<select class="input" id="font-sort" style="max-width:190px"><option value="featured">Featured</option><option value="az">Alphabetical A–Z</option><option value="za">Alphabetical Z–A</option><option value="styles">Most styles</option></select>
<div class="chips"><button class="chip on" data-view="grid">Grid</button><button class="chip" data-view="list">List</button></div></div>
<div class="grid g3" id="font-grid"></div>
<p class="center" style="margin-top:28px"><button class="btn ghost" id="font-more">Load More Fonts</button></p>
<div class="notice" style="margin-top:26px"><b>Licence note:</b> fonts are served by Google Fonts under their open licences. Always confirm the licence on the font page before commercial use.</div>
</div></div></div>
<div id="compare-tray" class="compare-tray" style="display:none"></div>
</section>
"""

# ---------------- BUILDERS ----------------
builders_body = phead("Builders","CV, portfolio & website builders","Create a professional CV with print/PDF output, or generate a complete website and export it as a real ZIP file.") + """
<section class="sec"><div class="wrap"><div data-tabs>
<div class="tabs"><button class="tab on">CV &amp; Portfolio Builder</button><button class="tab">AI Website Builder</button></div>

<div class="panel on"><div class="tool-grid">
<div class="cv-templates"><h3>Choose a CV template</h3><div class="grid g4" id="cv-tpl-grid"></div></div>
<form class="work" id="cv-form"><h3>Your details</h3><p class="muted small">Only information you enter is used — nothing is invented. Missing fields are flagged in the preview.</p>
<div class="field" style="margin-top:14px"><label class="f">Full name</label><input class="input" id="cv-name" placeholder="e.g. Syed Mahmood Shah"></div>
<div class="field"><label class="f">Profession / title</label><input class="input" id="cv-role" placeholder="e.g. Graphic Designer"></div>
<div class="field"><label class="f">Contact line</label><input class="input" id="cv-contact" placeholder="email · phone · city"></div>
<div class="field"><label class="f">Summary</label><textarea class="input" id="cv-summary" rows="3" placeholder="Short professional summary"></textarea></div>
<div class="field"><label class="f">Experience</label><textarea class="input" id="cv-exp" rows="4" placeholder="Role — Company — Years"></textarea></div>
<div class="field"><label class="f">Education</label><input class="input" id="cv-edu" placeholder="Degree — Institute"></div>
<div class="field"><label class="f">Skills (comma separated)</label><input class="input" id="cv-skills" placeholder="Logo Design, Branding, Photoshop"></div>
<div class="chips"><button class="btn sm" type="button" id="cv-print">Print / Save PDF</button><button class="btn sm ghost" type="button" id="cv-dl">Download HTML</button></div>
</form>
<div><div class="cv-sheet" id="cv-sheet"></div></div>
</div></div>

<div class="panel" id="website"><div class="tool-grid">
<form class="work" id="wb-form"><h3>Business details</h3><p class="muted small">The builder assembles a responsive website from your details and exports a genuine ZIP with HTML, CSS, JS and a README.</p>
<div class="field" style="margin-top:14px"><label class="f">Business name</label><input class="input" id="wb-name" value="My Business"></div>
<div class="field"><label class="f">Headline</label><input class="input" id="wb-tag" value="Welcome to our studio"></div>
<div class="field"><label class="f">About text</label><textarea class="input" id="wb-about" rows="3">We help brands grow with professional design and reliable service.</textarea></div>
<div class="field"><label class="f">Services (one per line)</label><textarea class="input" id="wb-services" rows="4">Logo Design
Brand Identity
Social Media Design</textarea></div>
<div class="field"><label class="f">Contact</label><input class="input" id="wb-contact" value="hello@example.com"></div>
<div class="field"><label class="f">Brand colour</label><input type="color" id="wb-color" value="#7047EB"></div>
<button class="btn" type="button" id="wb-zip">Download Website ZIP</button>
</form>
<div class="work"><h3>Live preview</h3><div id="wb-preview"></div></div>
</div></div>

</div></div></section>
"""

# ---------------- MARKETPLACE ----------------
def job_card(j):
    pill = "green" if j["status"]=="Open" else "amber"
    return f'''<div class="card reveal" data-cat="{j["cat"]}" data-search-item><div class="between"><h3>{j["title"]}</h3><span class="pill {pill}">{j["status"]}</span></div>
<p>{j["desc"]}</p><div class="meta"><span>{j["cat"]}</span><span>Budget: {j["budget"]}</span></div>
<button class="btn sm ghost" data-proposal="{j["title"]}">Send Proposal</button></div>'''
job_cards = "".join(job_card(j) for j in D["jobs"])
market_body = phead("Design Marketplace","Designers meet clients","Public designer profiles, project listings and proposals. Payments activate only through a compliant provider — never simulated escrow.") + f"""
<section class="sec"><div class="wrap">
<div class="sec-head left"><span class="eyebrow">Designers</span><h2>Featured designers</h2></div>
<div class="grid g4">{des4}</div>
<div class="sec-head left" style="margin-top:56px"><span class="eyebrow">Projects</span><h2>Open jobs</h2></div>
<div class="grid g2" data-search-scope>{job_cards}</div>
<div class="tool-grid" style="margin-top:40px">
<form class="work" id="job-form"><h3>Post a job</h3>
<div class="field" style="margin-top:12px"><label class="f">Job title</label><input class="input" id="job-title" required></div>
<div class="field"><label class="f">Category</label><select class="input" id="job-cat"><option>Branding</option><option>Social Media</option><option>Web Design</option><option>Packaging</option><option>Print</option></select></div>
<div class="field"><label class="f">Budget</label><input class="input" id="job-budget" placeholder="$100–$300"></div>
<div class="field"><label class="f">Description</label><textarea class="input" id="job-desc" rows="3"></textarea></div>
<button class="btn sm" type="submit">Post Job</button></form>
<div class="work"><h3>Your posted jobs</h3><div id="my-jobs" class="grid" style="margin-top:12px"></div></div>
</div></div></section>
"""

# ---------------- COMMUNITY ----------------
community_body = phead("Community","The designer community","Profiles, discussions and chat. Real-time messaging activates with the backend service; this preview stores messages locally in your browser.") + """
<section class="sec"><div class="wrap"><div class="tool-grid">
<div>
<div class="card"><div class="row"><div class="avatar">C</div><div><h3 style="margin:0" data-user-name>Guest</h3><p class="small muted">Creative Hub member</p></div></div>
<p style="margin-top:14px"><a class="btn sm ghost" href="login.html">Login / Register</a> <button class="btn sm ghost" data-logout>Logout</button></p></div>
<div class="card" style="margin-top:18px"><h3>Community guidelines</h3><p>Be respectful, share original work, no spam or fraud. Reported content is reviewed by moderators; accounts can be warned, restricted or suspended after review.</p></div>
<div class="card" style="margin-top:18px"><h3>Highlights</h3><p>Weekly design challenges, portfolio reviews and tutorial sessions run inside the community feed.</p></div>
</div>
<div class="work"><h3>Community chat <span class="pill amber">Local preview</span></h3>
<div class="chat-box" id="chat-box" style="margin:14px 0"></div>
<form id="chat-form" class="row"><input class="input" id="chat-text" placeholder="Write a message…" required><button class="btn sm" type="submit">Send</button></form>
<p class="small muted" style="margin-top:10px">Group chat (max 8), voice messages and calls arrive with the real-time backend phase.</p></div>
</div></div></section>
"""

# ---------------- EARN ----------------
def task_card(t):
    return f'''<div class="card reveal"><span class="pill">{t["cat"]}</span><h3 style="margin-top:10px">{t["title"]}</h3>
<div class="meta"><span>Reward: {t["reward"]}</span><span>{t["slots"]} slots</span><span>Deadline: {t["deadline"]}</span></div>
<p class="small muted">Proof required: {t["proof"]}</p>
<p style="margin-top:12px"><button class="btn sm" data-apply="{t["title"]}">Apply</button></p></div>'''
task_cards = "".join(task_card(t) for t in D["tasks"])
earn_body = phead("Earn & Grow","Online earning centre","Internal Creative Hub tasks plus a verified external directory. We never invent jobs or earnings — every external listing shows its verification status.") + f"""
<section class="sec"><div class="wrap">
<div class="sec-head left"><span class="eyebrow">Internal Tasks</span><h2>Available tasks</h2></div>
<div class="grid g2">{task_cards}</div>
<div class="card" style="margin-top:26px"><h3>My tasks</h3><div id="my-tasks" style="margin-top:10px"></div></div>
<div class="sec-head left" style="margin-top:56px"><span class="eyebrow">External Directory</span><h2>Third-party opportunities</h2></div>
<div class="notice warn"><b>Verification policy:</b> external platforms are listed only after verification of their official website, eligibility and payment terms. Listings pending verification are not shown as available work. Rewards shown as points are Creative Hub loyalty points, not cash.</div>
<div class="grid g3" style="margin-top:22px">
<div class="card"><h3>Typing &amp; Data Entry</h3><p>Directory category — verified listings appear here after review.</p><p style="margin-top:10px"><span class="pill grey">Verification pending</span></p></div>
<div class="card"><h3>Website &amp; App Testing</h3><p>Directory category — verified listings appear here after review.</p><p style="margin-top:10px"><span class="pill grey">Verification pending</span></p></div>
<div class="card"><h3>Research &amp; Surveys</h3><p>Directory category — verified listings appear here after review.</p><p style="margin-top:10px"><span class="pill grey">Verification pending</span></p></div>
</div></div></section>
"""

# ---------------- REWARDS ----------------
rewards_body = phead("Referral & Rewards","Share Creative Hub, earn points","Referral rewards are linked to genuine qualifying activity. Points redeem for templates, AI credits and discounts — points are not cash.") + """
<section class="sec"><div class="wrap"><div class="grid g2">
<div class="work"><h3>Your referral link</h3><p class="muted small">Code: <b id="ref-code">—</b></p>
<div class="field" style="margin-top:12px"><input class="input" id="ref-link" readonly></div>
<div id="ref-qr" style="margin-top:10px"></div></div>
<div class="work"><h3>Points wallet</h3><p class="stat"><b id="points-balance">0 pts</b></p>
<div id="wallet-tx" style="margin-top:10px"></div>
<h3 style="margin-top:20px">Redeem points</h3><div class="chips" style="margin-top:10px"><a class="btn sm ghost" href="library.html">Premium templates</a><a class="btn sm ghost" href="studio.html">AI credits</a><a class="btn sm ghost" href="fonts.html">Premium fonts</a></div></div>
</div>
<div class="grid g4" style="margin-top:22px">
<div class="card center"><h3>Starter</h3><p>Join and earn your first points.</p></div>
<div class="card center"><h3>Creator</h3><p>Unlock template discounts.</p></div>
<div class="card center"><h3>Professional</h3><p>Bonus AI credits monthly.</p></div>
<div class="card center"><h3>Elite</h3><p>Priority marketplace visibility.</p></div>
</div></div></section>
"""

# ---------------- BLOG ----------------
def post_card(p, i):
    return f'''<div class="card reveal" data-cat="{p["cat"]}" data-search-item><span class="pill">{p["cat"]}</span>
<h3 style="margin-top:10px">{p["title"]}</h3><p>{p["body"][:110]}…</p>
<div class="between" style="margin-top:14px"><span class="small muted">{p["mins"]} min read</span><button class="btn sm ghost" data-post="{i}">Read Article</button></div></div>'''
post_cards = "".join(post_card(p, i) for i, p in enumerate(D["posts"]))
blog_body = phead("Blog & Tutorials","Learn, design, grow","Tutorials and guides on branding, typography, tools and freelancing.").replace('class="page-hero cine-hero"','class="page-hero cine-hero blog-hero"') + f"""
<section class="sec blog-white"><div class="wrap"><div data-search-scope>
<div class="toolbar"><input class="input" style="max-width:320px" placeholder="Search articles…" data-live-search></div>
<div class="grid g2">{post_cards}</div></div></div></section>
"""

# ---------------- CONTACT ----------------
svc_opts = "".join(f'<option>{s["name"]}</option>' for s in D["services"])
contact_body = phead("Contact Us","Tell us about your project","Send an enquiry or request a quotation. Messages are stored for the admin team.") + f"""
<section class="sec"><div class="wrap"><div class="tool-grid">
<form class="work" data-store="enquiries" data-done="Enquiry sent. We will reply soon!"><h3>Project enquiry</h3>
<div class="field" style="margin-top:14px"><label class="f">Name</label><input class="input" name="name" required></div>
<div class="field"><label class="f">Email</label><input class="input" type="email" name="email" required></div>
<div class="field"><label class="f">Phone</label><input class="input" name="phone"></div>
<div class="field"><label class="f">Service</label><select class="input" name="service" id="service-select">{svc_opts}</select></div>
<div class="field"><label class="f">Message</label><textarea class="input" name="message" rows="4" required></textarea></div>
<button class="btn" type="submit">Send Enquiry</button></form>
<div>
<div class="card"><h3>WhatsApp</h3><p>Fastest response for project questions.</p><p style="margin-top:12px"><a class="btn sm" data-wa href="#" target="_blank" rel="noopener">Chat on WhatsApp</a></p></div>
<div class="card" style="margin-top:18px"><h3>Working hours</h3><p>Monday–Saturday, 9:00–21:00 (Dubai time). Enquiries outside hours are answered the next working day.</p></div>
<div class="card" style="margin-top:18px"><h3>FAQ</h3><p><b>How fast is delivery?</b><br>Most logo projects: 3–5 days. Websites: 1–3 weeks depending on scope.</p><p style="margin-top:10px"><b>Do you provide source files?</b><br>Yes — print-ready and editable source files are included.</p></div>
</div></div></div></section>
"""

# ---------------- LOGIN ----------------
login_body = """
<section class="auth-split">
<div class="auth-media" id="auth-media">
<div class="auth-slide on" data-t="From idea to final design" data-s="Generate, edit and refine visuals with professional control."><video src="assets/img/clip-hero.mp4" muted loop playsinline autoplay></video></div>
<div class="auth-slide" data-t="Motion that sells the story" data-s="Cinematic clips and campaign visuals, made in one workspace."><video src="assets/img/clip-motorcycle.mp4" muted loop playsinline></video></div>
<div class="auth-slide" data-t="Product shots with presence" data-s="Turn a simple product photo into a campaign-ready scene."><video src="assets/img/clip-car.mp4" muted loop playsinline></video></div>
<div class="auth-slide" data-t="Brands built to be remembered" data-s="Logos, fonts and layouts that stay consistent everywhere."><img src="assets/img/case-magazine.jpg" alt="Creative Hub brand work"></div>
<div class="auth-slide" data-t="Create in 3D and beyond" data-s="Explore new dimensions for products, spaces and stories."><img src="assets/img/panel-3d.jpg" alt="Creative Hub 3D work"></div>
<div class="auth-media-cap"><h2 id="auth-cap-t">From idea to final design</h2><p id="auth-cap-s">Generate, edit and refine visuals with professional control.</p>
<div class="auth-media-tabs"><span class="on">IMAGE</span><span>VIDEO</span><span>PRODUCT</span><span>BRAND</span><span>3D</span></div></div>
</div>
<div class="auth-panel">
<p class="auth-top">Don't have an account? <button type="button" class="auth-link" id="auth-signup-link">Sign up</button></p>
<div class="auth-panel-in">
<div class="auth-logo-big">C</div>
<h1>Welcome to Creative Hub</h1>
<button class="provider-btn" type="button" data-provider="Google"><span class="gmark">G</span> Continue with Google</button>
<button class="provider-btn" type="button" data-provider="Apple"> Continue with Apple</button>
<button class="provider-btn" type="button" data-provider="Microsoft"> Continue with Microsoft</button>
<button class="provider-btn" type="button" id="auth-email-btn">✉ Continue with email</button>
<button class="provider-btn" type="button" data-provider="SSO"> Continue with SSO</button>
<p class="auth-status" id="provider-status">Google, Apple, Microsoft and SSO activate after their OAuth providers are connected. Email login below works in this preview.</p>
<div id="email-auth" hidden>
<div data-tabs>
<div class="tabs"><button class="tab on">Login</button><button class="tab" id="auth-reg-tab">Register</button></div>
<div class="panel on"><form class="work" id="login-form"><h3>Welcome back</h3>
<div class="field" style="margin-top:14px"><label class="f">Email</label><input class="input" type="email" id="li-email" required></div>
<div class="field"><label class="f">Password</label><input class="input" type="password" id="li-pass" required></div>
<button class="btn block" type="submit">Login</button></form></div>
<div class="panel"><form class="work" id="reg-form"><h3>Create account</h3>
<div class="field" style="margin-top:14px"><label class="f">Full name</label><input class="input" id="reg-name" required></div>
<div class="field"><label class="f">Username</label><input class="input" id="reg-user" required></div>
<div class="field"><label class="f">Email</label><input class="input" type="email" id="reg-email" required></div>
<div class="field"><label class="f">Password</label><input class="input" type="password" id="reg-pass" required></div>
<div class="field"><label class="f">I am a…</label><select class="input" id="reg-type"><option>Graphic Designer</option><option>Web Designer</option><option>Illustrator</option><option>Video Editor</option><option>Content Writer</option><option>Business Owner</option><option>Client</option><option>General User</option></select></div>
<button class="btn block" type="submit">Create Account</button>
<p class="small muted" style="margin-top:10px">Preview accounts are stored locally in this browser. Production launch uses secure server authentication with email verification.</p></form></div>
</div></div>
<p class="auth-note">Create. Design. Connect. Grow.</p>
</div></div>
</section>
"""

# ---------------- LEGAL ----------------
legal_body = phead("Legal & Policies","Trust, privacy and terms","Plain-language summaries for the Creative Hub platform. Final legal text is confirmed before production launch.") + """
<section class="sec"><div class="wrap" style="max-width:820px">
<div class="card"><h3>Privacy Policy</h3><p>We collect only the information needed to run your account and deliver services. Private documents, identity files and conversations are never published. You may request access to or deletion of your data, subject to lawful retention.</p></div>
<div class="card" style="margin-top:16px"><h3>Terms &amp; Conditions</h3><p>Use Creative Hub lawfully and respectfully. Fraud, spam, harassment and infringement lead to warnings, restrictions or suspension after review.</p></div>
<div class="card" style="margin-top:16px"><h3>Resource Licensing</h3><p>Each resource carries its own licence and source record. Use downloads only within that licence; sample assets are marked as samples.</p></div>
<div class="card" style="margin-top:16px"><h3>Earning Disclaimer</h3><p>Creative Hub does not guarantee income. External opportunities vary by country and eligibility, and listings are shown only after verification. Loyalty points are not cash.</p></div>
<div class="card" style="margin-top:16px"><h3>Referral Programme Terms</h3><p>Commissions apply only to genuine qualifying transactions, with anti-fraud checks and transparent statements. Paid membership is never required to participate.</p></div>
<div class="card" style="margin-top:16px"><h3>Copyright &amp; Takedown</h3><p>Rights holders may report infringing content for review and removal. Repeat infringement ends account access.</p></div>
<div class="card" style="margin-top:16px"><h3>Cookie &amp; Data Retention</h3><p>Essential storage keeps you signed in and remembers preferences. Moderation records are retained under the published retention policy and applicable law.</p></div>
</div></section>
"""

projects_body = phead("Projects","Your creative projects","Create projects, save creations from the studio, and organise reference images. This preview stores projects locally in your browser; production sync uses the connected database.") + """
<section class="sec"><div class="wrap">
<div class="toolbar"><input class="input grow" id="proj-name" placeholder="New project name…"><button class="btn" id="proj-create">Create Project</button></div>
<div class="grid g3" id="projects-grid"></div>
<div class="notice" style="margin-top:26px"><b>Local workspace:</b> projects and uploaded reference images are saved in this browser only until the production database is connected.</div>
</div></section>
"""

illusion_body = phead("Illusion","Change what's in your video","Upload a video, add a reference image, and create a new version — free in your browser. Full AI character swap activates when a video AI provider is connected.") + """
<section class="sec"><div class="wrap"><div class="sec-head"><h2>See Illusion in motion</h2><p>Real clips from the Creative Hub studio. Your own results export as WebM from the tool below.</p></div>
<div class="grid g3">
<div class="card"><video src="assets/img/clip-motorcycle.mp4" muted loop playsinline autoplay style="width:100%;height:220px;object-fit:cover;border-radius:12px"></video><h3>Motion scenes</h3><p>Give moving footage a new cinematic look.</p></div>
<div class="card"><video src="assets/img/clip-car.mp4" muted loop playsinline autoplay style="width:100%;height:220px;object-fit:cover;border-radius:12px"></video><h3>Product films</h3><p>Restyle product shots with a reference look.</p></div>
<div class="card"><video src="assets/img/clip-film.mp4" muted loop playsinline autoplay style="width:100%;height:220px;object-fit:cover;border-radius:12px"></video><h3>Film sets</h3><p>Match colour and mood from a reference frame.</p></div>
</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Before and after</h2><p>Drag the slider to compare the original frame with the reference look. Full AI character swap activates when a video AI provider is connected.</p></div>
<div class="ba-slider"><img src="assets/img/case-car.jpg" alt="Original frame"><img class="ba-after" src="assets/img/filmset.jpg" alt="Reference look"><input type="range" min="0" max="100" value="50" aria-label="Compare before and after"></div>
</div></section>
<section class="sec"><div class="wrap"><div class="ws">
<aside class="ws-side">
<h3>How it works</h3>
<p class="small muted">1. Upload your video<br>2. Add a reference image (character, outfit, product or look)<br>3. Choose Creative or Precision, then generate your version</p>
<h3 style="margin-top:20px">Modes</h3>
<p class="small muted"><b>Creative</b> — the new look applies to the whole video.<br><br><b>Precision</b> — the look applies only between your start and end times.</p>
<h3 style="margin-top:20px">Status</h3>
<p class="small muted">Browser Illusion runs locally and is free for everyone. True AI character replacement needs a connected video model — connect one in the <a href="admin/admin.html" style="text-decoration:underline">admin panel</a>.</p>
</aside>
<main class="ws-main"><div class="work">
<h3>Illusion Studio</h3>
<div class="grid g2" style="gap:14px;margin-top:14px">
<div><label class="f">Your video (MP4/WebM, up to 30s)</label><input class="input" type="file" id="il-video-file" accept="video/*"></div>
<div><label class="f">Reference image</label><input class="input" type="file" id="il-ref-file" accept="image/*"></div>
</div>
<div class="field" style="margin-top:14px"><label class="f">Prompt (optional caption)</label><input class="input" id="il-prompt" placeholder="e.g. New look: purple studio style"></div>
<div class="grid g3" style="gap:10px">
<div><label class="f">Mode</label><select class="input" id="il-mode"><option value="creative">Creative — whole video</option><option value="precision">Precision — time range</option></select></div>
<div><label class="f">Start (sec)</label><input class="input" type="number" id="il-start" value="0" min="0" step="0.5"></div>
<div><label class="f">End (sec)</label><input class="input" type="number" id="il-end" value="5" min="0" step="0.5"></div>
<div><label class="f">Look intensity</label><input class="input" type="range" id="il-intensity" min="0" max="1" step="0.05" value="0.55"></div>
<div><label class="f">Reference overlay</label><label class="check"><input type="checkbox" id="il-overlay" checked> Show reference in corner</label></div>
<div><label class="f">Output</label><select class="input" id="il-size"><option value="720">720p</option><option value="480">480p Draft</option><option value="1080">1080p</option></select></div>
</div>
<video id="il-video" style="display:none" muted playsinline></video>
<canvas class="preview" id="il-canvas" width="1280" height="720" style="width:100%;margin-top:16px"></canvas>
<div class="progress" style="margin-top:12px"><i id="il-progress" style="width:0%"></i></div>
<p class="small muted" id="il-status" style="margin-top:8px">Upload a video to begin. Processing happens on your device — nothing is uploaded to a server.</p>
<div class="chips" style="margin-top:14px"><button class="btn sm" id="il-generate">Generate Version</button><button class="btn sm ghost hidden" id="il-download">Download Video</button></div>
</div></main>
<aside class="ws-settings">
<h3>Reference</h3>
<img id="il-ref-preview" alt="Reference preview" style="width:100%;border-radius:12px;display:none">
<p class="small muted" id="il-ref-note">Your reference image preview will appear here. Its colours guide the new look.</p>
<h3 style="margin-top:20px">Free for everyone</h3>
<p class="small muted">No credits are charged for Browser Illusion. Export is WebM video you can share or convert anywhere.</p>
</aside>
</div></div></section>
<section class="sec alt"><div class="wrap">
<div class="sec-head left"><span class="eyebrow">Use cases</span><h2>Ask for the change, get your version</h2></div>
<div class="grid g3">
<div class="card"><h3>Change the look</h3><p>Apply a reference image's colour mood across your whole clip.</p></div>
<div class="card"><h3>Product moments</h3><p>Use Precision mode to highlight a product shot at the exact moment.</p></div>
<div class="card"><h3>Outfit & style tests</h3><p>Preview new colour directions before a full reshoot.</p></div>
</div>
<div class="card" style="margin-top:22px"><h3>Questions</h3>
<p><b>Is it free?</b><br>Yes — Browser Illusion runs on your device at no cost.</p>
<p style="margin-top:10px"><b>Does it swap characters with AI?</b><br>Not yet. Real AI character replacement needs a connected video model (admin panel). Until then, Illusion applies reference-guided looks and overlays locally — no fake results.</p>
<p style="margin-top:10px"><b>Which videos can I use?</b><br>Your own footage, or videos you have the rights to use. Keep clips under 30 seconds for smooth processing.</p></div>
</div></section>
"""


pricing_body = phead("Pricing","Start free. Upgrade when ready.","Paid plans are not active until payments, credits and cloud providers are connected. No fake prices are shown.") + """
<section class="sec"><div class="wrap"><div class="grid g4">
<div class="card"><span class="pill green">Active</span><h3>Free</h3><div class="price">€0<span>/month</span></div><p>Browser tools, library previews, font downloads, local projects and builders.</p><a class="btn sm" href="studio.html">Start Free</a></div>
<div class="card"><span class="pill amber">Checkout soon</span><h3>Creator</h3><div class="price">€6<span>/month</span></div><p>Cloud credits and expanded storage when checkout opens.</p><ul class="mg-feats"><li>✓ Everything in Free</li><li>✓ Cloud AI credits when checkout opens</li><li>✓ Expanded project storage</li><li>✓ Website builder ZIP exports</li><li>✓ CV and portfolio builder</li><li>✓ Priority feature access</li><li class="no">✗ Team workspaces</li><li class="no">✗ Admin controls</li></ul></div>
<div class="card"><span class="pill amber">Checkout soon</span><h3>Professional</h3><div class="price">€27<span>/month</span></div><p>Advanced workflows when checkout opens.</p></div>
<div class="card"><span class="pill amber">Checkout soon</span><h3>Team</h3><div class="price">€66<span>/month</span></div><p>Shared workspaces when checkout opens.</p></div>
</div><p class="notice" style="margin-top:22px">Administrators manage plan status from the admin panel. Subscriptions open only when payment integration is live.</p></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Compare plans in detail</h2><p>Every plan starts with the same Creative Hub tools. Paid features unlock when checkout and cloud providers go live.</p></div>
<div class="card" style="overflow-x:auto"><table class="cmp-table"><thead><tr><th>Feature</th><th>Free</th><th>Creator</th><th>Professional</th><th>Team</th></tr></thead><tbody>
<tr><td>Stock library previews & downloads</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>Font studio & direct font downloads</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>Logo maker & image tools</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>CV & website builders</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>Illusion video studio (local)</td><td>✓</td><td>✓</td><td>✓</td><td>✓</td></tr>
<tr><td>Cloud AI credits</td><td>—</td><td>Soon</td><td>Soon</td><td>Soon</td></tr>
<tr><td>Expanded project storage</td><td>Local</td><td>Soon</td><td>Soon</td><td>Soon</td></tr>
<tr><td>Team workspaces</td><td>—</td><td>—</td><td>Soon</td><td>Soon</td></tr>
<tr><td>Admin controls</td><td>—</td><td>—</td><td>Soon</td><td>Soon</td></tr>
<tr><td>Priority support</td><td>—</td><td>—</td><td>Soon</td><td>Soon</td></tr>
</tbody></table></div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Pricing questions</h2></div><div class="grid g2">
<div class="card"><h3>Can I start free?</h3><p>Yes. The Free plan is active now with browser tools, library previews, font downloads, local projects and builders.</p></div>
<div class="card"><h3>When do paid plans open?</h3><p>Paid plans open when payment checkout and cloud providers are connected. Until then they stay clearly marked Checkout soon.</p></div>
<div class="card"><h3>What are cloud credits?</h3><p>Credits meter connected AI provider usage per tool. They activate only with a live provider connection.</p></div>
<div class="card"><h3>Can teams share projects?</h3><p>Team workspaces and shared projects arrive with the database connection and the Team plan.</p></div>
</div></div></section>
"""

help_body = phead("Help Centre","Get help with Creative Hub","Guides for tools, downloads, projects, accounts and support.") + """
<section class="sec"><div class="wrap"><div class="grid g3">
<div class="card"><h3>Tools</h3><p>Open Studio for browser tools and provider status.</p><a class="btn sm ghost" href="studio.html">Open Studio</a></div>
<div class="card"><h3>Downloads</h3><p>Library and font downloads include licence notes where relevant.</p><a class="btn sm ghost" href="library.html">Open Library</a></div>
<div class="card"><h3>Support</h3><p>Contact Creative Hub for account, project or service help.</p><a class="btn sm ghost" href="contact.html">Contact</a></div>
</div></div></section>
"""

docs_body = phead("Documentation","Creative Hub documentation","Route map, integration status and developer notes for the Creative Hub platform.") + """
<section class="sec"><div class="wrap"><div class="grid g3">
<div class="card"><h3>Route Map</h3><p>Every public Creative Hub route in one place.</p><a class="btn sm ghost" href="sitemap.html">View Sitemap</a></div>
<div class="card"><h3>API Status</h3><p>Public API access opens after provider keys and endpoints are live.</p><a class="btn sm ghost" href="api.html">API Status</a></div>
<div class="card"><h3>Model Status</h3><p>See which AI capabilities are active or waiting for providers.</p><a class="btn sm ghost" href="models.html">Model Status</a></div>
</div></div></section>
"""

api_body = phead("API","Creative Hub API status","The public API is not connected yet. This page will publish endpoints only when they are live.") + """
<section class="sec"><div class="wrap"><div class="grid g3">
<div class="card"><span class="pill amber">Coming soon</span><h3>Image API</h3><p>Generation and editing endpoints after provider connection.</p></div>
<div class="card"><span class="pill amber">Coming soon</span><h3>Video API</h3><p>Video generation and transformation endpoints after provider connection.</p></div>
<div class="card"><span class="pill amber">Coming soon</span><h3>Audio API</h3><p>Speech and sound endpoints after provider connection.</p></div>
</div></div></section>
"""

models_body = phead("AI Models","AI model status","Creative Hub lists only real availability. Cloud providers are marked not connected until keys are added in admin.") + """
<section class="sec"><div class="wrap"><div class="grid g3">
<div class="card"><span class="pill green">Active</span><h3>Browser Engine</h3><p>Canvas image tools, logo maker, local Illusion, QR and palette tools.</p><a class="btn sm ghost" href="studio.html">Open Tools</a></div>
<div class="card"><span class="pill amber">Not connected</span><h3>Cloud Image</h3><p>Text-to-image, upscaling and background removal after provider connection.</p></div>
<div class="card"><span class="pill amber">Not connected</span><h3>Cloud Video / Audio / 3D</h3><p>Generation tools activate after the matching providers are connected.</p></div>
</div></div></section>
"""

sitemap_body = phead("Sitemap","Creative Hub sitemap","Every public Creative Hub route.") + """
<section class="sec"><div class="wrap"><div class="grid g3">
<div class="card"><h3>Create</h3><p><a href="studio.html">Studio</a><br><a href="illusion.html">Illusion</a><br><a href="projects.html">Projects</a><br><a href="builders.html">Builders</a></p></div>
<div class="card"><h3>Stock</h3><p><a href="library.html">Library</a><br><a href="fonts.html">Fonts</a><br><a href="portfolio.html">Portfolio</a><br><a href="blog.html">Blog</a></p></div>
<div class="card"><h3>Platform</h3><p><a href="pricing.html">Pricing</a><br><a href="models.html">Models</a><br><a href="api.html">API</a><br><a href="help.html">Help</a><br><a href="docs.html">Docs</a></p></div>
</div></div></section>
"""


PAGES = {
 "index.html": page("index.html","Home","Creative Hub — AI-powered graphic designer digital hub, creative marketplace and earning platform.", home_body),
 "about.html": page("about.html","About Us","About Creative Hub Creative Hub.", about_body),
 "services.html": page("services.html","Services","Professional graphic design services at Creative Hub.", services_body),
 "portfolio.html": page("portfolio.html","Portfolio","Creative Hub design portfolio.", portfolio_body),
 "studio.html": page("studio.html","AI Creative Studio","Working creative tools and AI integrations at Creative Hub.", studio_body, '<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>'),
 "library.html": page("library.html","Resource Library","PNG, vector and template library at Creative Hub.", lib_body),
 "fonts.html": page("fonts.html","Free Fonts","Font library with live preview at Creative Hub.", fonts_body, '<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>'),
 "builders.html": page("builders.html","Builders","CV builder and website generator with ZIP export at Creative Hub.", builders_body, '<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>'),
 "marketplace.html": page("marketplace.html","Marketplace","Design marketplace at Creative Hub.", market_body),
 "community.html": page("community.html","Community","Creative Hub designer community.", community_body),
 "earn.html": page("earn.html","Earn & Grow","Earning centre at Creative Hub.", earn_body),
 "rewards.html": page("rewards.html","Referral & Rewards","Referral rewards and points wallet at Creative Hub.", rewards_body, '<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>'),
 "blog.html": page("blog.html","Blog & Tutorials","Design tutorials and guides at Creative Hub.", blog_body),
 "contact.html": page("contact.html","Contact Us","Contact Creative Hub for design services.", contact_body),
 "login.html": page("login.html","Login","Login or register at Creative Hub.", login_body),
 "legal.html": page("legal.html","Legal & Policies","Creative Hub privacy, terms and licensing.", legal_body),
 "projects.html": page("projects.html","Projects","Creative Hub projects workspace.", projects_body),
 "illusion.html": page("illusion.html","Illusion","Creative Hub Illusion video studio.", illusion_body),
 "pricing.html": page("pricing.html","Pricing","Creative Hub pricing and plan status.", pricing_body),
 "help.html": page("help.html","Help Centre","Creative Hub help centre.", help_body),
 "docs.html": page("docs.html","Documentation","Creative Hub documentation.", docs_body),
 "api.html": page("api.html","API","Creative Hub API status.", api_body),
 "models.html": page("models.html","AI Models","Creative Hub AI model status.", models_body),
 "sitemap.html": page("sitemap.html","Sitemap","Creative Hub sitemap.", sitemap_body),
}
for name, html in PAGES.items():
    open(os.path.join(ROOT, name), "w", encoding="utf-8").write(html)

open(os.path.join(ROOT, "icon.svg"), "w", encoding="utf-8").write(
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7047EB"/><stop offset="1" stop-color="#19C8D8"/></linearGradient></defs><rect width="100" height="100" rx="22" fill="url(#g)"/><text x="50" y="68" font-family="Arial" font-size="54" font-weight="bold" fill="#fff" text-anchor="middle">N</text></svg>')
open(os.path.join(ROOT, "manifest.webmanifest"), "w", encoding="utf-8").write(json.dumps({
 "name":"Creative Hub Creative Hub","short_name":"Creative Hub","start_url":"index.html","display":"standalone",
 "background_color":"#0D1020","theme_color":"#101426","icons":[{"src":"icon.svg","sizes":"any","type":"image/svg+xml"}]}, indent=2))
open(os.path.join(ROOT, "sw.js"), "w", encoding="utf-8").write(
 'const C="creative-hub-v1";self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(["index.html","assets/style.css","assets/app.js","assets/data.js"])).catch(()=>{}))});'
 'self.addEventListener("fetch",e=>{e.respondWith(fetch(e.request).catch(()=>caches.match(e.request)))})')
urls = "".join(f"<url><loc>https://weavers2025ai-glitch.github.io/nexora/{n}</loc></url>" for n in PAGES)
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
 '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+urls+"</urlset>")
open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write("User-agent: *\nAllow: /\nSitemap: https://weavers2025ai-glitch.github.io/nexora/sitemap.xml\n")
open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write("""# Creative Hub Creative Hub

AI-powered graphic designer digital hub — Phase 1 front-end.

## What works now (browser-side)
- Premium responsive UI with light/dark mode and PWA shell
- Resource library with real SVG/PNG downloads, search and filters
- Font library with live preview (Google Fonts, licences listed)
- Creative tools: image compressor/converter, template logo maker (SVG export),
  content generator, attention heatmap (prediction), palette, QR, DPI, CMYK
- CV builder with print/PDF and HTML download
- Website builder with live preview and genuine ZIP export
- Local demo auth, marketplace jobs/proposals, earn tasks, referral points wallet
- Admin panel at `admin/admin.html` (password `admin1234`): settings, content
  editing, enquiries, users, integration status, backup export/import

## Integration pending (needs server + API keys)
Cloud AI image generation, background removal, upscaling, real-time chat/calls,
phone OTP, payments/escrow and the production database. These are clearly marked
in the UI and configured from the admin panel — nothing is faked.

## Run
Open `index.html` in a browser, or serve the folder with any static host.
Regenerate pages after editing `build.py` with `python3 build.py`.
""")
print("Pages written:", len(PAGES))

# ---------------- ADMIN PANEL ----------------
ADMIN_HTML = """<!DOCTYPE html>
<html lang="en" data-theme="light"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Admin — Creative Hub</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/style.css?v=1">
<style>
.admin-shell{display:grid;grid-template-columns:250px 1fr;min-height:100vh}
.side{background:var(--navy);color:#c6cbe8;padding:22px 16px;position:sticky;top:0;height:100vh;overflow:auto}
.side a{display:block;padding:10px 12px;border-radius:10px;font-weight:600;font-size:14px;color:#c6cbe8}
.side a:hover,.side a.on{background:rgba(255,255,255,.09);color:#fff}
.main{padding:26px;max-width:1100px;width:100%;margin:0 auto}
.view{display:none}.view.on{display:block}
.login-wrap{min-height:100vh;display:grid;place-items:center;padding:20px}
@media(max-width:820px){.admin-shell{grid-template-columns:1fr}.side{position:static;height:auto}}
</style></head><body>
<div id="login" class="login-wrap"><form class="work" id="login-form" style="width:min(420px,100%)">
<a class="logo" href="../index.html"><span class="logo-mark">C</span><span>CREATIVE HUB<small>ADMIN</small></span></a>
<h3 style="margin:18px 0 6px">Super Admin Login</h3><p class="muted small">Demo gate for the Phase 1 preview. Production uses Supabase Auth with role checks.</p>
<div class="field" style="margin-top:14px"><label class="f">Password</label><input class="input" type="password" id="pw" required></div>
<button class="btn block" type="submit">Open Admin Panel</button><p class="small" id="login-err" style="color:#dc2626;margin-top:10px"></p></form></div>

<div id="panel" class="admin-shell hidden">
<aside class="side"><a class="logo" href="../index.html" style="color:#fff;margin-bottom:20px"><span class="logo-mark">C</span><span>CREATIVE HUB<small style="color:#9aa1cf">SUPER ADMIN</small></span></a>
<a href="#" data-view="overview" class="on">Overview</a><a href="#" data-view="enquiries">Enquiries</a><a href="#" data-view="users">Users</a>
<a href="#" data-view="resources">Resources</a><a href="#" data-view="integrations">AI Integrations</a><a href="#" data-view="content">Content Editor</a>
<a href="#" data-view="moderation">Moderation</a><a href="#" data-view="settings">Settings</a><a href="#" data-view="backup">Backup</a>
<p style="margin-top:20px"><a href="../index.html">← View site</a></p></aside>
<main class="main">
<div class="view on" id="v-overview"><h2>Overview</h2><p class="muted">Phase 1 preview data (this browser). Production analytics read from the database.</p>
<div class="grid g4" style="margin-top:20px">
<div class="card stat"><span class="muted">Enquiries</span><b id="st-enq">0</b></div>
<div class="card stat"><span class="muted">Local users</span><b id="st-users">0</b></div>
<div class="card stat"><span class="muted">Downloads</span><b id="st-dl">0</b></div>
<div class="card stat"><span class="muted">Task applications</span><b id="st-tasks">0</b></div></div>
<div class="card" style="margin-top:20px"><h3>Integration status</h3><div id="int-status"></div></div></div>

<div class="view" id="v-enquiries"><h2>Enquiries</h2><div class="card" style="margin-top:16px;overflow:auto"><table><thead><tr><th>Date</th><th>Name</th><th>Email</th><th>Service</th><th>Message</th></tr></thead><tbody id="enq-rows"></tbody></table></div></div>
<div class="view" id="v-users"><h2>Users</h2><div class="card" style="margin-top:16px;overflow:auto"><table><thead><tr><th>Name</th><th>Username</th><th>Email</th><th>Type</th></tr></thead><tbody id="user-rows"></tbody></table></div></div>
<div class="view" id="v-resources"><h2>Resources</h2><p class="muted">Catalogue is managed in <code>assets/data.js</code> for the preview; production uploads go to Supabase Storage with licence records.</p><div class="card" style="margin-top:16px"><div id="res-list"></div></div></div>

<div class="view" id="v-integrations"><h2>AI Integrations</h2><p class="muted">Provider names are saved here. API keys belong in server environment variables — never in the browser.</p>
<div class="card" style="margin-top:16px"><div id="int-rows"></div>
<button class="btn sm" id="int-save" style="margin-top:14px">Save Providers</button></div></div>

<div class="view" id="v-content"><h2>Content Editor</h2><p class="muted">Edits apply to the live preview immediately (stored in this browser). Production publishing writes to the database with version history.</p>
<div class="card" style="margin-top:16px"><div class="field"><label class="f">Hero headline</label><input class="input" id="c-hero-title"></div>
<div class="field"><label class="f">Hero subtext</label><textarea class="input" id="c-hero-sub" rows="3"></textarea></div>
<button class="btn sm" id="c-save">Publish to Preview</button></div></div>

<div class="view" id="v-moderation"><h2>Moderation</h2><p class="muted">Community messages stored in this browser. Production moderation restricts private-conversation access to reported cases with audit logging.</p>
<div class="card" style="margin-top:16px"><div id="mod-list"></div></div></div>

<div class="view" id="v-settings"><h2>Settings</h2><div class="card" style="margin-top:16px">
<div class="field"><label class="f">WhatsApp number (international, digits only)</label><input class="input" id="s-wa"></div>
<div class="field"><label class="f">WhatsApp default message</label><input class="input" id="s-wa-msg"></div>
<button class="btn sm" id="s-save">Save Settings</button></div></div>

<div class="view" id="v-backup"><h2>Backup &amp; Restore</h2><div class="card" style="margin-top:16px">
<p>Export all preview data (enquiries, users, settings, content) as JSON, or restore from a previous export.</p>
<p style="margin-top:14px"><button class="btn sm" id="b-export">Export Backup</button>
<label class="btn sm ghost">Import Backup<input type="file" id="b-import" accept="application/json" class="hidden"></label></p></div></div>
</main></div>
<div class="toast" id="toast"></div>
<script src="../assets/data.js?v=1"></script>
<script>
function g(k,f){try{var v=localStorage.getItem("nx_"+k);return v?JSON.parse(v):f}catch(e){return f}}
function s(k,v){localStorage.setItem("nx_"+k,JSON.stringify(v))}
function esc(x){return String(x==null?"":x).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function toast(m){var t=document.getElementById("toast");t.textContent=m;t.classList.add("show");setTimeout(function(){t.classList.remove("show")},2800)}
var INT=[["Image Generation","AI_IMAGE"],["Background Removal","BG_REMOVE"],["Image Upscaler","UPSCALER"],["Text AI","AI_TEXT"],["SMS OTP","SMS"],["Payments","STRIPE"],["Database (Supabase)","SUPABASE"]];
function renderInt(){var saved=g("integrations",{});document.getElementById("int-rows").innerHTML=INT.map(function(x){return '<div class="kv"><span><b>'+x[0]+'</b><br><input class="input" style="margin-top:6px;max-width:280px" data-int="'+x[1]+'" placeholder="Provider name" value="'+esc(saved[x[1]]||"")+'"></span><span class="pill amber">Not connected</span></div>'}).join("");document.getElementById("int-status").innerHTML=INT.map(function(x){return '<div class="kv"><span>'+x[0]+'</span><span class="pill amber">Not connected</span></div>'}).join("")}
function render(){var enq=g("enquiries",[]),users=g("users",[]),dl=g("downloads",[]),tasks=g("taskApps",[]);
document.getElementById("st-enq").textContent=enq.length;document.getElementById("st-users").textContent=users.length;
document.getElementById("st-dl").textContent=dl.length;document.getElementById("st-tasks").textContent=tasks.length;
document.getElementById("enq-rows").innerHTML=enq.length?enq.map(function(e){return "<tr><td>"+esc((e.at||"").slice(0,10))+"</td><td>"+esc(e.name)+"</td><td>"+esc(e.email)+"</td><td>"+esc(e.service)+"</td><td>"+esc(e.message)+"</td></tr>"}).join(""):'<tr><td colspan="5">No enquiries yet.</td></tr>';
document.getElementById("user-rows").innerHTML=users.length?users.map(function(u){return "<tr><td>"+esc(u.name)+"</td><td>"+esc(u.username)+"</td><td>"+esc(u.email)+"</td><td>"+esc(u.type)+"</td></tr>"}).join(""):'<tr><td colspan="4">No local users yet.</td></tr>';
var D=(typeof NEXORA_DATA!=="undefined")?NEXORA_DATA:{};
document.getElementById("res-list").innerHTML=(D.resources||[]).map(function(r){return '<div class="kv"><span>'+esc(r.title)+'</span><span class="pill">'+esc(r.type)+'</span></div>'}).join("");
var chat=g("chat",[]);document.getElementById("mod-list").innerHTML=chat.length?chat.map(function(m){return '<div class="kv"><span><b>'+esc(m.from)+'</b> — '+esc(m.text)+'</span><span class="small muted">'+esc(new Date(m.at).toLocaleString())+'</span></div>'}).join(""):"<p>No messages yet.</p>";
var c=g("content",{});document.getElementById("c-hero-title").value=c["hero-title"]||"";document.getElementById("c-hero-sub").value=c["hero-sub"]||"";
var st=g("settings",{whatsapp:"971582145708",waMsg:"Hello Creative Hub, I need design help."});document.getElementById("s-wa").value=st.whatsapp;document.getElementById("s-wa-msg").value=st.waMsg;
renderInt()}
document.querySelectorAll("[data-view]").forEach(function(a){a.addEventListener("click",function(e){e.preventDefault();document.querySelectorAll("[data-view]").forEach(function(x){x.classList.remove("on")});a.classList.add("on");document.querySelectorAll(".view").forEach(function(v){v.classList.remove("on")});document.getElementById("v-"+a.getAttribute("data-view")).classList.add("on")})});
document.getElementById("login-form").addEventListener("submit",function(e){e.preventDefault();if(document.getElementById("pw").value==="admin1234"){sessionStorage.setItem("nx_admin","1");document.getElementById("login").classList.add("hidden");document.getElementById("panel").classList.remove("hidden");render()}else{document.getElementById("login-err").textContent="Wrong password."}});
if(sessionStorage.getItem("nx_admin")==="1"){document.getElementById("login").classList.add("hidden");document.getElementById("panel").classList.remove("hidden");render()}
document.getElementById("int-save").addEventListener("click",function(){var o={};document.querySelectorAll("[data-int]").forEach(function(i){o[i.getAttribute("data-int")]=i.value});s("integrations",o);toast("Providers saved. Add keys in server env to activate.")});
document.getElementById("c-save").addEventListener("click",function(){var c=g("content",{});c["hero-title"]=document.getElementById("c-hero-title").value;c["hero-sub"]=document.getElementById("c-hero-sub").value;s("content",c);toast("Published to preview")});
document.getElementById("s-save").addEventListener("click",function(){s("settings",{whatsapp:document.getElementById("s-wa").value.replace(/[^0-9]/g,""),waMsg:document.getElementById("s-wa-msg").value});toast("Settings saved")});
document.getElementById("b-export").addEventListener("click",function(){var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(k.indexOf("nx_")===0)o[k]=localStorage.getItem(k)}var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify(o,null,2)],{type:"application/json"}));a.download="creative-hub-backup.json";a.click()});
document.getElementById("b-import").addEventListener("change",function(){var f=this.files[0];if(!f)return;f.text().then(function(t){var o=JSON.parse(t);Object.keys(o).forEach(function(k){if(k.indexOf("nx_")===0)localStorage.setItem(k,o[k])});render();toast("Backup restored")})});
</script></body></html>
"""
open(os.path.join(ROOT, "admin", "admin.html"), "w", encoding="utf-8").write(ADMIN_HTML)
print("Admin written")
