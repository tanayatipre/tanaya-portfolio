"""Build the portfolio with Python 3.9+ and no third-party dependencies."""
from datetime import date
from html import escape as esc
import json
import os
from pathlib import Path
import shutil
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dist'
DATA = json.loads((ROOT / 'content.json').read_text(encoding='utf-8'))
name = DATA['name']
projects = DATA['projects']
links = DATA['links']
origin = os.environ.get('SITE_URL') or os.environ.get('CF_PAGES_URL') or 'http://localhost:8000'
origin = origin.rstrip('/')
host = urlsplit(origin)
if host.scheme not in ('http', 'https') or not host.hostname or host.path or host.query or host.fragment or host.username:
    raise ValueError('SITE_URL must be an origin')
if not os.environ.get('SITE_URL') and host.hostname.endswith('.pages.dev'):
    origin = 'https://' + '.'.join(host.hostname.split('.')[-3:])
OUT.mkdir(exist_ok=True)
shutil.copytree(ROOT / 'assets', OUT / 'assets', dirs_exist_ok=True)


def write(file, html):
    (OUT / file).write_text(html.strip() + '\n', encoding='utf-8')


def svg(body, box='0 0 24 24', cls='icon'):
    return f'<svg viewBox="{box}" class="{cls}" fill="none" aria-hidden="true">{body}</svg>'


arrow = svg('<path d="M5 19 19 5M6 5h13v13"/>')
down = svg('<path d="M12 3v18m-7-7 7 7 7-7"/>')
right = svg('<path d="M3 12h18M14 5l7 7-7 7"/>')
star = svg('<path fill="currentColor" d="M24 0c1.5 17 5 22 24 24-19 2-22.5 7-24 24C22 31 18 26 0 24 18 22 22 17 24 0Z"/>','0 0 48 48','star')
logo = '<img class="logo" src="assets/images/t.webp" width="36" height="36" alt="">'

def picture(src, alt, size=(32, 32)):
    if not (ROOT / src).is_file():
        raise ValueError(f'Missing site asset {src}')
    width, height = size
    return f'<img width="{width}" height="{height}" src="{esc(src)}" alt="{esc(alt)}" loading="lazy" decoding="async">'


def external(url, label, extra=''):
    return f'<a class="link" href="{esc(url)}" target="_blank" rel="noopener noreferrer" {extra}>{esc(label)} {arrow}</a>'


def tags(values):
    return '<ul class="tags">' + ''.join(f'<li>{esc(v)}</li>' for v in values) + '</ul>'


def navigation(home):
    prefix = '' if home else 'index.html'
    moon = svg('<path d="M21 13A9 9 0 0 1 11 3a9.1 9.1 0 1 0 10 10Z"/>')
    sun = svg('<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>')
    anchors = [('about','About'), ('experience','Experience'), ('projects','Projects'),
               ('skills','Skills'), ('blogs','Blogs')]
    nav = ''.join(f'<a href="{prefix}#{slug}">{label}</a>' for slug,label in anchors)
    return f"""
    <a class="skip" href="#main">Skip to content</a>
    <header><div class="wrap bar">
      <a class="brand" href="{prefix}#top" aria-label="Tanaya Tipre home">{logo}</a>
      <nav id="nav" aria-label="Main">{nav}</nav>
      <div class="controls">
        <button type="button" id="theme" aria-label="Dark mode" aria-pressed="false">{moon}{sun}</button>
        <a class="button" href="{prefix}#contact">Contact {arrow}</a>
        <button type="button" aria-controls="nav" aria-expanded="false" aria-label="Menu"><span></span><span></span></button>
      </div>
    </div></header>"""


def socials():
    return ''.join(external(links[k], k) for k in ('GitHub', 'LinkedIn'))


def document(title, description, body, slug=''):
    error = slug == '404'
    path = origin + '/' + slug
    metadata = '<meta name="robots" content="noindex">' if error else f"""
    <link rel="canonical" href="{esc(path)}">
    <meta property="og:url" content="{esc(path)}">
    <meta property="og:type" content="{'article' if slug else 'website'}">
    <meta property="og:title" content="{esc(title)}">
    <meta property="og:description" content="{esc(description)}">
    <meta property="og:site_name" content="{name}">"""
    base = '<base href="/">' if error and host.hostname != 'localhost' else ''
    write((slug or 'index') + '.html', f"""
<!doctype html>
<html lang="en" id="top">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <script>{(ROOT / 'theme.js').read_text(encoding='utf-8')}</script>
    {base}
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}">
    {metadata}
    <link rel="icon" type="image/webp" href="assets/images/t.webp">
    <link rel="preload" as="font" type="font/woff2" crossorigin href="assets/fonts/dm-sans-latin-wght-normal.woff2">
    <link rel="stylesheet" href="assets/style.css">
    <script defer src="assets/main.js"></script>
</head>
<body>
{navigation(not slug)}
<main id="main">
{body}
</main>
<footer class="wrap">
  <a href="#top" class="signature">{name}</a>
  <small>© <span id="year">{date.today().year}</span> {name}</small>
  <div class="actions">{socials()}</div>
</footer>
</body></html>""")


def waves():
    # Two independent families of cubic curves frame the scroll link.
    lines = []
    for i in range(34):
        t = i / 33
        lines.append(f'M-30 {55+t*215:.1f} C245 {45+t*340:.1f} 195 {524-t*470:.1f} 660 {432+t*115:.1f}')
        lines.append(f'M1470 {12+t*277:.1f} C1165 {50+t*443:.1f} 1320 {475-t*485:.1f} 819 {430+t*92:.1f}')
    return '<svg class="waves" viewBox="0 0 1440 390" preserveAspectRatio="none" aria-hidden="true"><path d="'+' '.join(lines)+'"/></svg>'


def hero():
    first, last = name.split()
    stroke = svg('<path d="M5 35Q108 -2 293 12Q192 9 15 41Z" fill="currentColor"/>','0 0 300 44','stroke')
    return f"""
    <section class="hero" aria-labelledby="name">
      {waves()}
      <div class="intro">
        <h1 id="name">{first} <i>{last}{stroke}{star}</i></h1>
        <p class="role"><span class="sr">{esc(DATA['subtitle'])}</span><span aria-hidden="true" id="typed">{esc(DATA['subtitle'])}</span></p>
        <p class="tagline">{esc(DATA['tagline'])}</p>
      </div>
      <a class="scroll" href="#about"><span>{down}</span>Scroll to explore</a>
    </section>"""


def section(slug, label, number, body, cls=''):
    return f"""
    <section class="section wrap {cls}" id="{slug}" aria-labelledby="{slug}-heading">
      <h2 id="{slug}-heading"><span class="number" aria-hidden="true">0{number}</span>{label}</h2>
      {body}
    </section>"""


def about():
    text = esc(DATA['about'])
    first, rest = text.split('. ', 1)
    first = first.replace('Mathematics', '<em>Mathematics</em>').replace('Data Science &amp; Big Data Analytics', '<em>Data Science &amp; Big Data Analytics</em>')
    return f"""<div class="bio">
        <p>{first}.</p><div><p>{rest}</p>
        <div class="location">{star}{DATA['contact']['location']}</div></div>
    </div>"""


def experience():
    entries = []
    for i,j in enumerate(DATA['jobs']):
        bullets = list(map(esc,j['bullets']))
        if i == 1:
            title = projects[1]['title']
            bullets[0] = bullets[0].replace(title, f'<a href="#faq-assistant">{title}</a>')
        if i == 0:
            groups = [('SignalOps', bullets[:2]), ('Insurance data extraction', bullets[2:])]
        else:
            groups = [('', bullets)]
        body = ''
        for focus, items in groups:
            if focus:
                body += f'<h4>{focus}</h4>'
            body += '<ul class="bullets">' + ''.join(f'<li>{t}</li>' for t in items) + '</ul>'
        mark = picture('assets/icons/'+j['logo'], '') if j['logo'] else 'KC'
        entries.append(f"""
        <li><article class="job">
         <div class="employer" aria-hidden="true">{mark}</div>
         <div class="job-head">
           <div><h3>{esc(j['company'])}</h3><p class="company">{esc(j['role'])}</p></div>
           <p class="date">{j['dates']}</p>
         </div>
         <div class="job-detail">{body}{tags(j['tags'])}</div>
        </article></li>""")
    return '<ol class="timeline">' + ''.join(entries) + '</ol>'


def diagram(p):
    nodes = ''
    icons = [
        'M3 6a9 3 0 1 0 18 0 9 3 0 1 0-18 0v12c0 4 18 4 18 0V6M3 12c0 4 18 4 18 0',
        'M3 6h18M3 12h18M3 18h18M8 3v6m8 0v6m-6 0v6',
        'M3 4h18v16H3zM3 10h18M9 10v10M15 10v10',
    ]
    if 'branch' in p:
        icons[0] = 'M3 4h18v13H9l-6 4zM7 9h10M7 13h6'
        icons[2] = 'M17 10a7 7 0 1 0-14 0 7 7 0 1 0 14 0M15 15l6 6'
    if p['slug'] == 'air-quality':
        icons[0] = 'M2 9h12a3 3 0 1 0-3-3M4 13h15a2 2 0 1 0-2-2M3 17h8a2 2 0 1 1-2 2'
        icons[2] = 'M4 3v17h17M8 15v-4m5 4V5m5 10V8'
    for i,(label,detail) in enumerate(p['diagram']):
        icon = svg(f'<path d="{icons[i]}"/>')
        nodes += f'<div>{icon}<strong>{label}</strong><span>{detail}</span></div>'
        if i != 2:
            nodes += right
    if 'branch' in p:
        label,detail = p['branch']
        nodes += f'<div class="branch"><strong>{label}</strong><span>{detail}</span></div>'
    return f'<figure aria-label="Architecture of {esc(p["title"])}"><div class="flow">{nodes}</div></figure>'


def source(p):
    return external(p['url'],'GitHub') if p['url'] else ''


def card(p):
    slug, title = p['slug'], esc(p['title'])
    year = f'<p class="date">{p["year"]}</p>' if p['year'] else ''
    return f"""
    <article class="project" id="{slug}">
      <div class="project-photo">{picture(p['image'], p['imageAlt'], (600, 400))}</div>
      <div>{year}<h3><a href="{slug}.html">{title} {arrow}</a></h3>
      <p>{esc(p['summary'])}</p>{tags(p['tags'])}
      <div class="actions">{source(p)}</div>
      </div>
    </article>"""


def case(p):
    title = esc(p['title'])
    body = f"""<article class="wrap case">
    <a class="back link" href="index.html#{p['slug']}">{right} Selected Projects</a>
    <h1>{title}</h1><p class="lead">{esc(p['summary'])}</p>{tags(p['tags'])}"""
    for label, paragraphs in p['sections'].items():
        body += f'<section><h2>{label}</h2><div>'
        if label == 'Architecture':
            body += diagram(p)
        body += ''.join(f'<p>{esc(t)}</p>' for t in paragraphs)
        body += '</div></section>'
    body += f'<div class="actions"><a class="button" href="index.html#projects">All projects {right}</a>{source(p)}</div></article>'
    document(p['title']+' | '+name, p['summary'], body, p['slug'])


def education():
    cards = []
    for d in DATA['degrees']:
        cards.append(f"""<article class="degree">
          <div class="campus">{picture(d['image'],d['school']+' campus', (510, 300))}
            <span>{DATA['contact']['location']}</span></div>
          <div><p class="date">{d['years']}</p>
          <h3>{esc(d['school'])}</h3><p>{esc(d['degree'])}</p>
          <span class="grade">CGPA {d['cgpa']}</span></div>
        </article>""")
    return '<div class="schools">' + ''.join(cards) + '</div>'


def grid(items):
    return '<div class="grid">' + ''.join(items) + '</div>'


def skills():
    cards = []
    for i, (label, items) in enumerate(DATA['skills'], 1):
        concepts, tools = [], []
        for item in items:
            logo_file = DATA['logos'].get(item)
            if logo_file:
                mark = picture('assets/icons/' + logo_file, '')
                tools.append(f'<li><span>{mark}</span>{esc(item)}</li>')
            else:
                concepts.append(item)
        chips = tags(concepts) if concepts else ''
        cards.append(f"""<article class="skill">
            <h3><span aria-hidden="true">0{i}</span>{esc(label)}</h3>
            {chips}<ul class="tools">{''.join(tools)}</ul>
        </article>""")
    return grid(cards)


def certifications():
    cards = []
    for cert in DATA['certifications']:
        title = esc(cert['name'])
        image, url = cert['image'], cert['verificationUrl']
        if url and (urlsplit(url).scheme != 'https' or not urlsplit(url).hostname):
            raise ValueError(f'Expected an HTTPS verification URL for {title}')
        target = url or image
        attrs = ' target="_blank" rel="noopener noreferrer"' if url else ' class="preview"'
        cards.append(f"""<li><a href="{esc(target)}"{attrs}>
            {picture(image, '', (1600, 1237))}<h3>{title}</h3></a></li>""")
    return f"""
    <div class="gallery-controls">
      <button type="button" aria-label="Previous certificate" aria-controls="gallery">{right}</button>
      <button type="button" aria-label="Next certificate" aria-controls="gallery">{right}</button>
    </div>
    <ul class="gallery" id="gallery" aria-label="Certificate images" tabindex="0">{''.join(cards)}</ul>
    <dialog id="viewer" aria-labelledby="viewer-title">
      <button type="button" aria-label="Close certificate">{svg('<path d="M5 5l14 14M19 5 5 19"/>')}</button>
      <img alt=""><p id="viewer-title"></p>
    </dialog>"""


def blogs():
    return grid(f"""<article class="blog"><p class="date">Medium · {minutes} min read</p>
        <h3>{esc(title)}</h3><p>{esc(excerpt)}</p>
        {external(url, 'Read article', 'aria-label="Read article '+esc(title)+'"')}</article>"""
        for title, minutes, excerpt, url in DATA['blogs']) + external(links['Medium'], 'More on Medium')


def contact():
    c = DATA['contact']
    tel = c['phone'].replace(' ','')
    pin = svg('<path d="M12 22S4 14 4 9a8 8 0 0 1 16 0c0 5-8 13-8 13Z"/><circle cx="12" cy="9" r="2.5"/>')
    phone = svg('<path d="M4 3h4l2 5-3 2c1 3 4 6 7 7l2-3 5 2v4c-1 4-9 0-13-4S0 4 4 3Z"/>')
    return f"""
    <section id="contact" class="wrap">
      <div class="invitation"><p class="available">{star}{c['availability']}</p>
      <h2>{c['heading']}</h2><p>{c['copy']}</p></div>
      <div class="reach">
        <h3>Get in touch</h3>
        <a class="email" href="mailto:{c['email']}">{c['email']} {arrow}</a>
        <a href="tel:{tel}">{phone}{c['phone']}</a>
        <span>{pin}{c['location']}</span>
        <div class="actions">{socials()}</div>
      </div>
    </section>"""


home = ''.join([
    hero(),
    section('about','About Me',1,about(),'about'),
    section('experience','Experience',2,experience()),
    section('projects','Selected Projects',3,''.join(map(card,projects))),
    section('education','Education',4,education()),
    section('skills','Tech Stack',5,skills()),
    section('certifications','Certifications',6,certifications()),
    section('blogs','Blogs',7,blogs()),
    contact(),
])
document(name+' | AI, Machine Learning & Data Engineering',DATA['description'],home)
for project in projects:
    case(project)
document('Page not found | '+name, 'The requested page could not be found.',
         '<section class="wrap missing"><p>404</p><h1>Page not found</h1><a class="button" href="index.html">Back to home</a></section>', '404')
urls = [origin+'/'] + [origin+'/'+p['slug'] for p in projects]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + ''.join(f'  <url><loc>{esc(url)}</loc></url>\n' for url in urls) + '</urlset>')
write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml')
