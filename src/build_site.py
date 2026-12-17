#!/usr/bin/env python3
"""Generates the multi-page pedper.com site into ../docs/ (run: python3 src/build_site.py)."""
import os, urllib.parse, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

OUT = os.path.join(ROOT, 'docs')
J = 'https://pedagogicalperspective.com/index.php/pub/'
A = 'assets/'

# ---------------------------------------------------------------- CSS
css = open(os.path.join(HERE, 'base.css')).read()
for a, b in [('svg.logo{display:block;height:auto}', 'img.logo{display:block;height:auto}'),
             ('.nav .home svg', '.nav .home img'), ('.hero-mark svg', '.hero-mark img'),
             ('.jcover .hd svg', '.jcover .hd img'), ('.jcover .art svg', '.jcover .art img'),
             ('.foot-main .home svg', '.foot-main .home img')]:
    assert a in css, a
    css = css.replace(a, b)
css += r'''
/* ---------- shared additions ---------- */
.traits{grid-template-columns:repeat(4,1fr)}
.btn-outline{border:1.5px solid var(--lav);color:var(--dark)}
.btn-outline:hover{border-color:var(--dark)}
nav a.active{color:var(--brand);font-weight:600}
nav a.active:not(.btn){box-shadow:inset 0 -2px 0 var(--lav)}
nav a.btn.active{color:#fff;background:var(--dark);box-shadow:0 0 0 3px var(--lav-l)}
.facts{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:22px;padding-top:18px;border-top:1px solid var(--gray)}
.facts dt,.indexed span,.commit span,.eyebrow{display:block;font-size:.7rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--lav)}
.facts dd{font-size:.95rem;font-weight:500;margin-top:2px}
.indexed{margin-top:16px;font-size:.86rem;color:var(--muted);line-height:1.7}
a.pol{color:inherit;display:block}
.commit{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:22px}
.commit div{background:var(--soft);border-radius:12px;padding:18px 22px;font-size:.92rem;font-weight:500;color:var(--dark)}
.c-card dd.addr{font-size:.92rem;line-height:1.5}
.more{margin-top:28px}
.link{font-weight:600;display:inline-flex;gap:8px;align-items:center}
.link:hover{color:var(--dark)}

/* ---------- sub pages ---------- */
.page-hero{position:relative;overflow:hidden;background:var(--night);background-image:var(--iso),radial-gradient(600px 360px at 85% 30%,rgb(110 82 163 / .55),transparent 70%);color:#fff;padding:64px 0 70px}
.page-hero::after{content:"";position:absolute;right:0;top:0;width:200px;height:200px;background:linear-gradient(225deg,rgb(166 140 200 / .35) 0 50%,transparent 50%)}
.page-hero .wrap{position:relative;z-index:1}
.crumbs{font-size:.8rem;color:var(--lav)}
.crumbs a{color:#D9D0F5}
.crumbs a:hover{color:#fff}
.page-hero h1{color:#fff;font-size:clamp(2rem,4.2vw,3rem);font-weight:700;margin-top:14px;letter-spacing:-.01em}
.page-hero p{color:#D9D0F5;font-size:1.1rem;max-width:720px;margin-top:16px}
.page-hero .bar{width:64px;height:4px;background:var(--lav);border-radius:2px;margin-top:24px}
.sub-sec{padding:80px 0}
.sub-sec.alt{background:var(--soft);background-image:var(--iso)}
.sub-sec h2{margin-top:16px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}
.prose p{color:var(--muted);margin-top:14px}
.prose p:first-child{margin-top:0}
.prose strong{color:var(--ink)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:36px}
.cards.c2{grid-template-columns:repeat(2,1fr)}
.cards.c4{grid-template-columns:repeat(4,1fr)}
.card{background:#fff;border:1px solid var(--gray);border-radius:14px;padding:26px 24px}
.card h3{color:var(--night)}
.card p{color:var(--muted);font-size:.93rem;margin-top:8px}
.card .ic{width:46px;height:46px;border-radius:12px;background:var(--lav-l);display:grid;place-items:center;margin-bottom:16px}
.card svg{width:24px;height:24px;fill:none;stroke:var(--dark);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.checks{list-style:none;margin-top:18px;display:grid;gap:12px}
.checks li{position:relative;padding-left:32px;color:var(--muted)}
.checks li::before{content:"";position:absolute;left:0;top:3px;width:20px;height:20px;border-radius:50%;background:var(--lav-l) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M6 10.5l2.5 2.5L14 7.5' fill='none' stroke='%234A2E83' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/100% no-repeat}
.checks li strong{color:var(--ink)}
.checks.no li::before{background:#FBECEC url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M7 7l6 6M13 7l-6 6' fill='none' stroke='%23B03A3A' stroke-width='1.8' stroke-linecap='round'/%3E%3C/svg%3E") center/100% no-repeat}
table.spec{width:100%;border-collapse:collapse;margin-top:28px;background:#fff;border:1px solid var(--gray);border-radius:14px;overflow:hidden;font-size:.95rem}
table.spec th,table.spec td{text-align:left;padding:14px 20px;border-bottom:1px solid var(--gray);vertical-align:top}
table.spec tr:last-child th,table.spec tr:last-child td{border-bottom:0}
table.spec th{width:34%;font-weight:600;color:var(--dark);background:var(--soft)}
table.spec thead th{background:var(--dark);color:#fff;font-size:.75rem;letter-spacing:.14em;text-transform:uppercase;width:auto}
table.spec td{color:var(--ink)}
.timeline{list-style:none;margin-top:36px;position:relative;padding-left:28px}
.timeline::before{content:"";position:absolute;left:7px;top:6px;bottom:6px;width:2px;background:linear-gradient(var(--dark),var(--lav))}
.timeline li{position:relative;padding:0 0 26px}
.timeline li::before{content:"";position:absolute;left:-28px;top:4px;width:16px;height:16px;border-radius:50%;background:#fff;border:3px solid var(--dark)}
.timeline li.now::before{background:var(--dark);box-shadow:0 0 0 5px var(--lav-l)}
.timeline b{display:block;color:var(--night);font-size:1.05rem}
.timeline span{color:var(--muted);font-size:.93rem}
.steps{list-style:none;counter-reset:s;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:36px}
.steps li{counter-increment:s;background:#fff;border:1px solid var(--gray);border-radius:14px;padding:24px 22px;position:relative}
.steps li::before{content:counter(s);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--dark);color:#fff;font-weight:700;font-size:.9rem;margin-bottom:14px}
.steps b{display:block;color:var(--night)}
.steps em{display:inline-block;font-style:normal;font-size:.72rem;font-weight:700;letter-spacing:.06em;color:var(--dark);background:var(--lav-l);border-radius:99px;padding:3px 10px;margin-top:8px}
.steps p{color:var(--muted);font-size:.9rem;margin-top:8px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}
.chips span{font-size:.82rem;font-weight:500;background:#fff;border:1px solid var(--gray);border-radius:99px;padding:7px 14px;color:var(--ink)}
.chips.lav span{background:var(--lav-l);border-color:transparent;color:var(--dark)}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:36px}
.kpi{background:#fff;border:1px solid var(--gray);border-radius:14px;padding:24px;text-align:center}
.kpi b{display:block;font-size:2rem;font-weight:700;color:var(--dark);line-height:1.1}
.kpi span{font-size:.78rem;font-weight:600;color:var(--muted);letter-spacing:.06em}
.issues{list-style:none;margin-top:28px;display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.issues a{display:flex;justify-content:space-between;gap:16px;align-items:center;background:#fff;border:1px solid var(--gray);border-radius:12px;padding:16px 20px;color:var(--ink);transition:border-color .2s}
.issues a:hover{border-color:var(--lav)}
.issues b{color:var(--night);font-weight:600}
.issues small{display:block;color:var(--muted);font-size:.84rem}
.issues .tag{white-space:nowrap}
.pgroup{margin-top:56px}
.pgroup:first-of-type{margin-top:8px}
.pgroup-head{display:flex;align-items:baseline;justify-content:space-between;gap:16px;border-bottom:2px solid var(--dark);padding-bottom:12px}
.pgroup-head h2{font-size:1.5rem;margin:0}
.pgroup-head span{font-size:.84rem;color:var(--muted)}
.plist{display:grid;grid-template-columns:repeat(2,1fr);gap:0 40px}
.plist a{display:block;padding:20px 0;border-bottom:1px solid var(--gray);color:inherit}
.plist a:hover h3{color:var(--brand)}
.plist h3{color:var(--night);display:flex;justify-content:space-between;gap:12px}
.plist h3::after{content:"↗";color:var(--lav);font-weight:500}
.plist p{color:var(--muted);font-size:.92rem;margin-top:6px}
.toc{position:sticky;top:100px;background:#fff;border:1px solid var(--gray);border-radius:14px;padding:22px}
.toc a{display:block;padding:7px 0;color:var(--ink);font-size:.92rem;font-weight:500;border-bottom:1px dashed var(--gray)}
.toc a:last-child{border-bottom:0}
.toc a:hover{color:var(--brand)}
.with-toc{display:grid;grid-template-columns:240px 1fr;gap:48px;align-items:start}
.callout{display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;background:var(--night);background-image:var(--iso);color:#fff;border-radius:18px;padding:38px 44px;margin-top:8px}
.callout h3{color:#fff;font-size:1.4rem}
.callout p{color:#D9D0F5;margin-top:6px;max-width:620px}
.people{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:36px}
.person{background:#fff;border:1px solid var(--gray);border-radius:14px;padding:26px}
.person .role{font-size:.7rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--lav)}
.person h3{margin-top:8px;color:var(--night);font-size:1.15rem}
.person p{color:var(--muted);font-size:.92rem;margin-top:6px;line-height:1.6}
.person a{font-weight:600;word-break:break-word}
@media (max-width:960px){
  .traits,.cards,.cards.c2,.cards.c4,.steps,.kpis,.issues,.plist,.people,.two,.with-toc,.facts,.commit{grid-template-columns:1fr}
  .toc{position:static}
  .page-hero{padding:48px 0 54px}
  .sub-sec{padding:60px 0}
  .callout{padding:30px 26px}
  table.spec th{width:40%}
  table.spec th,table.spec td{padding:12px 14px;word-break:break-word;overflow-wrap:anywhere}
  .chips span{white-space:normal}
}
@media (min-width:961px) and (max-width:1180px){.traits,.cards.c4,.steps,.kpis{grid-template-columns:repeat(2,1fr)}}
'''
css += '\n/* ---------- contact (Scitera-style) ---------- */\n.c-head{background:var(--soft);border-bottom:1px solid var(--gray);padding:56px 0 52px}\n.c-head .crumbs{color:var(--muted)}\n.c-head .crumbs a{color:var(--brand)}\n.c-head h1{font-size:clamp(2.2rem,4.4vw,3rem);font-weight:700;color:var(--night);margin-top:12px;letter-spacing:-.01em}\n.c-head p{color:var(--muted);font-size:1.08rem;margin-top:12px;max-width:640px}\n.c-main{padding:64px 0 88px}\n.c-grid{display:grid;grid-template-columns:minmax(260px,.75fr) 1.6fr;gap:28px;align-items:start}\n.c-info dl{display:grid;gap:20px}\n.c-info dt{font-size:.76rem;font-weight:600;color:var(--muted)}\n.c-info dd{font-weight:500;color:var(--ink);margin-top:3px;line-height:1.5;word-break:break-word}\n.c-info dd a{color:var(--ink)}\n.c-info dd a:hover{color:var(--brand)}\n.map{position:relative;margin-top:28px;height:240px;border-radius:14px;background:var(--gray);background-image:var(--iso);overflow:hidden;border:1px solid var(--gray)}\n.map iframe{position:absolute;inset:0;width:100%;height:100%;border:0}\n.map-open{position:absolute;left:12px;top:12px;z-index:2;background:#fff;border-radius:8px;padding:6px 12px;font-size:.8rem;font-weight:600;color:var(--dark);box-shadow:0 2px 8px rgb(40 26 82 / .12)}\n.map-open:hover{color:var(--brand)}\n.map-consent{position:absolute;left:14px;right:14px;bottom:14px}\n.btn-map{font:inherit;font-size:.82rem;font-weight:600;background:#fff;color:var(--ink);border:1px solid var(--line-strong,#83838a);border-radius:8px;padding:8px 14px;cursor:pointer}\n.btn-map:hover{border-color:var(--dark);color:var(--dark)}\n.map-consent small{display:block;margin-top:8px;font-size:.74rem;color:var(--muted)}\n.c-form{background:#fff;border:1px solid var(--gray);border-radius:16px;padding:30px;box-shadow:0 10px 30px -18px rgb(40 26 82 / .25);display:grid;gap:18px}\n.c-form .row2{display:grid;grid-template-columns:1fr 1fr;gap:16px}\n.c-form label{display:grid;gap:7px;font-size:.88rem;font-weight:600;color:var(--ink)}\n.c-form .lt b{color:#C0392B;margin-left:3px;font-weight:600}\n.c-form input,.c-form select,.c-form textarea{font:inherit;font-weight:400;font-size:.93rem;color:var(--ink);background:var(--soft);border:1px solid #D9D3E6;border-radius:8px;padding:11px 13px;width:100%}\n.c-form textarea{resize:vertical;min-height:150px}\n.c-form input:focus,.c-form select:focus,.c-form textarea:focus{outline:2px solid var(--lav);outline-offset:0;border-color:var(--brand);background:#fff}\n.c-count{text-align:right;font-size:.78rem;color:var(--muted);margin-top:-10px}\n.c-err{color:#B03A3A;font-size:.86rem;font-weight:500}\n.c-foot{display:flex;justify-content:space-between;align-items:center;gap:18px;flex-wrap:wrap;margin-top:6px}\n.c-foot p{font-size:.86rem;color:var(--muted);max-width:420px}\n.c-foot .btn svg{margin-right:2px}\n@media (max-width:960px){.c-grid,.c-form .row2{grid-template-columns:1fr}.c-head{padding:40px 0 36px}.c-main{padding:40px 0 60px}.c-form{padding:22px}}\n'
os.makedirs(OUT + '/assets', exist_ok=True)
import shutil
for _f in ['pedper-logo-yatay-renkli.svg', 'pedper-logo-yatay-beyaz.svg', 'pedper-sembol-beyaz.svg', 'pedper-sembol-renkli.svg']:
    shutil.copy(os.path.join(ROOT, 'brand', 'logo', _f), os.path.join(OUT, 'assets', _f))
open(OUT + '/assets/style.css', 'w').write(css)

# ---------------------------------------------------------------- icons
IC = {
 'book': '<svg viewBox="0 0 32 32"><path d="M16 8c-3.5-2-8-3-13-2v19c5-1 9.5 0 13 2 3.5-2 8-3 13-2V6c-5-1-9.5 0-13 2z"/><path d="M16 8v19"/></svg>',
 'shield': '<svg viewBox="0 0 32 32"><path d="M16 3l11 4v8c0 7-5 12-11 14C10 27 5 22 5 15V7z"/><path d="M11 16l4 4 7-8"/></svg>',
 'scale': '<svg viewBox="0 0 32 32"><path d="M16 5v22M8 27h16M5 11h22M9 11l-4 8a4 4 0 0 0 8 0zM23 11l-4 8a4 4 0 0 0 8 0z"/></svg>',
 'globe': '<svg viewBox="0 0 32 32"><circle cx="16" cy="16" r="12"/><path d="M4 16h24M16 4c-5 4-5 20 0 24M16 4c5 4 5 20 0 24"/></svg>',
 'lock': '<svg viewBox="0 0 32 32"><rect x="6" y="14" width="20" height="14" rx="2"/><path d="M11 14V9a5 5 0 0 1 9.6-2"/></svg>',
 'eye': '<svg viewBox="0 0 32 32"><path d="M4 16s4-8 12-8 12 8 12 8-4 8-12 8S4 16 4 16z"/><path d="M6 26L26 6"/></svg>',
 'spark': '<svg viewBox="0 0 32 32"><path d="M16 4l2.5 7.5L26 14l-7.5 2.5L16 24l-2.5-7.5L6 14l7.5-2.5z"/><path d="M25 22l1 3 3 1-3 1-1 3-1-3-3-1 3-1z"/></svg>',
 'undo': '<svg viewBox="0 0 32 32"><path d="M6 16a10 10 0 1 0 3-7.1M6 5v6h6"/></svg>',
 'mail': '<svg viewBox="0 0 32 32"><rect x="4" y="7" width="24" height="18" rx="2"/><path d="M4 9l12 9 12-9"/></svg>',
 'server': '<svg viewBox="0 0 32 32"><rect x="5" y="5" width="22" height="9" rx="2"/><rect x="5" y="18" width="22" height="9" rx="2"/><path d="M10 9.5h.01M10 22.5h.01"/></svg>',
 'link': '<svg viewBox="0 0 32 32"><path d="M13 19l6-6M11 14l-3 3a5 5 0 0 0 7 7l3-3M21 18l3-3a5 5 0 0 0-7-7l-3 3"/></svg>',
 'archive': '<svg viewBox="0 0 32 32"><rect x="4" y="6" width="24" height="6" rx="1.5"/><path d="M6 12v13a1 1 0 0 0 1 1h18a1 1 0 0 0 1-1V12M13 17h6"/></svg>',
 'feed': '<svg viewBox="0 0 32 32"><path d="M6 6a20 20 0 0 1 20 20M6 13a13 13 0 0 1 13 13"/><circle cx="7" cy="25" r="1.5"/></svg>',
 'pen': '<svg viewBox="0 0 32 32"><path d="M20 5l7 7L12 27H5v-7z"/><path d="M17 8l7 7"/></svg>',
 'search': '<svg viewBox="0 0 32 32"><circle cx="14" cy="14" r="9"/><path d="M21 21l7 7"/></svg>',
 'child': '<svg viewBox="0 0 32 32"><circle cx="16" cy="8" r="4"/><path d="M9 28v-8l-3-4 4-3h12l4 3-3 4v8"/></svg>',
 'target': '<svg viewBox="0 0 32 32"><circle cx="16" cy="16" r="12"/><circle cx="16" cy="16" r="7"/><circle cx="16" cy="16" r="2"/></svg>',
 'leaf': '<svg viewBox="0 0 32 32"><path d="M6 26C6 12 14 6 27 5c-1 13-7 21-21 21z"/><path d="M6 26l11-11"/></svg>',
 'free': '<svg viewBox="0 0 32 32"><circle cx="16" cy="16" r="12"/><path d="M11 21L21 11M12 12h.01M20 20h.01"/></svg>',
 'clock': '<svg viewBox="0 0 32 32"><circle cx="16" cy="16" r="12"/><path d="M16 9v7l5 3"/></svg>',
 'doc': '<svg viewBox="0 0 32 32"><path d="M8 4h11l6 6v18H8z"/><path d="M19 4v6h6M12 16h9M12 21h9"/></svg>',
}

def favicon():
    return 'data:image/svg+xml,' + urllib.parse.quote(open(OUT + '/assets/pedper-sembol-renkli.svg').read())

NAV = [('index.html', 'Home'), ('about.html', 'About'), ('journals.html', 'Journals'),
       ('authors.html', 'For Authors'), ('policies.html', 'Policies')]

def head(title, desc, canonical):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://pedper.com/{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="PedPer Publishing">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://pedper.com/{canonical}">
<meta name="theme-color" content="#281A52">
<link rel="icon" type="image/svg+xml" href="assets/pedper-sembol-renkli.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
'''

def header(active):
    items = ''.join(f'<li><a href="{h}"{" class=\"active\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    c = ' active' if active == 'contact.html' else ''
    return f'''</head>
<body>
<header>
  <div class="wrap nav">
    <a href="index.html" class="home" aria-label="PedPer Publishing home"><img class="logo" src="{A}pedper-logo-yatay-renkli.svg" alt="PedPer Publishing" width="170" height="57"></a>
    <nav aria-label="Main">
      <button class="menu-btn" aria-label="Menu" aria-controls="menu" onclick="document.getElementById('menu').classList.toggle('open')">☰</button>
      <ul id="menu">{items}<li><a href="contact.html" class="btn btn-primary{c}">Contact</a></li></ul>
    </nav>
  </div>
</header>
'''

FOOTER = f'''
<footer>
  <div class="wrap">
    <div class="foot-main">
      <div>
        <a href="index.html" class="home" aria-label="PedPer Publishing home"><img class="logo" src="{A}pedper-logo-yatay-beyaz.svg" alt="PedPer Publishing" width="210" height="70"></a>
        <p>Diamond open-access academic publishing in education. PedPer Publishing is a brand of Scitera Information Technologies Ltd., Giresun, Türkiye.</p>
      </div>
      <div>
        <h4>Publisher</h4>
        <ul><li><a href="about.html">About us</a></li><li><a href="journals.html">Journals</a></li><li><a href="authors.html">For authors</a></li><li><a href="policies.html">Policies</a></li><li><a href="contact.html">Contact</a></li></ul>
      </div>
      <div>
        <h4>Pedagogical Perspective</h4>
        <ul><li><a href="https://pedagogicalperspective.com" rel="noopener">Journal website</a></li><li><a href="{J}about/submissions" rel="noopener">Make a submission</a></li><li><a href="{J}about/editorialTeam" rel="noopener">Editorial team</a></li><li><a href="{J}issue/archive" rel="noopener">Archive</a></li><li><a href="mailto:info@pedagogicalperspective.com">info@pedagogicalperspective.com</a></li></ul>
      </div>
    </div>
    <div class="foot-bottom">
      <span>© 2022 PedPer Publishing. Journal content is published under CC BY 4.0 unless otherwise noted.</span>
      <span class="family">Scitera family: <a href="https://scitera.net/" rel="noopener">Scitera</a> · <span class="cur">PedPer Publishing</span> · <a href="https://misanpaige.com" rel="noopener">MisanpAIge</a> · <a href="https://desk-ly.com" rel="noopener">Deskly</a> · <a href="https://basvurum.net" rel="noopener">Başvurum</a></span>
    </div>
  </div>
</footer>
<script>
document.querySelectorAll('#menu a').forEach(a=>a.addEventListener('click',()=>document.getElementById('menu').classList.remove('open')));
</script>
</body>
</html>
'''

def page_hero(crumb, title, lead):
    return f'''<section class="page-hero">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Home</a> / {crumb}</div>
    <h1>{title}</h1>
    <p>{lead}</p>
    <div class="bar"></div>
  </div>
</section>
'''

def label(n, t):
    return f'<div class="label"><i>{n}</i>{t}</div>'

def card(ic, t, p, href=None):
    inner = f'<div class="ic">{IC[ic]}</div><h3>{t}</h3><p>{p}</p>'
    return f'<a class="card pol" href="{href}" rel="noopener">{inner}</a>' if href else f'<div class="card">{inner}</div>'

CTA = f'''<section class="sub-sec" style="padding-top:0">
  <div class="wrap">
    <div class="callout">
      <div><h3>Ready to share your research?</h3><p>Submit to Pedagogical Perspective: diamond open access, double-blind peer review and free language proofreading for accepted manuscripts.</p></div>
      <div class="btns" style="margin-top:0"><a class="btn btn-white" href="{J}about/submissions" rel="noopener">Make a submission →</a><a class="btn btn-ghost" href="authors.html">Author information</a></div>
    </div>
  </div>
</section>
'''

ORG_LD = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"PedPer Publishing","url":"https://pedper.com/","logo":"https://pedper.com/assets/pedper-logo-yatay-renkli.svg","email":"info@scitera.net","telephone":"+90 454 502 28 29","address":{"@type":"PostalAddress","streetAddress":"Pazarsuyu Village, 2nd Organized Industrial Zone, 4th Street, Building No. 5, Giresun Technology Development Zone, Ground Floor, Office Z12","addressLocality":"Giresun","addressCountry":"TR"},"publishingPrinciples":"https://pedper.com/policies.html","parentOrganization":{"@type":"Organization","name":"Scitera Information Technologies Ltd.","url":"https://scitera.net/"}}
</script>
'''

def write(name, title, desc, body, extra_head=''):
    html = head(title, desc, '' if name == 'index.html' else name) + extra_head + header(name) + '<main>\n' + body + '</main>\n' + FOOTER
    open(f'{OUT}/{name}', 'w').write(html)

# ================================================================ HOME
home = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <div class="kicker">Diamond open-access publishing</div>
      <h1>Open, rigorous scholarship in <span>education.</span></h1>
      <div class="bar"></div>
      <p>PedPer Publishing brings research on pedagogy, teacher education and educational practice to readers worldwide — peer reviewed, free to read and free to publish.</p>
      <div class="btns">
        <a class="btn btn-white" href="journals.html">Explore our journals →</a>
        <a class="btn btn-ghost" href="{J}about/submissions" rel="noopener">Make a submission</a>
      </div>
    </div>
    <div class="hero-mark" aria-hidden="true"><img src="{A}pedper-sembol-beyaz.svg" alt=""></div>
  </div>
</section>

<div class="stats-band">
  <div class="wrap">
    <div class="stats">
      <div class="stat"><b>2022</b><span>Founded</span></div>
      <div class="stat"><b>12</b><span>Issues published</span></div>
      <div class="stat"><b>€0</b><span>APCs &amp; fees</span></div>
      <div class="stat"><b>127</b><span>Articles published</span></div>
    </div>
    <p class="stats-note">Pedagogical Perspective · two regular issues every year since 2022, plus two conference special issues</p>
  </div>
</div>

<section id="about">
  <div class="wrap about">
    <div class="sec-head">
      {label('01', 'About us')}
      <h2>Publishing that serves education research</h2>
      <p class="lead">PedPer Publishing, a brand of Scitera Information Technologies Ltd., is a Türkiye-based academic publisher dedicated to education. We publish diamond open-access journals that welcome diverse disciplinary, theoretical and methodological perspectives, and we hold every title to transparent editorial and ethical standards guided by COPE.</p>
    </div>
    <div class="traits">
      <div class="trait"><div class="ic">{IC['book']}</div><h3>Diamond open access</h3><p>Free to read and free to publish: no APCs, no submission fees. Content is licensed under CC BY 4.0 and authors retain copyright.</p></div>
      <div class="trait"><div class="ic">{IC['shield']}</div><h3>Rigorous review</h3><p>Double-blind peer review by at least two independent reviewers, with iThenticate similarity screening for every submission.</p></div>
      <div class="trait"><div class="ic">{IC['scale']}</div><h3>Editorial independence</h3><p>Publisher and Editor-in-Chief roles are held by different people. The publisher cannot influence or override editorial decisions.</p></div>
      <div class="trait"><div class="ic">{IC['globe']}</div><h3>International reach</h3><p>An editorial team of nearly 50 scholars from 23 countries; every article receives a Crossref DOI and openly harvestable metadata.</p></div>
    </div>
    <div class="more"><a class="link" href="about.html">More about PedPer Publishing →</a></div>
  </div>
</section>

<section id="journals">
  <div class="wrap">
    <div class="sec-head">
      {label('02', 'Our journals')}
      <h2>Journals</h2>
    </div>
    <article class="journal">
      <div class="jcover" aria-hidden="true">
        <div class="hd"><img src="{A}pedper-logo-yatay-renkli.svg" alt=""><small>Vol. 5 · No. 2<br>2026</small></div>
        <h4>Pedagogical<br>Perspective</h4>
        <div class="art"><img src="{A}pedper-sembol-beyaz.svg" alt=""></div>
      </div>
      <div>
        <h3>Pedagogical Perspective</h3>
        <div class="meta">
          <span class="tag">eISSN 2822-4841</span>
          <span class="tag">Biannual · March &amp; October</span>
          <span class="tag">Double-blind review</span>
          <span class="tag">DOI 10.29329</span>
          <span class="tag">CC BY 4.0</span>
          <span class="tag on">Diamond OA · No APC</span>
        </div>
        <p>An international, open-access journal publishing English-language research and review articles in education. Pedagogical Perspective welcomes qualitative, quantitative, mixed-methods, theoretical and methodological studies that advance educational theory and practice and foster interdisciplinary and international dialogue.</p>
        <dl class="facts">
          <div><dt>Editor-in-Chief</dt><dd>Emrah Akman, Ordu University</dd></div>
          <div><dt>Current issue</dt><dd><a href="{J}issue/view/13" rel="noopener">Vol. 5 No. 2 (2026)</a> · 13 articles from 7 countries</dd></div>
        </dl>
        <div class="indexed"><span>Indexed in</span>ERIH PLUS · H. W. Wilson Education Full Text · EBSCO databases (Education Source, Academic Search, CEEAS, Türkiye Studies Source) · Türk Eğitim İndeksi · MIAR · Google Scholar · Crossref · OpenAlex · Dimensions · ROAD · Ulrichsweb</div>
        <div class="btns" style="margin-top:26px">
          <a class="btn btn-primary" href="journals.html">Journal details →</a>
          <a class="btn btn-outline" href="https://pedagogicalperspective.com" rel="noopener">Visit the journal</a>
        </div>
      </div>
    </article>
    <div class="soon"><div class="plus">+</div><div><strong>More titles coming.</strong> PedPer Publishing is preparing new journals in education and the social sciences. <a href="contact.html">Propose a journal</a>.</div></div>
  </div>
</section>

<section id="policies">
  <div class="wrap">
    <div class="sec-head">
      {label('03', 'Publishing principles')}
      <h2>Policies</h2>
      <p class="lead">These publisher-level principles apply to every PedPer journal. See all of our policies, grouped by topic, on the policies page.</p>
    </div>
    <div class="pol-grid">
      <a class="pol" href="policies.html#access"><div class="ic">{IC['lock']}</div><h3>Open access &amp; copyright</h3><p>Immediate diamond open access under CC BY 4.0. Authors retain copyright; no copyright transfer is required.</p></a>
      <a class="pol" href="policies.html#ethics"><div class="ic">{IC['scale']}</div><h3>Publication ethics</h3><p>Our journals follow COPE guidelines in handling misconduct, conflicts of interest and authorship disputes.</p></a>
      <a class="pol" href="policies.html#editorial"><div class="ic">{IC['eye']}</div><h3>Peer review</h3><p>Double-blind review by at least two independent reviewers, with decisions based solely on scholarly merit.</p></a>
      <a class="pol" href="policies.html#ethics"><div class="ic">{IC['spark']}</div><h3>Generative AI</h3><p>AI tools cannot be listed as authors. Permitted AI use must be disclosed by authors, reviewers and editors.</p></a>
      <a class="pol" href="policies.html#ethics"><div class="ic">{IC['undo']}</div><h3>Corrections &amp; retractions</h3><p>Errors are corrected openly. Retractions and expressions of concern follow COPE retraction guidelines.</p></a>
      <a class="pol" href="policies.html#ethics"><div class="ic">{IC['mail']}</div><h3>Complaints &amp; appeals</h3><p>Authors may appeal an editorial decision within 30 days. Complaints are handled fairly, confidentially and transparently.</p></a>
    </div>
    <div class="commit">
      <div><span>International commitments</span>ERIC Charter signatory · Endorses DORA principles · Applied to join the UN SDG Publishers Compact</div>
      <div><span>Preservation &amp; identifiers</span>Crossref DOIs · PKP Preservation Network (deposits being activated) · LOCKSS manifest</div>
    </div>
  </div>
</section>

<section id="contact" style="padding:0">
  <div class="wrap">
    <div class="contact">
      <div>
        {label('04', 'Get in touch')}
        <h2>Contact</h2>
        <p class="lead">For publisher enquiries, partnerships or new journal proposals, write to us. For questions about a manuscript, please contact the journal's editorial office.</p>
        <div class="btns"><a class="btn btn-white" href="mailto:info@scitera.net">Email us →</a><a class="btn btn-ghost" href="contact.html">All contacts</a></div>
      </div>
      <dl class="c-card">
        <dt>Publisher enquiries</dt><dd><a href="mailto:info@scitera.net">info@scitera.net</a></dd>
        <dt>Editorial office</dt><dd><a href="mailto:editor@pedagogicalperspective.com">editor@pedagogicalperspective.com</a></dd>
        <dt>Phone</dt><dd><a href="tel:+904545022829">+90 454 502 28 29</a></dd>
      </dl>
    </div>
  </div>
</section>
'''
write('index.html', 'PedPer Publishing — Diamond open-access publishing in education',
      'PedPer Publishing, a brand of Scitera Information Technologies Ltd., is a diamond open-access academic publisher in education and the publisher of Pedagogical Perspective (eISSN 2822-4841).', home, ORG_LD)

# ================================================================ ABOUT
about = page_hero('About', 'About PedPer Publishing',
    'A Türkiye-based academic publisher dedicated to education — committed to transparent, ethical and inclusive scholarly publishing.') + f'''
<section class="sub-sec">
  <div class="wrap two">
    <div>
      {label('01', 'Who we are')}
      <h2>Scholar-led publishing for a global readership</h2>
    </div>
    <div class="prose">
      <p>PedPer Publishing publishes <strong>Pedagogical Perspective</strong> (eISSN 2822-4841), an international, peer-reviewed journal in education founded in 2022. Our aim is to disseminate rigorous educational research to a global readership, free of charge for both readers and authors.</p>
      <p>PedPer Publishing is a brand of <strong>Scitera Information Technologies Ltd.</strong>, based in the Giresun Technology Development Zone, Türkiye, and is part of the Scitera family of academic tools and services. The publisher owns the journal title and is responsible for its administration, technical infrastructure and finances; editorial management is the responsibility of the Editor-in-Chief and the editorial board.</p>
      <p><strong>Revenue and funding.</strong> The journal has no revenue: it charges no fees, sells no subscriptions, carries no paid advertising, has no sponsorship and does not license its content to third parties, including for the training of artificial intelligence systems. All operating costs are met by the publisher from its own resources, so funding has no bearing on editorial decisions.</p>
      <p>Our editorial and publishing practices are guided by the <strong>Committee on Publication Ethics (COPE)</strong>, and every policy is publicly documented.</p>
    </div>
  </div>
</section>

<section class="sub-sec alt">
  <div class="wrap">
    {label('02', 'What we stand for')}
    <h2>Our principles</h2>
    <div class="cards c4">
      {card('book', 'Diamond open access', 'All content is immediately and permanently free to read. No APCs, submission, review, page or colour charges.')}
      {card('shield', 'Rigorous review', 'Double-blind peer review by at least two independent reviewers, guided by COPE’s ethical guidelines.')}
      {card('scale', 'Editorial independence', 'A documented separation between publisher and Editor-in-Chief protects editorial decisions.')}
      {card('free', 'No commercial influence', 'No advertising, no sponsorship and no licensing of content to third parties, including for AI training.')}
    </div>
  </div>
</section>

<section class="sub-sec">
  <div class="wrap two">
    <div>
      {label('03', 'Governance')}
      <h2>Separation of publisher and editor</h2>
      <p class="lead">To strengthen editorial integrity, accountability and independence, the Publisher and the Editor-in-Chief are different, independent people with distinct responsibilities.</p>
    </div>
    <div>
      <ul class="checks">
        <li><strong>No publisher influence.</strong> The publisher has no authority to influence, override or reverse editorial decisions.</li>
        <li><strong>Full editorial autonomy.</strong> The Editor-in-Chief decides independently on manuscript evaluation, peer review and publication.</li>
        <li><strong>Transparent conflicts of interest.</strong> Any potential conflict involving the publisher or the editor is managed under the journal’s COI policy.</li>
        <li><strong>Publicly documented.</strong> The structure is published openly for authors, reviewers and indexing bodies.</li>
      </ul>
      <div class="people" style="grid-template-columns:1fr 1fr;margin-top:28px">
        <div class="person"><div class="role">Publisher</div><h3>PedPer Publishing</h3><p>A brand of Scitera Information Technologies Ltd.<br>Giresun, Türkiye</p></div>
        <div class="person"><div class="role">Publisher Representative</div><h3>Prof. Dr. Erhan Yaylak</h3><p>Founder, Scitera Information Technologies Ltd. Responsible for administrative, technical, financial and operational functions; takes no part in manuscript evaluation, reviewer selection or editorial decisions.</p></div>
        <div class="person"><div class="role">Editor-in-Chief</div><h3>Emrah Akman</h3><p>Ordu University, Türkiye<br><a href="mailto:editor@pedagogicalperspective.com">editor@pedagogicalperspective.com</a></p></div>
        <div class="person"><div class="role">Managing Editor</div><h3>Galip Genç</h3><p>Aydın Adnan Menderes University, Türkiye</p></div>
      </div>
    </div>
  </div>
</section>

<section class="sub-sec alt">
  <div class="wrap">
    {label('04', 'Infrastructure')}
    <h2>Technical infrastructure</h2>
    <p class="lead">Established, community-trusted services support every stage of publishing, discovery and preservation.</p>
    <div class="cards">
      {card('server', 'Open Journal Systems', 'Submission, peer review and publishing platform developed by the Public Knowledge Project (PKP).')}
      {card('link', 'Crossref DOIs', 'Every article receives a persistent DOI under the prefix 10.29329, with interoperable metadata.')}
      {card('archive', 'PKP Preservation Network', 'The journal is enrolled in PKP PN and automatic deposits are being activated; a LOCKSS manifest is available for participating libraries.')}
      {card('feed', 'OAI-PMH &amp; feeds', 'Metadata is freely harvestable by libraries, aggregators and repositories; RSS and Atom feeds are available.')}
      {card('search', 'iThenticate', 'Plagiarism and similarity screening for every submission before peer review.')}
      {card('pen', 'Paperpal by Editage', 'Complimentary language proofreading for all accepted manuscripts.')}
    </div>
  </div>
</section>

<section class="sub-sec">
  <div class="wrap two">
    <div>
      {label('05', 'Track record')}
      <h2>Publication history</h2>
      <p class="lead">Pedagogical Perspective has published two regular issues every year without interruption since its founding: in June and December from 2022 to 2024, and in March and October since 2025. Special issues are numbered “SI” within the volume of their publication year.</p>
    </div>
    <ol class="timeline">
      <li><b>2022 · Volume 1</b><span>Founding year — Issues 1 and 2 (June, December)</span></li>
      <li><b>2023 · Volume 2</b><span>Issues 1 and 2 (June, December)</span></li>
      <li><b>2024 · Volume 3</b><span>Issues 1 and 2 (June, December); Special Issue: TSTT 2023 (March 2024)</span></li>
      <li><b>2025 · Volume 4</b><span>Issues 1 and 2 (March, October); Special Issue: TSTT 2025 (December); indexed in ERIH PLUS (June 2025)</span></li>
      <li class="now"><b>2026 · Volume 5</b><span>Issues 1 and 2 (March, October) — the October issue brings 13 articles from 7 countries</span></li>
    </ol>
  </div>
</section>

<section class="sub-sec alt">
  <div class="wrap">
    {label('06', 'Commitments')}
    <h2>International commitments</h2>
    <p class="lead">The current status of each commitment, as stated by the journal.</p>
    <div class="cards">
      {card('child', 'ERIC Charter — signatory', 'Pedagogical Perspective is a signatory to the Ethical Research Involving Children Charter, protecting the rights, welfare and safety of children in research.', J + 'ethicalchildren')}
      {card('target', 'DORA — endorses the principles', 'The journal endorses the San Francisco Declaration on Research Assessment: fair, content-based evaluation rather than journal-based metrics.', J + 'decresassess')}
      {card('leaf', 'UN SDG Publishers Compact — applied', 'PedPer Publishing has applied to join the Compact; the journal supports the Sustainable Development Goals, especially SDG 4, Quality Education.', J + 'sustainabledevgoals')}
    </div>
  </div>
</section>
''' + CTA
write('about.html', 'About us — PedPer Publishing',
      'PedPer Publishing is a Türkiye-based, diamond open-access publisher in education and a brand of Scitera Information Technologies Ltd.', about)

# ================================================================ JOURNALS
issues = [('13', 'Vol. 5 No. 2 (2026)', 'October 2026', 'Current'),
          ('12', 'Vol. 5 No. 1 (2026)', 'March 2026', None),
          ('10', 'Vol. 4 No. SI (2025)', 'Special Issue: TSTT 2025 – Advancing Teacher Training in the Digital Age · December 2025', 'Special'),
          ('9', 'Vol. 4 No. 2 (2025)', 'October 2025', None),
          ('8', 'Vol. 4 No. 1 (2025)', 'March 2025', None),
          ('6', 'Vol. 3 No. SI (2024)', 'Special Issue: TSTT 2023 – Rethinking How We Train Teachers of Tomorrow · March 2024', 'Special')]
def _iss(i, v, d, t):
    tag = f'<span class="tag{" on" if t == "Current" else ""}">{t}</span>' if t else ''
    return f'<li><a href="{J}issue/view/{i}" rel="noopener"><span><b>{v}</b><small>{d}</small></span>{tag}</a></li>'
iss_html = ''.join(_iss(*x) for x in issues)
sections = ['Educational Technology, AI &amp; Digital Learning', 'Teacher Education &amp; Professional Development', 'Language Education &amp; Applied Linguistics',
            'Early Childhood Education', 'Inclusive Education, Special Education &amp; Counseling', 'Social Studies, Citizenship &amp; Comparative Education',
            'STEM, Science &amp; Mathematics Education', 'Assessment, Measurement &amp; Evaluation', 'Learning Sciences', 'Research Methods &amp; Methodology',
            'Curriculum Design', 'Higher Education Pedagogy', 'Multicultural &amp; Intercultural Education',
            'Educational Psychology &amp; Well-being', 'General Education Research']
journals = page_hero('Journals', 'Pedagogical Perspective',
    'An international, diamond open-access journal publishing English-language research and review articles in education since 2022.') + f'''
<section class="sub-sec">
  <div class="wrap">
    <article class="journal" style="margin-top:0">
      <div class="jcover" aria-hidden="true">
        <div class="hd"><img src="{A}pedper-logo-yatay-renkli.svg" alt=""><small>Vol. 5 · No. 2<br>2026</small></div>
        <h4>Pedagogical<br>Perspective</h4>
        <div class="art"><img src="{A}pedper-sembol-beyaz.svg" alt=""></div>
      </div>
      <div>
        <div class="eyebrow">Flagship journal</div>
        <h3 style="margin-top:6px">Pedagogical Perspective (PedPer)</h3>
        <div class="meta">
          <span class="tag">eISSN 2822-4841</span><span class="tag">DOI 10.29329</span><span class="tag">Biannual · March &amp; October</span><span class="tag on">Diamond OA · No APC</span>
        </div>
        <p>Pedagogical Perspective welcomes qualitative, quantitative, mixed-methods, theoretical and methodological studies that advance educational theory and practice and foster interdisciplinary and international dialogue.</p>
        <div class="btns" style="margin-top:24px"><a class="btn btn-primary" href="https://pedagogicalperspective.com" rel="noopener">Visit the journal →</a><a class="btn btn-outline" href="{J}about/submissions" rel="noopener">Make a submission</a></div>
      </div>
    </article>
  </div>
</section>

<section class="sub-sec alt" style="padding-top:72px">
  <div class="wrap two">
    <div>
      {label('01', 'At a glance')}
      <h2>Journal facts</h2>
      <p class="lead">Key information for authors, readers, librarians and indexing bodies.</p>
    </div>
    <table class="spec">
      <tr><th>Journal title</th><td>Pedagogical Perspective (PedPer)</td></tr>
      <tr><th>Online ISSN</th><td>2822-4841</td></tr>
      <tr><th>DOI prefix</th><td>10.29329 (Crossref)</td></tr>
      <tr><th>Founded</th><td>2022</td></tr>
      <tr><th>Frequency</th><td>Biannual — March and October (since 2025; June and December 2022–2024), plus up to one thematic issue a year</td></tr>
      <tr><th>Language</th><td>English only (British or American, used consistently)</td></tr>
      <tr><th>Peer review</th><td>Double-blind, at least two independent reviewers</td></tr>
      <tr><th>Access model</th><td>Diamond open access — no fees for authors or readers</td></tr>
      <tr><th>Licence &amp; copyright</th><td>CC BY 4.0 · authors retain copyright</td></tr>
      <tr><th>Publisher</th><td>PedPer Publishing, a brand of Scitera Information Technologies Ltd. (Giresun, Türkiye)</td></tr>
      <tr><th>Digital preservation</th><td>PKP Preservation Network (deposits being activated); LOCKSS manifest</td></tr>
      <tr><th>Platform</th><td>Open Journal Systems (OJS)</td></tr>
      <tr><th>Editor-in-Chief</th><td>Emrah Akman, Ordu University, Türkiye</td></tr>
      <tr><th>Managing Editor</th><td>Galip Genç, Aydın Adnan Menderes University, Türkiye</td></tr>
    </table>
  </div>
</section>

<section class="sub-sec">
  <div class="wrap two">
    <div>
      {label('02', 'Aims &amp; scope')}
      <h2>What we publish</h2>
      <p class="lead">Contemporary scholarship in education — particularly teaching and learning, curriculum and instruction, teacher education, assessment, the learning sciences and educational technology. Submissions with strong methodological grounding, interdisciplinary relevance and international significance are particularly encouraged.</p>
    </div>
    <div>
      <ul class="checks">
        <li>Teaching and learning; pedagogy and instructional design</li>
        <li>Curriculum and instruction; curriculum design and learning environments</li>
        <li>Teacher education and professional development; mentoring</li>
        <li>Assessment, measurement and educational evaluation</li>
        <li>Educational psychology and the learning sciences; cognitive and affective learning processes</li>
        <li>Educational technology, AI in education, online/blended learning, and digital literacy and competencies</li>
        <li>Inclusive, special and multicultural education; equity and diversity in learning</li>
        <li>Early childhood, primary, secondary and higher education; adult and lifelong learning</li>
        <li>Subject-matter education — social studies, history and geography, mathematics, science and STEM, language and literacy, arts, physical education, and citizenship, values and global-competence education</li>
        <li>Guidance and counselling, educational leadership and educational policy — where the focus is on teaching and learning</li>
        <li>Sociology, philosophy and history of education — where the focus is on teaching and learning</li>
        <li>Interdisciplinary, comparative and international perspectives on education</li>
      </ul>
      <div class="eyebrow" style="margin-top:28px">Outside editorial scope</div>
      <ul class="checks no">
        <li>Manuscripts unrelated to education, pedagogy, teaching and learning, or educational policy and practice</li>
        <li>Purely descriptive reports without a clear research problem, method and scholarly contribution</li>
        <li>Non-scholarly opinion pieces without academic grounding or evidence</li>
        <li>Studies involving human participants, animals or sensitive data without required ethics approval</li>
        <li>Submissions that do not meet the journal’s basic requirements for academic writing and ethical standards</li>
      </ul>
    </div>
  </div>
</section>

<section class="sub-sec alt">
  <div class="wrap">
    {label('03', 'Article types')}
    <h2>Sections &amp; word limits</h2>
    <p class="lead">All sections, including Vision Papers, go through double-blind peer review by at least two independent reviewers. Abstracts are 150–300 words; word limits apply to the main text and exclude the abstract, references, tables and figures.</p>
    <table class="spec">
      <thead><tr><th>Section</th><th>Scope</th><th>Main text</th></tr></thead>
      <tr><td><b>Research Articles</b></td><td>Original empirical studies — qualitative, quantitative, mixed-methods, experimental, design-based, methodological</td><td>6,000–10,000 words</td></tr>
      <tr><td><b>Review Articles</b></td><td>Systematic reviews, meta-analyses, scoping reviews, critical and integrative reviews</td><td>7,000–12,000 words</td></tr>
      <tr><td><b>Conceptual Articles</b></td><td>Theory-building and conceptual studies that develop, critique or integrate theoretical frameworks through sustained argumentation</td><td>6,000–8,000 words</td></tr>
      <tr><td><b>Analysis / Case-Based</b></td><td>Case studies, action research, practice-based investigations, policy analyses, context-specific qualitative studies</td><td>5,000–8,000 words</td></tr>
      <tr><td><b>Vision Papers</b></td><td>Shorter forward-looking perspectives on emerging challenges and future directions in education</td><td>4,000–7,000 words</td></tr>
      <tr><td><b>Editorials</b> (by invitation)</td><td>Thematic issue introductions by guest editors; reviewed by the Editor-in-Chief</td><td>1,500–3,000 words</td></tr>
    </table>
  </div>
</section>

<section class="sub-sec">
  <div class="wrap">
    {label('04', 'Editorial team')}
    <h2>An international editorial board</h2>
    <p class="lead">Led by Editor-in-Chief Emrah Akman (Ordu University) and Managing Editor Galip Genç (Aydın Adnan Menderes University), the editorial board and the Scientific Advisory Board bring together scholars from 23 countries, organised by field. Field editors handle manuscripts in their areas of expertise.</p>
    <div class="kpis">
      <div class="kpi"><b>28</b><span>Editorial board members</span></div>
      <div class="kpi"><b>17</b><span>Scientific advisors</span></div>
      <div class="kpi"><b>23</b><span>Countries represented</span></div>
      <div class="kpi"><b>15</b><span>Editorial board fields</span></div>
    </div>
    <div class="chips lav">{''.join(f'<span>{s}</span>' for s in sections)}</div>
    <div class="more"><a class="link" href="{J}about/editorialTeam" rel="noopener">View the full editorial team →</a></div>
  </div>
</section>

<section class="sub-sec alt">
  <div class="wrap">
    {label('05', 'Abstracting &amp; indexing')}
    <h2>Where PedPer is indexed</h2>
    <p class="lead">As listed on the journal’s Indexes page, which is the authoritative and current record of PedPer’s indexing status.</p>
    <div class="cards">
      <div class="card"><div class="eyebrow">Indexes &amp; databases</div><div class="chips"><span>H. W. Wilson Education Full Text (from Vol. 1, No. 1, 2022)</span><span>EBSCO Education Source</span><span>EBSCO Academic Search</span><span>Central &amp; Eastern European Academic Source (CEEAS)</span><span>Türkiye Studies Source</span><span>ERIH PLUS (since 10.06.2025)</span><span>Türk Eğitim İndeksi (since 02.01.2023)</span><span>MIAR</span></div></div>
      <div class="card"><div class="eyebrow">Discovery, DOI &amp; directories</div><div class="chips"><span>Google Scholar</span><span>Crossref (DOI prefix 10.29329)</span><span>OpenAlex</span><span>Dimensions</span><span>ROAD</span><span>Ulrichsweb</span></div></div>
      <div class="card"><div class="eyebrow">Metadata &amp; preservation</div><div class="chips"><span>OAI-PMH</span><span>RSS / Atom</span><span>PKP PN (deposits being activated)</span><span>LOCKSS manifest</span></div></div>
    </div>
    <div class="more"><a class="link" href="{J}indexes" rel="noopener">View the journal’s Indexes page →</a></div>
  </div>
</section>

<section class="sub-sec">
  <div class="wrap">
    <div class="two" style="align-items:end">
      <div>
        {label('06', 'Issues')}
        <h2>Current &amp; recent issues</h2>
      </div>
      <p class="lead" style="margin-top:0">The current issue (October 2026) presents 13 articles — 10 research articles, one review article and two conceptual articles — by scholars from China, Ethiopia, Nepal, Norway, Türkiye, the United States and Zambia.</p>
    </div>
    <ul class="issues">{iss_html}</ul>
    <div class="more"><a class="link" href="{J}issue/archive" rel="noopener">Browse the full archive →</a></div>
  </div>
</section>

<section class="sub-sec" style="padding-top:0">
  <div class="wrap">
    <div class="soon" style="margin-top:0"><div class="plus">+</div><div><strong>Call for proposals: thematic issue, December 2027.</strong> Researchers and research groups may propose a theme and a guest editor team for Vol. 6 (Special Issue). Proposal deadline: 31 March 2027. <a href="{J}announcement/view/20" rel="noopener">Read the call</a>.</div></div>
    <div class="soon"><div class="plus">+</div><div><strong>More titles coming.</strong> PedPer Publishing is preparing new journals in education and the social sciences. <a href="contact.html">Propose a journal</a>.</div></div>
  </div>
</section>
''' + CTA
write('journals.html', 'Journals — Pedagogical Perspective | PedPer Publishing',
      'Pedagogical Perspective (eISSN 2822-4841): aims and scope, article types, editorial team, indexing and issues.', journals)

# ================================================================ AUTHORS
authors = page_hero('For Authors', 'For authors',
    'Everything you need to publish with Pedagogical Perspective — from preparing your manuscript to peer review and publication.') + f'''
<section class="sub-sec">
  <div class="wrap">
    {label('01', 'Why publish with us')}
    <h2>Free, fair and visible</h2>
    <div class="cards c4">
      {card('free', 'No fees at any stage', 'No APCs, submission, review, page or colour charges. Readers never pay either.')}
      {card('pen', 'Free language proofreading', 'Accepted manuscripts receive complimentary proofreading via Paperpal by Editage.')}
      {card('link', 'DOI &amp; indexing', 'Crossref DOI for every article and inclusion in ERIH PLUS, H. W. Wilson, EBSCO databases and more.')}
      {card('lock', 'You keep copyright', 'Published under CC BY 4.0 with no copyright transfer and no embargo on any version.')}
    </div>
  </div>
</section>

<section class="sub-sec alt">
  <div class="wrap">
    {label('02', 'Peer review workflow')}
    <h2>From submission to decision</h2>
    <p class="lead">A transparent, double-blind process with published target times. Author and reviewer identities remain confidential throughout.</p>
    <ol class="steps">
      <li><b>Technical check &amp; initial screening</b><em>target ≤ 7 days</em><p>Scope, originality and ethics are assessed; out-of-scope manuscripts may be desk-rejected.</p></li>
      <li><b>Similarity screening</b><em>iThenticate</em><p>All submissions are checked for plagiarism and text recycling before review.</p></li>
      <li><b>External double-blind review</b><em>target ≤ 4 weeks</em><p>A field editor invites at least two independent reviewers.</p></li>
      <li><b>Decision, revision &amp; publication</b><em>15 days for revisions</em><p>The Editor-in-Chief decides; authors receive anonymised reports. Extensions can be requested before the deadline.</p></li>
    </ol>
  </div>
</section>

<section class="sub-sec">
  <div class="wrap two">
    <div>
      {label('03', 'Preparing your manuscript')}
      <h2>Submission essentials</h2>
      <p class="lead">Use the PedPer manuscript template and follow APA 7. Full details are in the Author Guidelines on the journal website.</p>
      <div class="btns"><a class="btn btn-primary" href="{J}authorguidelines" rel="noopener">Author guidelines →</a><a class="btn btn-outline" href="{J}templates" rel="noopener">Templates &amp; forms</a></div>
    </div>
    <div>
      <ul class="checks">
        <li><strong>Title page</strong> (Word) — author names, affiliations, ORCID iDs (mandatory for every author), corresponding author, declarations and ethics statement.</li>
        <li><strong>Blind manuscript</strong> (Word) — all author names, institutional identifiers and the ethics committee name removed.</li>
        <li><strong>Formatting</strong> — A4, Aptos 11 pt, double-spaced, APA 7 headings and references; structured abstract of 150–300 words.</li>
        <li><strong>Figures</strong> — embedded in the text and uploaded separately as TIFF, PNG or EPS at 300 DPI or more.</li>
        <li><strong>Declarations</strong> — conflicts of interest, disclosure of any AI-assisted tools and, for manuscripts that report or analyse data, a Data Availability Statement.</li>
        <li><strong>English only</strong> — British or American spelling, applied consistently.</li>
      </ul>
    </div>
  </div>
</section>

<section class="sub-sec alt">
  <div class="wrap">
    {label('04', 'Integrity')}
    <h2>Originality &amp; responsible research</h2>
    <div class="kpis" style="grid-template-columns:repeat(2,1fr);max-width:620px">
      <div class="kpi"><b>≤ 20%</b><span>Overall similarity index<br>(excl. references &amp; quotations)</span></div>
      <div class="kpi"><b>≤ 3%</b><span>Similarity from a single source</span></div>
    </div>
    <div class="cards">
      {card('spark', 'Generative AI', 'AI tools cannot be authors. Any permitted use must be disclosed, and authors remain fully accountable.', J + 'generativeaip')}
      {card('child', 'Research ethics &amp; informed consent', 'Prospective ethics committee approval, informed consent and, for minors, parental consent with the child’s own assent. PedPer is an ERIC Charter signatory.', J + 'researchethics')}
      {card('doc', 'Authorship &amp; contributorship', 'Every listed author must meet authorship criteria and take public responsibility for the work.', J + 'AuthorshipContributorship')}
    </div>
  </div>
</section>

<section class="sub-sec">
  <div class="wrap">
    {label('05', 'Templates &amp; forms')}
    <h2>Downloads for authors</h2>
    <div class="cards">
      {card('doc', 'Manuscript template', 'Standard formatting template for the anonymised main document.', J + 'templates')}
      {card('doc', 'Title page form', 'Required separate document with author and declaration details.', J + 'templates')}
      {card('doc', 'Ethics declaration form', 'Required only for studies that do not need ethics committee approval.', J + 'templates')}
      {card('doc', 'Revision response form', 'Point-by-point response for minor or major revision decisions.', J + 'templates')}
      {card('doc', 'Article withdrawal form', 'For authors who need to withdraw a manuscript.', J + 'templates')}
    </div>
  </div>
</section>
''' + CTA
authors = authors.replace('<a class="btn btn-ghost" href="authors.html">Author information</a>', f'<a class="btn btn-ghost" href="{J}authorguidelines" rel="noopener">Author guidelines</a>')
write('authors.html', 'For authors — PedPer Publishing',
      'How to publish in Pedagogical Perspective: no fees, double-blind peer review workflow, manuscript preparation, similarity thresholds and templates.', authors)

# ================================================================ POLICIES
groups = [
 ('access', 'Access, licensing &amp; fees', 'How content is shared, licensed and preserved', [
   ('Open Access Policy', 'openaccesspolicy', 'All content is free to read immediately on publication under a Diamond Open Access model.'),
   ('Copyright &amp; Licensing Policy', 'copyrightpolicy', 'Authors retain copyright; articles are published under CC BY 4.0.'),
   ('Article Processing Charges (APCs) / Fees', 'ArticleProcessingCharges', 'No submission, review, publication or reader fees at any stage.'),
   ('Repository Policy', 'RepositoryPolicy', 'Rights to deposit preprints, accepted manuscripts and published versions, with no embargo.'),
   ('Archiving &amp; Preservation Policy', 'ArchivingPolicy', 'How published content is preserved for long-term access: enrolled in the PKP Preservation Network (deposits being activated), with a LOCKSS manifest and Crossref DOIs.')]),
 ('editorial', 'Editorial process', 'How manuscripts are handled, reviewed and published', [
   ('Editorial Board Governance Policy', 'edgovpolicy', 'Editorial roles, board composition, terms and editorial independence.'),
   ('Peer Review Policy', 'peerreviewpolicy', 'Double-anonymous review by at least two independent reviewers, with target timelines.'),
   ('Reviewer Guidelines', 'reviewerguidelines', 'What reviewers are asked to assess and how to report.'),
   ('Section Policy', 'sectionpolicy', 'Article types the journal publishes and how each is reviewed.'),
   ('Thematic Issue Policy', 'thematicissuepolicy', 'Proposal, guest editing and safeguards for special issues; up to one thematic issue a year.'),
   ('Late &amp; Multiple Submission Policy', 'latesubpol', 'Handling of late submissions and multiple submissions by the same author.'),
   ('Language Policy', 'languagepolicy', 'English-language publication and free language editing after acceptance.')]),
 ('ethics', 'Publication ethics &amp; research integrity', 'Standards for authors, reviewers, editors and the publisher', [
   ('Publication Ethics &amp; Malpractice Policy', 'publicationethicsmalpractice', 'Duties of authors, reviewers, editors and the publisher, following COPE guidance.'),
   ('Research Ethics &amp; Informed Consent Policy', 'researchethics', 'Prospective ethics approval, informed consent and, for minors, parental consent with the child’s own assent.'),
   ('Authorship &amp; Contributorship', 'AuthorshipContributorship', 'Authorship criteria, CRediT roles, ORCID and authorship changes.'),
   ('Conflicts of Interest (COI) Statement Policy', 'conflicts', 'What must be declared and how conflicts are managed.'),
   ('Submissions by Editors, Board Members and the Publisher', 'editorialsubmissions', 'How manuscripts authored by editors, board members and the publisher are handled independently.'),
   ('Plagiarism &amp; Similarity Policy', 'plagiarismpolicy', 'Similarity screening and how overlap is assessed.'),
   ('Generative AI Policy', 'generativeaip', 'Permitted and prohibited uses of AI tools and required disclosure.'),
   ('Data Availability Statement Policy', 'dataavailability', 'Data sharing expectations and statement templates.'),
   ('Handling Allegations of Misconduct Policy', 'handling', 'How allegations are investigated and resolved.'),
   ('Corrections, Retractions &amp; Expressions of Concern Policy', 'corrections', 'Post-publication corrections and retractions.'),
   ('Complaints &amp; Appeals Policy', 'complaintsappealspolicy', 'How to appeal an editorial decision or submit a complaint.')]),
 ('commitments', 'International commitments', 'Initiatives and their current status', [
   ('Ethical Research Involving Children (ERIC)', 'ethicalchildren', 'Signatory to the ERIC Charter, listed as “Pedagogical Perspective (Türkiye)”.'),
   ('Declaration on Research Assessment (DORA)', 'decresassess', 'The journal endorses DORA’s principles of fair, content-based research assessment.'),
   ('UN SDG Publishers Compact', 'sustainabledevgoals', 'PedPer Publishing has applied to join the Compact; the journal supports the SDGs, especially SDG 4.')]),
 ('operations', 'Website &amp; operations', 'Privacy, accessibility and commercial independence', [
   ('Privacy Statement Policy', 'PrivacyStatementPolicy', 'How personal data are collected, used and protected.'),
   ('Advertising &amp; Sponsorship Policy', 'advertisingpolicy', 'The journal’s position on advertising and sponsorship: it accepts none.'),
   ('Accessibility Statement Policy', 'accessibilitystatement', 'Accessibility standards for the journal website.')]),
]
total = sum(len(g[3]) for g in groups)
toc = ''.join(f'<a href="#{gid}">{gt} <span style="color:var(--muted);font-weight:400">({len(items)})</span></a>' for gid, gt, _, items in groups)
gh = ''
for gid, gt, gd, items in groups:
    lis = ''.join(f'<a href="{J}{slug}" rel="noopener"><h3>{t}</h3><p>{d}</p></a>' for t, slug, d in items)
    gh += f'<div class="pgroup" id="{gid}"><div class="pgroup-head"><h2>{gt}</h2><span>{gd}</span></div><div class="plist">{lis}</div></div>'
policies = page_hero('Policies', 'Publishing policies',
    f'{total} publicly documented policies and commitments guide every stage of publishing at PedPer, in line with COPE guidelines and international best practice.') + f'''
<section class="sub-sec">
  <div class="wrap with-toc">
    <aside class="toc" aria-label="Policy groups"><div class="eyebrow" style="margin-bottom:8px">On this page</div>{toc}</aside>
    <div>
      <p class="lead" style="margin-top:0;margin-bottom:12px">Each summary links to the full policy text on the Pedagogical Perspective website, which is the authoritative version. Questions about these policies may be sent to <a href="mailto:editor@pedagogicalperspective.com">editor@pedagogicalperspective.com</a>.</p>
      {gh}
    </div>
  </div>
</section>
''' + CTA
write('policies.html', 'Policies — PedPer Publishing',
      'Open access, ethics, peer review and editorial policies of PedPer Publishing and Pedagogical Perspective, aligned with COPE.', policies)

# ================================================================ CONTACT
MAP_Q = 'Giresun Teknopark, Giresun'
MAP_EMBED = 'https://www.google.com/maps?q=' + urllib.parse.quote(MAP_Q) + '&z=16&output=embed'
MAP_LINK = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(MAP_Q)
contact = f'''<section class="c-head">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Home</a> / Contact</div>
    <h1>Contact</h1>
    <p>Questions, feedback and collaboration requests for PedPer Publishing and Pedagogical Perspective.</p>
  </div>
</section>

<section class="c-main">
  <div class="wrap c-grid">
    <div class="c-info">
      <dl>
        <div><dt>Publisher</dt><dd><a href="mailto:info@scitera.net">info@scitera.net</a></dd></div>
        <div><dt>Editorial office</dt><dd><a href="mailto:editor@pedagogicalperspective.com">editor@pedagogicalperspective.com</a></dd></div>
        <div><dt>Phone</dt><dd><a href="tel:+904545022829">+90 454 502 28 29</a></dd></div>
        <div><dt>Address</dt><dd>Scitera Information Technologies Ltd.<br>Giresun Technology Development Zone, Office Z12<br>Giresun, Türkiye</dd></div>
      </dl>
      <div class="map" id="map">
        <a class="map-open" href="{MAP_LINK}" target="_blank" rel="noopener">Open in Maps ↗</a>
        <div class="map-consent">
          <button type="button" class="btn-map" onclick="loadMap()">Show map</button>
          <small>Google Maps will load; Google may set cookies.</small>
        </div>
      </div>
    </div>

    <form class="c-form" id="cform" novalidate>
      <div class="row2">
        <label><span class="lt">Full name<b>*</b></span><input name="name" required autocomplete="name" placeholder="Your full name"></label>
        <label><span class="lt">Subject<b>*</b></span>
          <select name="subject" required>
            <option value="" disabled selected>Publisher enquiry, submission support…</option>
            <option data-to="publisher">Publisher enquiry</option>
            <option data-to="publisher">Partnership</option>
            <option data-to="publisher">New journal proposal</option>
            <option data-to="editor">Indexing</option>
            <option data-to="support">Submission support</option>
            <option data-to="editor">Editorial process / peer review</option>
            <option data-to="editor">Appeal or complaint</option>
            <option data-to="editor">Thematic issue proposal</option>
            <option data-to="publisher">Other</option>
          </select>
        </label>
      </div>
      <div class="row2">
        <label><span class="lt">Email address<b>*</b></span><input name="email" type="email" required autocomplete="email" placeholder="name@example.com"></label>
        <label><span class="lt">Phone</span><input name="phone" type="tel" autocomplete="tel" placeholder="+90 (5xx) 000 00 00"></label>
      </div>
      <label><span class="lt">Your message<b>*</b></span><textarea name="message" required maxlength="2000" rows="7" placeholder="Please describe your request in detail…"></textarea></label>
      <div class="c-count"><span id="ccount">0</span> / 2000 characters</div>
      <p class="c-err" id="cerr" hidden>Please fill in the required fields and enter a valid email address.</p>
      <div class="c-foot">
        <p>Sending opens your email app with your message ready to send to the right team for the subject you choose.</p>
        <button type="submit" class="btn btn-primary"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4z"/></svg>Send message</button>
      </div>
    </form>
  </div>
</section>

<section class="sub-sec alt">
  <div class="wrap">
    {label('01', 'Who to contact')}
    <h2>Find the right channel</h2>
    <div class="people">
      <div class="person"><div class="role">Publisher enquiries</div><h3>PedPer Publishing</h3><p>Partnerships, new journal proposals and general questions about the publisher. A brand of Scitera Information Technologies Ltd., Giresun Technology Development Zone, Office Z12, Giresun.</p><p><a href="mailto:info@scitera.net">info@scitera.net</a><br><a href="tel:+904545022829">+90 454 502 28 29</a></p></div>
      <div class="person"><div class="role">Editorial office</div><h3>Emrah Akman</h3><p>Editor-in-Chief, Ordu University. Editorial policy, peer review, ethics concerns, indexing enquiries, thematic issue proposals, appeals (within 30 days of a decision) and complaints.</p><p><a href="mailto:editor@pedagogicalperspective.com">editor@pedagogicalperspective.com</a><br><a href="tel:+904522265200">+90 452 226 52 00</a> (ext. 5591)</p></div>
      <div class="person"><div class="role">Support contact</div><h3>Ceren Hatipoğlu, Ph.D.</h3><p>Editorial Secretary, Ordu University. Help with the submission system, templates and forms. For appeals and complaints, see the <a href="{J}complaintsappealspolicy" rel="noopener">Complaints &amp; Appeals Policy</a>.</p><p><a href="mailto:info@pedagogicalperspective.com">info@pedagogicalperspective.com</a><br><a href="tel:+904522265200">+90 452 226 52 00</a> (ext. 5542)</p></div>
    </div>
  </div>
</section>

<script>
function loadMap(){{
  var m=document.getElementById('map');
  var f=document.createElement('iframe');
  f.src={json.dumps(MAP_EMBED)};
  f.title='Map: Giresun Technology Development Zone';
  f.loading='lazy'; f.referrerPolicy='no-referrer-when-downgrade'; f.allowFullscreen=true;
  m.querySelector('.map-consent').remove(); m.appendChild(f); m.classList.add('on');
}}
(function(){{
  var f=document.getElementById('cform'), c=document.getElementById('ccount'), e=document.getElementById('cerr');
  f.message.addEventListener('input',function(){{c.textContent=f.message.value.length;}});
  f.addEventListener('submit',function(ev){{
    ev.preventDefault();
    var ok=f.name.value.trim()&&f.subject.value&&f.message.value.trim()&&/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(f.email.value.trim());
    e.hidden=!!ok; if(!ok) return;
    var opt=f.subject.options[f.subject.selectedIndex];
    var to={{editor:'editor@pedagogicalperspective.com',support:'info@pedagogicalperspective.com',publisher:'info@scitera.net'}}[opt.dataset.to]||'info@scitera.net';
    var body=f.message.value.trim()+'\\n\\n--\\n'+f.name.value.trim()+'\\n'+f.email.value.trim()+(f.phone.value.trim()?'\\n'+f.phone.value.trim():'');
    location.href='mailto:'+to+'?subject='+encodeURIComponent('[PedPer] '+f.subject.value)+'&body='+encodeURIComponent(body);
  }});
}})();
</script>
'''
write('contact.html', 'Contact — PedPer Publishing',
      'Contact PedPer Publishing and the Pedagogical Perspective editorial office: email, phone, address, map and contact form.', contact, ORG_LD)

print('built', sorted(os.listdir(OUT)))

# ---------------------------------------------------------------- make every page self-contained
import base64, re
css_txt = open(OUT + '/assets/style.css').read()
def data_uri(fname):
    return 'data:image/svg+xml;base64,' + base64.b64encode(open(OUT + '/assets/' + fname, 'rb').read()).decode()
for name in ['index.html', 'about.html', 'journals.html', 'authors.html', 'policies.html', 'contact.html']:
    p = f'{OUT}/{name}'
    h = open(p).read()
    h = h.replace('<link rel="stylesheet" href="assets/style.css">', '<style>' + css_txt + '</style>')
    h = re.sub(r'(src|href)="assets/([\w.-]+\.svg)"', lambda m: f'{m.group(1)}="{data_uri(m.group(2))}"', h)
    assert 'assets/' not in h.replace('https://pedper.com/assets/', ''), name
    open(p, 'w').write(h)
print('inlined')
