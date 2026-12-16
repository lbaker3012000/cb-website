"""Builds the C&B website's generated pages: services, areas, common jobs, hubs, sitemap and llms.txt.

Run from the repository root:  python3 tools/build.py
The home page (index.html) and privacy page are hand-written and not touched, apart from the sitemap.
"""
import html, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import datetime, re
from content import SERVICES, COMMON, TOWNS, OTHER_AREAS, JOBS_DONE as HAND_JOBS, TOWNS_LINE

# ---------------------------------------------------------------------------
# Jobs shown on the site = hand-written entries + finished jobs from the app (tools/jobs_live.json)
# ---------------------------------------------------------------------------
DISTRICT_TOWN = {'TN39': 'bexhill', 'TN40': 'bexhill', 'TN34': 'hastings', 'TN35': 'hastings',
                 'TN37': 'st-leonards', 'TN38': 'st-leonards', 'BN20': 'eastbourne', 'BN21': 'eastbourne',
                 'BN22': 'eastbourne', 'BN23': 'eastbourne', 'TN31': 'rye', 'TN33': 'battle', 'BN27': 'hailsham'}
# words in a job's description -> which "common jobs" page it belongs on
TAG_WORDS = [
    ('shower-screens-and-trays', r'shower screen|bath screen|shower tray|\btray\b|enclosure|bath panel'),
    ('showers', r'shower(?! screen| tray)|rainfall|riser|shower pump|processor|shower valve'),
    ('tap-replacement', r'\btaps?\b|mixer'),
    ('leak-under-sink', r'\btrap\b|\btraps\b|\bwaste\b|sink leak|basin leak'),
    ('toilets', r'toilet|cistern|siphon|flush'),
    ('radiators-and-trvs', r'\btrvs?\b|radiator|lockshield|inhibitor|towel rail'),
    ('boiler-servicing', r'boiler|gas service|gas safety'),
    ('bathroom-renovation', r'bathroom (renovation|refit)|renovation|refit|tiling'),
    ('leaking-pipes', r'pipe|soil stack|isolation valve|leak'),
]


def tags_for(text):
    t = text.lower()
    return [tag for tag, rx in TAG_WORDS if re.search(rx, t)]


def month_date(m):
    try:
        return datetime.datetime.strptime(m, '%b %Y').date()
    except Exception:
        return datetime.date(2000, 1, 1)


def load_jobs():
    live_path = pathlib.Path(__file__).parent / 'jobs_live.json'
    live = json.loads(live_path.read_text()) if live_path.exists() else []
    live_by = {r['ref']: r for r in live if r.get('ref') is not None}
    jobs = []
    for h in HAND_JOBS:
        j = dict(h)
        r = live_by.get(j.get('ref'))
        j['date'] = datetime.date.fromisoformat(r['finished']) if r and r.get('finished') else month_date(j['month'])
        jobs.append(j)
    have = {j.get('ref') for j in jobs}
    for r in live:
        if r.get('ref') in have or not r.get('what') or not r.get('district'):
            continue
        what = r['what'].strip().replace(' + ', ' and ').replace(' & ', ' and ')
        what = what[0].upper() + what[1:]
        jobs.append(dict(ref=r['ref'], what=what, district=r['district'], town=DISTRICT_TOWN.get(r['district'], ''),
                         month=r['month'], tags=tags_for(what), date=datetime.date.fromisoformat(r['finished'])))
    jobs.sort(key=lambda j: (j['date'], j.get('ref') or 0), reverse=True)
    return jobs


JOBS_DONE = load_jobs()
_newest = max((j['date'] for j in JOBS_DONE), default=datetime.date(2026, 12, 16))

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://cunninghamandbaker.co.uk'
BIZ = f'{SITE}/#business'
PHONE, PHONE_TEL, EMAIL = '07534 632490', '+447534632490', 'info@cunninghamandbaker.co.uk'
UPDATED, UPDATED_ISO = _newest.strftime('%B %Y'), _newest.isoformat()
CSS_V = 5
esc = lambda s: html.escape(str(s), quote=True)

TOWN_NAME = {t['slug']: t['short'] for t in TOWNS} | {'battle': 'Battle', 'rye': 'Rye', 'hailsham': 'Hailsham'}
COMMON_BY = {c['slug']: c for c in COMMON}
SERVICE_BY = {s['slug']: s for s in SERVICES}


def head(title, desc, url, ld, robots='index, follow, max-image-preview:large'):
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0d2131">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png">
<link rel="apple-touch-icon" href="/img/icon-180.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="C&amp;B">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/poppins-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css?v={CSS_V}">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>

<header class="top" id="top">
  <div class="wrap top-in">
    <a class="brand" href="/" aria-label="C&amp;B home">
      <img src="/img/house-gold.png" alt="" width="40" height="36">
      <span class="brand-name">C<span class="amp">&amp;</span>B</span>
    </a>
    <nav class="nav" aria-label="Sections">
      <a href="/#services">Services</a>
      <a href="/jobs/">Common jobs</a>
      <a href="/areas/">Areas</a>
      <a href="/#contact">Contact</a>
    </nav>
    <a class="btn btn-gold top-call" href="tel:{PHONE_TEL}">Call us now</a>
  </div>
</header>

<main id="main">
'''


def footer():
    svc = ' · '.join(f'<a href="/{s["slug"]}/">{esc(s["nav"])}</a>' for s in SERVICES)
    towns = ' · '.join(f'<a href="/areas/{t["slug"]}/">{esc(t["short"])}</a>' for t in TOWNS)
    return f'''</main>

<footer class="foot">
  <div class="wrap foot-in">
    <img src="/img/cb-banner.jpg" alt="C&amp;B, Air conditioning, Bathrooms, Plumbing" width="300" height="98" loading="lazy" decoding="async">
    <div>
      <p><a href="tel:{PHONE_TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p class="foot-links">{svc}</p>
      <p class="foot-links">{towns} · <a href="/areas/">All areas</a> · <a href="/jobs/">Common jobs</a></p>
      <p>Covering East Sussex &amp; Kent</p>
      <p class="small">C&amp;B is the trading name of Henry Cunningham and Luke Baker, Ninfield Cottage, High Street, Ninfield, East Sussex TN33 9JR. © 2026</p>
      <p class="small"><a href="/privacy.html">Privacy and cookies</a></p>
    </div>
  </div>
</footer>

<a class="call-bar" href="tel:{PHONE_TEL}">Call us now: {PHONE}</a>
</body>
</html>
'''


def crumbs(trail):
    """trail: list of (name, path or None)"""
    parts = ['<a href="/">Home</a>'] + [f'<a href="{p}">{esc(n)}</a>' if p else f'<span>{esc(n)}</span>' for n, p in trail]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">›</span> '.join(parts) + '</nav>'


def crumb_ld(trail, url):
    items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': f'{SITE}/'}]
    for i, (n, p) in enumerate(trail, start=2):
        items.append({'@type': 'ListItem', 'position': i, 'name': n, 'item': f'{SITE}{p}' if p else url})
    return {'@type': 'BreadcrumbList', 'itemListElement': items}


def faq_ld(faqs):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}


def hero(trail, eyebrow, h1, lead):
    return f'''
<section class="hero hero-sub">
  <div class="wrap hero-in">
    {crumbs(trail)}
    <p class="eyebrow">{esc(eyebrow)}</p>
    <h1>{esc(h1)}</h1>
    <p class="lead">{esc(lead)}</p>
    <div class="hero-cta">
      <a class="btn btn-gold btn-big" href="tel:{PHONE_TEL}">Call us now: {PHONE}</a>
      <a class="btn btn-line btn-big" href="/#contact">Get a free quote</a>
    </div>
  </div>
  <img class="hero-house" src="/img/house-gold.png" alt="" width="600" height="534">
</section>
'''


def faqs_html(faqs):
    rows = '\n'.join(f'      <details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f'''
<section class="section">
  <div class="wrap faq-wrap">
    <h2>Common questions</h2>
{rows}
  </div>
</section>
'''


def jobs_list(jobs, show_town=True):
    if not jobs:
        return ''
    li = '\n'.join(
        f'      <li><span>{esc(j["what"])}</span><small>{esc((TOWN_NAME.get(j["town"], "") + " " + j["district"]).strip())} · {esc(j["month"])}</small></li>' if show_town
        else f'      <li><span>{esc(j["what"])}</span><small>{esc(j["district"])} · {esc(j["month"])}</small></li>'
        for j in jobs)
    return f'    <ul class="recent">\n{li}\n    </ul>'


def cta_band():
    return f'''
<section class="section section-cream">
  <div class="wrap reviews-in">
    <div>
      <h2>Get a free quote</h2>
      <p class="section-lead">We cover East Sussex and Kent, including {esc(TOWNS_LINE)}. Call or text, or send us a few details and we'll get back to you.</p>
    </div>
    <div class="cta-pair">
      <a class="btn btn-gold btn-big" href="tel:{PHONE_TEL}">Call {PHONE}</a>
      <a class="btn btn-navy btn-big" href="/#contact">Send an enquiry</a>
    </div>
  </div>
</section>
'''


def link_grid(title, links):
    cards = '\n'.join(f'      <a class="card more-card" href="{h}">{esc(t)} <span aria-hidden="true">→</span></a>' for t, h in links)
    return f'''
<section class="section">
  <div class="wrap">
    <h2>{esc(title)}</h2>
    <div class="more-grid">
{cards}
    </div>
  </div>
</section>
'''


def updated_line():
    return f'<p class="updated">Last updated {UPDATED}</p>'


# ---------------------------------------------------------------------------
def service_page(p):
    url = f'{SITE}/{p["slug"]}/'
    trail = [(p['nav'], None)]
    related = [c for c in COMMON if c['parent'] == p['slug']]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', 'name': p['service'], 'serviceType': p['service'], 'url': url, 'provider': {'@id': BIZ},
         'areaServed': [{'@type': 'AdministrativeArea', 'name': 'East Sussex'}, {'@type': 'AdministrativeArea', 'name': 'Kent'}]},
        faq_ld(p['faqs']), crumb_ld(trail, url)]}
    blocks = '\n'.join(f'      <div class="svc-block"><h2>{esc(h)}</h2><p>{esc(t)}</p></div>' for h, t in p['sections'])
    steps = '\n'.join(f'      <li><b>{esc(h)}</b><span>{esc(t)}</span></li>' for h, t in STEPS)
    out = head(p['title'], p['desc'], url, ld) + hero(trail, 'Covering East Sussex & Kent', p['h1'], p['lead'])
    out += f'''
<section class="section">
  <div class="wrap">
    <div class="svc-blocks">
{blocks}
    </div>
  </div>
</section>

<section class="section section-navy">
  <div class="wrap">
    <h2>How it works</h2>
    <ol class="steps">
{steps}
    </ol>
  </div>
</section>
'''
    if related:
        out += link_grid('Common jobs', [(c['nav'], f'/jobs/{c["slug"]}/') for c in related])
    out += faqs_html(p['faqs']) + cta_band()
    out += link_grid('We also do', [(o['nav'], f'/{o["slug"]}/') for o in SERVICES if o['slug'] != p['slug']])
    return out + footer()


STEPS = [
    ('Get in touch', 'Call, text or send an enquiry. Tell us what the job is and roughly where you are.'),
    ('We come and look', 'We visit, look at the job properly and talk you through the options.'),
    ('A fixed price', 'You get a clear, fixed price in writing before any work starts.'),
    ('Done properly', 'We do the work, clear up after ourselves and show you how everything works.'),
]


def common_page(c):
    url = f'{SITE}/jobs/{c["slug"]}/'
    trail = [('Common jobs', '/jobs/'), (c['nav'], None)]
    done = [j for j in JOBS_DONE if c['slug'] in j['tags']][:8]
    parent = SERVICE_BY[c['parent']]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', 'name': c['service'], 'serviceType': c['service'], 'url': url, 'provider': {'@id': BIZ},
         'areaServed': [{'@type': 'City', 'name': t['name']} for t in TOWNS] + [{'@type': 'AdministrativeArea', 'name': 'East Sussex'}],
         'isRelatedTo': {'@type': 'Service', 'name': parent['service'], 'url': f'{SITE}/{parent["slug"]}/'}},
        faq_ld(c['faqs']), crumb_ld(trail, url)]}
    signs = '\n'.join(f'      <li>{esc(s)}</li>' for s in c['signs'])
    what = '\n'.join(f'      <div class="svc-block"><h3>{esc(h)}</h3><p>{esc(t)}</p></div>' for h, t in c['what'])
    out = head(c['title'], c['desc'], url, ld) + hero(trail, 'Bexhill, Hastings, St Leonards & Eastbourne', c['h1'], c['lead'])
    out += f'''
<section class="section">
  <div class="wrap two-col">
    <div>
      <h2>Signs you need us</h2>
      <ul class="ticks">
{signs}
      </ul>
    </div>
    <div>
      <h2>What we do</h2>
      <div class="svc-blocks one">
{what}
      </div>
    </div>
  </div>
</section>
'''
    if done:
        out += f'''
<section class="section section-cream">
  <div class="wrap">
    <h2>Recent jobs like this</h2>
    <p class="section-lead">Real jobs we've done recently. Every job is priced after we've seen it, and you get a fixed price before we start.</p>
{jobs_list(done)}
  </div>
</section>
'''
    out += faqs_html(c['faqs']) + cta_band()
    out += link_grid('Where we do this', [(f'{t["short"]} ({", ".join(t["districts"])})', f'/areas/{t["slug"]}/') for t in TOWNS] + [('All areas we cover', '/areas/')])
    out += link_grid('Related', [(parent['nav'], f'/{parent["slug"]}/')] + [(o['nav'], f'/jobs/{o["slug"]}/') for o in COMMON if o['parent'] == c['parent'] and o['slug'] != c['slug']][:4])
    out += f'<div class="wrap">{updated_line()}</div>\n'
    return out + footer()


def town_page(t):
    url = f'{SITE}/areas/{t["slug"]}/'
    trail = [('Areas', '/areas/'), (t['short'], None)]
    done = [j for j in JOBS_DONE if j['town'] == t['slug']][:10]
    tags = []
    for j in done:
        for g in j['tags']:
            if g not in tags:
                tags.append(g)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', 'name': f'Plumbing, heating and bathrooms in {t["name"]}', 'serviceType': 'Plumber', 'url': url, 'provider': {'@id': BIZ},
         'areaServed': [{'@type': 'City', 'name': t['name']}] + [{'@type': 'AdministrativeArea', 'name': f'{d} postcode district'} for d in t['districts']]},
        faq_ld(t['faqs']), crumb_ld(trail, url)]}
    about = '\n'.join(f'    <p>{esc(p)}</p>' for p in t['about'])
    out = head(t['title'], t['desc'], url, ld) + hero(trail, f'{t["name"]} · {", ".join(t["districts"])}', t['h1'], t['lead'])
    out += f'''
<section class="section">
  <div class="wrap prose">
    <h2>Our work in {esc(t["short"])}</h2>
{about}
  </div>
</section>
'''
    if done:
        out += f'''
<section class="section section-cream">
  <div class="wrap">
    <h2>Recent jobs in {esc(t["short"])}</h2>
    <p class="section-lead">Real jobs we've done in {esc(", ".join(t["districts"]))}.</p>
{jobs_list(done, show_town=False)}
  </div>
</section>
'''
    out += link_grid(f'What we do in {t["short"]}', [(COMMON_BY[g]['nav'], f'/jobs/{g}/') for g in tags if g in COMMON_BY] + [(s['nav'], f'/{s["slug"]}/') for s in SERVICES])
    out += f'''
<section class="section">
  <div class="wrap prose">
    <h2>Water and leaks in {esc(t["short"])}</h2>
    <p>Water across the South East is hard, so limescale builds up in taps, shower heads and valves faster than in many parts of the country. It's one of the most common reasons taps start dripping and shower valves stick.</p>
    <p>If water is leaking inside your home, turn off your stopcock (usually under the kitchen sink) and call us. For a leak in the street or on the supply pipe before your stopcock, call your water company: Southern Water covers the Hastings area (0800 820 999) and South East Water covers most of the rest of East Sussex (0333 000 3330).</p>
  </div>
</section>
'''
    out += faqs_html(t['faqs']) + cta_band()
    out += link_grid('Other areas we cover', [(o['short'], f'/areas/{o["slug"]}/') for o in TOWNS if o['slug'] != t['slug']] + [('All areas', '/areas/')])
    out += f'<div class="wrap">{updated_line()}</div>\n'
    return out + footer()


def areas_hub():
    url = f'{SITE}/areas/'
    trail = [('Areas', None)]
    ld = {'@context': 'https://schema.org', '@graph': [crumb_ld(trail, url),
          {'@type': 'ItemList', 'name': 'Areas we cover', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t['name'], 'url': f'{SITE}/areas/{t["slug"]}/'} for i, t in enumerate(TOWNS)]}]}
    cards = '\n'.join(f'''      <a class="card area-card" href="/areas/{t["slug"]}/"><b>{esc(t["name"])}</b><span>{esc(", ".join(t["districts"]))} · {sum(1 for j in JOBS_DONE if j["town"] == t["slug"])} recent jobs</span></a>''' for t in TOWNS)
    others = '\n'.join(f'      <li><b>{esc(o["name"])}</b> ({esc(o["districts"])}). {esc(o["note"])}</li>' for o in OTHER_AREAS)
    out = head('Areas We Cover: Bexhill, Hastings, St Leonards, Eastbourne & East Sussex | C&B',
               'C&B cover East Sussex and Kent from our base in Ninfield: Bexhill, Hastings, St Leonards, Eastbourne, Battle, Rye, Hailsham and nearby villages.', url, ld)
    out += hero(trail, 'Based in Ninfield, East Sussex', 'Areas we cover', f'We\'re based in Ninfield and cover East Sussex and Kent, including {TOWNS_LINE}.')
    out += f'''
<section class="section">
  <div class="wrap">
    <h2>Towns</h2>
    <div class="area-grid">
{cards}
    </div>
    <h2 class="mt">Also covering</h2>
    <ul class="ticks">
{others}
      <li><b>Kent and the rest of East Sussex.</b> Not sure if you're in our area? Call or send us a message and we'll let you know.</li>
    </ul>
  </div>
</section>
'''
    out += link_grid('Common jobs', [(c['nav'], f'/jobs/{c["slug"]}/') for c in COMMON]) + cta_band()
    return out + footer()


def jobs_hub():
    url = f'{SITE}/jobs/'
    trail = [('Common jobs', None)]
    ld = {'@context': 'https://schema.org', '@graph': [crumb_ld(trail, url),
          {'@type': 'ItemList', 'name': 'Common jobs', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': c['nav'], 'url': f'{SITE}/jobs/{c["slug"]}/'} for i, c in enumerate(COMMON)]}]}
    groups = ''
    for s in SERVICES:
        items = [c for c in COMMON if c['parent'] == s['slug']]
        if not items:
            continue
        li = '\n'.join(f'        <a class="card job-card" href="/jobs/{c["slug"]}/"><b>{esc(c["nav"])}</b><span>{esc(c["lead"].split(". ")[0].rstrip("."))}.</span></a>' for c in items)
        groups += f'''
    <h2 class="mt">{esc(s["nav"])}</h2>
    <div class="area-grid">
{li}
    </div>'''
    out = head('Common Plumbing, Heating & Bathroom Jobs | East Sussex | C&B',
               'Dripping taps, leaks under the sink, running toilets, showers, shower trays, radiators, boiler servicing and bathroom renovations across East Sussex.', url, ld)
    out += hero(trail, 'Bexhill, Hastings, St Leonards & Eastbourne', 'Common jobs we fix', 'The jobs we\'re asked about most, what usually causes them, and what we do about them.')
    out += f'''
<section class="section">
  <div class="wrap">{groups}
  </div>
</section>
'''
    out += link_grid('Areas we cover', [(t['short'], f'/areas/{t["slug"]}/') for t in TOWNS] + [('All areas', '/areas/')]) + cta_band()
    return out + footer()


def sitemap(paths):
    rows = '\n'.join(f'  <url><loc>{SITE}{p}</loc><lastmod>{UPDATED_ISO}</lastmod></url>' for p in paths)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}\n</urlset>\n'


def llms_txt():
    lines = ['# C&B (Cunningham & Baker)', '',
             '> Plumbing, heating, boilers, bathrooms and air conditioning across East Sussex and Kent, based in Ninfield (TN33). '
             'Gas and air conditioning work is done by Henry Cunningham, Gas Safe registered and F-Gas certified. '
             f'Phone {PHONE}, email {EMAIL}. Fixed price in writing before any work starts.', '',
             f'Areas covered: {TOWNS_LINE}. Postcodes include ' + ', '.join(d for t in TOWNS for d in t['districts']) + ', TN31, TN33 and BN27.', '',
             '## Services']
    lines += [f'- [{s["nav"]}]({SITE}/{s["slug"]}/): {s["desc"]}' for s in SERVICES]
    lines += ['', '## Common jobs']
    lines += [f'- [{c["nav"]}]({SITE}/jobs/{c["slug"]}/): {c["desc"]}' for c in COMMON]
    lines += ['', '## Areas']
    lines += [f'- [{t["name"]}]({SITE}/areas/{t["slug"]}/): {t["desc"]}' for t in TOWNS]
    lines += ['', '## Reviews', '- [Checkatrade profile](https://www.checkatrade.com/trades/cunninghambaker)', '']
    return '\n'.join(lines)


if __name__ == '__main__':
    written = []
    def write(path, text):
        f = ROOT / path.strip('/') / 'index.html' if path.endswith('/') else ROOT / path.strip('/')
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text)
        written.append(path)
    for s in SERVICES:
        write(f'/{s["slug"]}/', service_page(s))
    for c in COMMON:
        write(f'/jobs/{c["slug"]}/', common_page(c))
    for t in TOWNS:
        write(f'/areas/{t["slug"]}/', town_page(t))
    write('/areas/', areas_hub())
    write('/jobs/', jobs_hub())
    pages = ['/'] + [w for w in written]
    (ROOT / 'sitemap.xml').write_text(sitemap(pages + ['/privacy.html']))
    (ROOT / 'llms.txt').write_text(llms_txt())
    print(f'built {len(written)} pages')
