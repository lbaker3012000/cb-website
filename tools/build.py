"""Builds every page of the C&B website (cunninghamandbaker.co.uk).

Run from the repository root:  python3 tools/build.py
Content lives in tools/content.py; finished jobs arrive daily from the job app (tools/jobs_live.json).
Design: dark navy, gold and cream, Geist type (css/site.css). No photos on purpose.
"""
import html, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import datetime, re
from content import (SERVICES, COMMON, TOWNS, OTHER_AREAS, JOBS_DONE as HAND_JOBS, TOWNS_LINE,
                     CHECKATRADE, REVIEWS, ICONS, SERVICE_ROWS, TIPS, TELL)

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
CSS_V = 7
GAS_SAFE_NO, FGAS_NO = '986590', 'FGAS3029408'
GSC = '<meta name="google-site-verification" content="TLN8TwroaI95GrN9q3Tgmts9U_lkfYRWjyepFagCLv0" />'
LEGAL = 'C&amp;B is the trading name of Henry Cunningham and Luke Baker, Ninfield Cottage, High Street, Ninfield, East Sussex TN33 9JR.'
esc = lambda s: html.escape(str(s), quote=True)

TOWN_NAME = {t['slug']: t['short'] for t in TOWNS} | {'battle': 'Battle', 'rye': 'Rye', 'hailsham': 'Hailsham'}
COMMON_BY = {c['slug']: c for c in COMMON}
SERVICE_BY = {s['slug']: s for s in SERVICES}
ROW_BY = {r[0]: r for r in SERVICE_ROWS}

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>'
UP = '<svg class="arr" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'


def icon(key):
    d = ICONS.get(key)
    return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>' if d else ''


def gold_last(text):
    """Wrap the last word of a heading in <em> (gold), like the home page."""
    words = esc(text).rsplit(' ', 1)
    return f'{words[0]} <em>{words[1]}</em>' if len(words) == 2 else f'<em>{words[0]}</em>'


# ---------------------------------------------------------------------------
# Shared pieces
# ---------------------------------------------------------------------------
NAV = [('Services', '/#services'), ('Common jobs', '/jobs/'), ('Areas', '/areas/'), ('Reviews', '/#reviews'), ('Contact', '/#contact')]


def head(title, desc, url, ld, robots='index, follow, max-image-preview:large', extra=''):
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{extra}<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#081927">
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
<link rel="preload" href="/fonts/geist-variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css?v={CSS_V}">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
{header()}
<main id="main">
'''


def header():
    links = '\n'.join(f'      <a href="{h}">{n}</a>' for n, h in NAV)
    return f'''<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="/" aria-label="C&amp;B home"><img src="/img/house-gold.png" alt="" width="38" height="34"><span>C<i>&amp;</i>B</span></a>
    <nav class="nav" aria-label="Main">
{links}
    </nav>
    <a class="btn" href="/#contact">Free quote</a>
    <details class="menu">
      <summary aria-label="Menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></summary>
      <nav aria-label="Menu">
{links}
        <a href="tel:{PHONE_TEL}">Call {PHONE}</a>
      </nav>
    </details>
  </div>
</header>'''


def footer(script=''):
    svc = ' · '.join(f'<a href="/{s}/">{esc(n)}</a>' for s, n, _ in SERVICE_ROWS)
    towns = ' · '.join(f'<a href="/areas/{t["slug"]}/">{esc(t["short"])}</a>' for t in TOWNS)
    return f'''</main>

<footer class="foot">
  <div class="wrap foot-in">
    <div>
      <a class="brand" href="/"><span>C<i>&amp;</i>B</span></a>
      <p style="margin-top:12px">Plumbing, heating and bathrooms across East Sussex &amp; Kent.</p>
    </div>
    <div>
      <p><a href="tel:{PHONE_TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p class="foot-links">{svc}</p>
      <p class="foot-links">{towns} · <a href="/areas/">All areas</a> · <a href="/jobs/">Common jobs</a></p>
      <p>Gas Safe registered no. {GAS_SAFE_NO} · F-Gas certificate no. {FGAS_NO}</p>
      <p>{LEGAL} © 2026 · <a href="/privacy.html">Privacy and cookies</a></p>
    </div>
  </div>
</footer>

<a class="call-bar" href="tel:{PHONE_TEL}">Call us: {PHONE}</a>
{script}</body>
</html>
'''


def crumbs(trail):
    parts = ['<a href="/">Home</a>'] + [f'<a href="{p}">{esc(n)}</a>' if p else f'<span>{esc(n)}</span>' for n, p in trail]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' / '.join(parts) + '</nav>'


def crumb_ld(trail, url):
    items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': f'{SITE}/'}]
    for i, (n, p) in enumerate(trail, start=2):
        items.append({'@type': 'ListItem', 'position': i, 'name': n, 'item': f'{SITE}{p}' if p else url})
    return {'@type': 'BreadcrumbList', 'itemListElement': items}


def faq_ld(faqs):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}


def actions():
    return f'''<div class="actions"><a class="btn" href="/#contact">Get a free quote {ARROW}</a><a class="tlink" href="tel:{PHONE_TEL}">{PHONE}</a></div>'''


def sub_hero(trail, eyebrow, h1, lead):
    return f'''
<section class="sub-hero">
  <div class="wrap">
    {crumbs(trail)}
    <p class="eyebrow" style="margin-top:26px">{esc(eyebrow)}</p>
    <h1>{gold_last(h1)}</h1>
    <p class="lead">{esc(lead)}</p>
    {actions()}
    <p class="fine">Fixed price agreed before work begins</p>
  </div>
</section>
'''


def rows(items, cls=''):
    """items: (href, icon_key or None, title, small)"""
    out = '\n'.join(f'      <a class="row" href="{h}">{icon(k) if k else ""}<span><b>{esc(t)}</b>{f"<small>{esc(s)}</small>" if s else ""}</span>{UP}</a>' for h, k, t, s in items)
    return f'<div class="rows {cls}">\n{out}\n    </div>'


def service_rows(exclude=None):
    return rows([(f'/{s}/', s, n, small) for s, n, small in SERVICE_ROWS if s != exclude])


def faqs_html(faqs, paper=False):
    items = '\n'.join(f'      <details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f'''
<section class="block{' paper' if paper else ''}">
  <div class="wrap split">
    <div><p class="eyebrow">Questions</p><h2>Common questions</h2></div>
    <div>
{items}
    </div>
  </div>
</section>
'''


def cta_band():
    return f'''
<section class="block band">
  <div class="wrap split">
    <div><p class="eyebrow">Contact C&amp;B</p><h2>Get a free <em>quote.</em></h2></div>
    <div>
      <p class="lead">We cover East Sussex and Kent, including {esc(TOWNS_LINE)}. Call or text, or send us a few details and we\'ll get back to you.</p>
      {actions()}
    </div>
  </div>
</section>
'''


def review_html(r, single=True):
    q = f'''<blockquote>“{esc(r["quote"])}”</blockquote><p class="by"><b>{esc(r["name"])}</b> &nbsp;/&nbsp; {esc(r["job"])} · {esc(r["district"])}</p>'''
    return f'<figure class="review-one slide">{q}</figure>' if single else f'<figure class="slide">{q}</figure>'


def review_for(district=None, words=()):
    for r in REVIEWS:
        if district and r['district'] == district:
            return r
    for r in REVIEWS:
        if any(w in (r['job'] + ' ' + r['quote']).lower() for w in words):
            return r
    return None


def jobs_list(jobs, show_town=True):
    if not jobs:
        return ''
    li = []
    for j in jobs:
        where = (TOWN_NAME.get(j['town'], '') + ' ' + j['district']).strip() if show_town else j['district']
        li.append(f'      <li><span>{esc(j["what"])}</span><small>{esc(where)} · {esc(j["month"])}</small></li>')
    return '    <ul class="recent">\n' + '\n'.join(li) + '\n    </ul>'


def badges():
    return (f'<div class="badges">'
            f'<a class="badge" href="https://www.gassaferegister.co.uk/" target="_blank" rel="noopener"><span class="badge-k">Gas Safe registered</span><b>{GAS_SAFE_NO}</b></a>'
            f'<div class="badge"><span class="badge-k">F-Gas certified</span><b>{FGAS_NO}</b></div></div>')


def updated_line():
    return f'<div class="wrap"><p class="updated">Last updated {UPDATED}</p></div>'


def business_ld():
    return {'@type': ['Plumber', 'HVACBusiness'], '@id': BIZ, 'name': 'C&B', 'alternateName': 'Cunningham & Baker',
            'description': 'Plumbing, heating and boilers, bathrooms, air conditioning and small building work across East Sussex and Kent.',
            'url': f'{SITE}/', 'telephone': PHONE_TEL, 'email': EMAIL, 'logo': f'{SITE}/img/icon-512.png', 'image': f'{SITE}/img/share.jpg',
            'address': {'@type': 'PostalAddress', 'streetAddress': 'Ninfield Cottage, High Street', 'addressLocality': 'Ninfield',
                        'addressRegion': 'East Sussex', 'postalCode': 'TN33 9JR', 'addressCountry': 'GB'},
            'areaServed': [{'@type': 'AdministrativeArea', 'name': 'East Sussex'}, {'@type': 'AdministrativeArea', 'name': 'Kent'}]
                          + [{'@type': 'City', 'name': t['name'], 'url': f'{SITE}/areas/{t["slug"]}/'} for t in TOWNS]
                          + [{'@type': 'City', 'name': n} for n in ['Battle', 'Rye', 'Hailsham']],
            'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Services', 'itemListElement': [
                {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': SERVICE_BY[s]['service'], 'url': f'{SITE}/{s}/'}} for s, _, _ in SERVICE_ROWS]},
            'knowsAbout': ['Plumbing', 'Boilers', 'Central heating', 'Bathroom installation', 'Air conditioning', 'Carpentry']
                          + [c['service'] for c in COMMON],
            'sameAs': [CHECKATRADE['url']],
            'hasCredential': [
                {'@type': 'EducationalOccupationalCredential', 'name': f'Gas Safe Register registration {GAS_SAFE_NO}',
                 'recognizedBy': {'@type': 'Organization', 'name': 'Gas Safe Register', 'url': 'https://www.gassaferegister.co.uk/'}},
                {'@type': 'EducationalOccupationalCredential', 'name': f'F-Gas certificate {FGAS_NO}'}]}


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
def home_page():
    url = f'{SITE}/'
    ld = {'@context': 'https://schema.org', '@graph': [business_ld(),
          {'@type': 'WebSite', '@id': f'{SITE}/#website', 'url': url, 'name': 'C&B', 'alternateName': 'Cunningham & Baker', 'inLanguage': 'en-GB', 'publisher': {'@id': BIZ}}]}
    slides = '\n'.join('        ' + review_html(r, single=False) for r in REVIEWS)
    chips = '\n'.join(f'          <label><input type="radio" name="service" value="{esc(v)}"><span>{esc(v)}</span></label>'
                      for v in ['Plumbing', 'Heating or boiler', 'Bathroom', 'Air conditioning', 'Building work', 'Something else'])
    common_pills = ''.join(f'<a href="/jobs/{c["slug"]}/">{esc(c["nav"])}</a>' for c in COMMON)
    town_pills = ''.join(f'<a href="/areas/{t["slug"]}/">{esc(t["short"])}</a>' for t in TOWNS) + '<a href="/areas/">All areas</a>'
    out = head('Plumbing, Heating, Air Con & Bathrooms in East Sussex | C&B',
               'C&B fit air conditioning, boilers, bathrooms and plumbing across East Sussex and Kent, including Bexhill, Hastings and Eastbourne. Fixed prices, tidy work. Call 07534 632490 for a free quote.',
               url, ld, extra=GSC + '\n')
    out += f'''
<section class="hero">
  <div class="wrap hero-in">
    <div>
      <a class="trust" href="#reviews"><b>{CHECKATRADE["score"]}/10</b><span>Checkatrade · {CHECKATRADE["count"]} reviews</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v16m-6-6 6 6 6-6"/></svg></a>
      <h1>Plumbing,<br>heating &amp;<br><em>bathrooms.</em></h1>
      <p class="lead">Boiler servicing, air conditioning and full bathroom installations across East Sussex and Kent.</p>
      {actions()}
      <p class="fine">Fixed price agreed before work begins</p>
    </div>
    <div id="services">
      <p class="eyebrow" style="margin-bottom:14px">Our services</p>
      {service_rows()}
    </div>
  </div>
</section>

<section class="block paper" id="reviews">
  <div class="wrap proof">
    <div class="score">
      <strong>{CHECKATRADE["score"]}<span>/10</span></strong>
      <p>on Checkatrade from {CHECKATRADE["count"]} reviews</p>
      <a href="{CHECKATRADE["url"]}" target="_blank" rel="noopener">View on Checkatrade <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg></a>
    </div>
    <div class="quotes">
      <div class="slides" id="slides" tabindex="0" aria-label="Customer reviews">
{slides}
      </div>
      <div class="slide-nav"><button type="button" data-step="-1" aria-label="Previous review">{ARROW}</button><button type="button" data-step="1" aria-label="Next review">{ARROW}</button></div>
    </div>
  </div>
</section>

<section class="block" id="why">
  <div class="wrap">
    <p class="eyebrow">Why C&amp;B</p>
    <h2>Done properly, <em>priced up front.</em></h2>
    <div class="cols">
      <div><h3>A fixed price, up front</h3><p>We look at the job and give you a clear price before we start, so there are no surprises on the invoice.</p></div>
      <div><h3>Qualified for the job</h3><p>Gas work is carried out by a Gas Safe registered engineer, and air conditioning by an F-Gas certified engineer. You can check us on the <a href="https://www.gassaferegister.co.uk/" target="_blank" rel="noopener">Gas Safe Register</a>.</p></div>
      <div><h3>Local and reachable</h3><p>A small team covering East Sussex and Kent. You\'ll talk to the people who do the work.</p></div>
      <div><h3>Tidy and careful</h3><p>Dust sheets down, mess cleared away, and we\'ll show you how everything works before we leave.</p></div>
    </div>
    {badges()}
  </div>
</section>

<section class="block paper">
  <div class="wrap feature">
    <div>
      <p class="eyebrow">Bathroom installations</p>
      <h2>One quote for the full refit.</h2>
      <p class="lead">Moving a shower often means moving pipework, rebuilding part of a wall and replacing tiles. C&amp;B can include the plumbing, carpentry and tiling in the same quotation.</p>
      <div class="actions"><a class="btn dark" href="/bathrooms/">Explore bathrooms {ARROW}</a></div>
    </div>
    <div class="trio">
      <div><b>Plumbing</b><p>New pipework, showers, toilets, baths and basins, all tested before we leave.</p></div>
      <div><b>Carpentry</b><p>Boxing in, stud walls and the timber work that goes with moving things around.</p></div>
      <div><b>Tiling and finishing</b><p>Tiling, sealing and making good, so the room is finished properly.</p></div>
    </div>
  </div>
</section>

<section class="block band" id="area">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Where we work</p>
      <h2>East Sussex <em>&amp; Kent.</em></h2>
      <p class="lead">We\'re based in East Sussex and cover {esc(TOWNS_LINE)}.</p>
    </div>
    <div>
      <h3>Areas</h3>
      <div class="pills">{town_pills}</div>
      <h3 style="margin-top:30px">Common jobs</h3>
      <div class="pills">{common_pills}</div>
    </div>
  </div>
</section>

<section class="block" id="contact">
  <div class="wrap contact">
    <div>
      <p class="eyebrow">Contact C&amp;B</p>
      <h2>Request a <em>quote.</em></h2>
      <a class="tel" href="tel:{PHONE_TEL}">{PHONE}</a>
      <a class="tlink mail" href="mailto:{EMAIL}">{EMAIL}</a>
      <h3 style="margin-top:34px">East Sussex &amp; Kent</h3>
      <p class="lead">Tell us a little about the job and we\'ll get back to you as soon as we can. Not sure if you\'re in our area? Just ask.</p>
    </div>
    <form class="enquiry" id="enquiry" novalidate>
      <fieldset class="chips">
        <legend>What do you need?</legend>
{chips}
      </fieldset>
      <label>Your name<input name="name" autocomplete="name" required maxlength="120"></label>
      <div class="two">
        <label>Phone<input name="phone" type="tel" autocomplete="tel" inputmode="tel" maxlength="40"></label>
        <label>Email<input name="email" type="email" autocomplete="email" maxlength="160"></label>
      </div>
      <div class="two">
        <label>Address<input name="address" autocomplete="street-address" maxlength="300"></label>
        <label>Postcode<input name="postcode" autocomplete="postal-code" maxlength="12"></label>
      </div>
      <label>Tell us about the job<textarea name="message" rows="4" maxlength="3000" placeholder="e.g. leaking tap in the kitchen, or a quote for air con in the lounge"></textarea></label>
      <input class="hp" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
      <p class="form-privacy">We\'ll only use your details to reply to your enquiry and quote for the job. See our <a href="/privacy.html">privacy notice</a>.</p>
      <button class="btn wide" type="submit">Send enquiry</button>
      <p class="form-note" id="form-note" role="status"></p>
    </form>
  </div>
</section>
'''
    script = '''<script>
document.querySelectorAll('.slide-nav button').forEach(b => b.addEventListener('click', () => {
  const s = document.getElementById('slides'); s.scrollBy({ left: s.clientWidth * Number(b.dataset.step), behavior: 'smooth' });
}));
</script>
<script src="/js/site.js?v=8"></script>
'''
    return out + footer(script)


def service_page(p):
    url = f'{SITE}/{p["slug"]}/'
    trail = [(p['nav'], None)]
    related = [c for c in COMMON if c['parent'] == p['slug']]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', 'name': p['service'], 'serviceType': p['service'], 'url': url, 'provider': {'@id': BIZ},
         'areaServed': [{'@type': 'AdministrativeArea', 'name': 'East Sussex'}, {'@type': 'AdministrativeArea', 'name': 'Kent'}]},
        faq_ld(p['faqs']), crumb_ld(trail, url)]}
    cols = '\n'.join(f'      <div><h3>{esc(h)}</h3><p>{esc(t)}</p></div>' for h, t in p['sections'])
    tips = '\n'.join(f'      <div><b>{esc(h)}</b><p>{esc(t)}</p></div>' for h, t in TIPS.get(p['slug'], []))
    words = {'plumbing': ('tap', 'plumb'), 'bathrooms': ('bathroom', 'shower'), 'heating-and-boilers': ('heat', 'boiler')}.get(p['slug'], ())
    rev = review_for(words=words) if words else None
    out = head(p['title'], p['desc'], url, ld) + sub_hero(trail, 'Covering East Sussex & Kent', p['h1'], p['lead'])
    out += f'''
<section class="block">
  <div class="wrap">
    <p class="eyebrow">What we do</p>
    <h2>{esc(p["nav"])}</h2>
    <div class="cols">
{cols}
    </div>
    {badges() if p["slug"] in ("heating-and-boilers", "air-conditioning") else ""}
  </div>
</section>
'''
    if tips:
        out += f'''
<section class="block band">
  <div class="wrap split">
    <div><p class="eyebrow">Before you get in touch</p><h2>Help us bring the <em>right parts.</em></h2></div>
    <div class="tips">
{tips}
    </div>
  </div>
</section>
'''
    if related:
        out += f'''
<section class="block">
  <div class="wrap split">
    <div><p class="eyebrow">Common jobs</p><h2>Jobs we\'re asked about most</h2></div>
    {rows([(f"/jobs/{c['slug']}/", None, c["nav"], c["lead"].split(". ")[0].rstrip(".") + ".") for c in related])}
  </div>
</section>
'''
    if rev:
        out += f'''
<section class="block paper">
  <div class="wrap">
    {review_html(rev)}
    <p class="by" style="margin-top:18px"><a href="{CHECKATRADE["url"]}" target="_blank" rel="noopener">{CHECKATRADE["score"]}/10 on Checkatrade from {CHECKATRADE["count"]} reviews</a></p>
  </div>
</section>
'''
    out += faqs_html(p['faqs']) + cta_band()
    out += f'''
<section class="block">
  <div class="wrap split">
    <div><p class="eyebrow">Also from C&amp;B</p><h2>Other services</h2></div>
    {service_rows(exclude=p["slug"])}
  </div>
</section>
'''
    return out + footer()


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
    signs = '\n'.join(f'        <li>{esc(s)}</li>' for s in c['signs'])
    what = '\n'.join(f'      <div><b>{esc(h)}</b><p>{esc(t)}</p></div>' for h, t in c['what'])
    out = head(c['title'], c['desc'], url, ld) + sub_hero(trail, 'Bexhill, Hastings, St Leonards & Eastbourne', c['h1'], c['lead'])
    if c['slug'] == 'boiler-servicing':
        out += f'<div class="wrap" style="padding-top:28px">{badges()}</div>'
    out += f'''
<section class="block">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Signs you need us</p>
      <h2>Sound familiar?</h2>
      <ul class="ticks">
{signs}
      </ul>
    </div>
    <div>
      <p class="eyebrow" style="margin-bottom:14px">What we do</p>
      <div class="tips">
{what}
      </div>
    </div>
  </div>
</section>
'''
    if TELL.get(c['slug']):
        out += f'''
<section class="block band">
  <div class="wrap split">
    <div><p class="eyebrow">Before you get in touch</p><h2>Help us bring the <em>right parts.</em></h2></div>
    <div><p class="lead">{esc(TELL[c["slug"]])}</p>{actions()}</div>
  </div>
</section>
'''
    if done:
        out += f'''
<section class="block paper">
  <div class="wrap split">
    <div><p class="eyebrow">Recent work</p><h2>Recent jobs like this</h2><p class="section-lead">Real jobs we\'ve done recently. Every job is priced after we\'ve seen it, and you get a fixed price before we start.</p></div>
    <div>
{jobs_list(done)}
    </div>
  </div>
</section>
'''
    out += faqs_html(c['faqs'])
    out += f'''
<section class="block band">
  <div class="wrap split">
    <div><p class="eyebrow">Where we do this</p><h2>Across East Sussex</h2></div>
    <div>
      <div class="pills">{"".join(f'<a href="/areas/{t["slug"]}/">{esc(t["short"])} ({", ".join(t["districts"])})</a>' for t in TOWNS)}<a href="/areas/">All areas</a></div>
      <h3 style="margin-top:30px">Related</h3>
      <div class="pills"><a href="/{parent["slug"]}/">{esc(parent["nav"])}</a>{"".join(f'<a href="/jobs/{o["slug"]}/">{esc(o["nav"])}</a>' for o in COMMON if o["parent"] == c["parent"] and o["slug"] != c["slug"])}</div>
    </div>
  </div>
</section>
'''
    out += cta_band() + updated_line()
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
    # A review from this town if we have one, otherwise from nearby (its postcode district is shown, so it stays honest)
    rev = next((r for r in REVIEWS if r['district'] in t['districts']), None) or next((r for d in ('TN38', 'TN39', 'BN21') for r in REVIEWS if r['district'] == d), None)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', 'name': f'Plumbing, heating and bathrooms in {t["name"]}', 'serviceType': 'Plumber', 'url': url, 'provider': {'@id': BIZ},
         'areaServed': [{'@type': 'City', 'name': t['name']}] + [{'@type': 'AdministrativeArea', 'name': f'{d} postcode district'} for d in t['districts']]},
        faq_ld(t['faqs']), crumb_ld(trail, url)]}
    about = '\n'.join(f'      <p class="lead" style="margin-bottom:16px">{esc(p)}</p>' for p in t['about'])
    out = head(t['title'], t['desc'], url, ld) + sub_hero(trail, f'{t["name"]} · {", ".join(t["districts"])}', t['h1'], t['lead'])
    out += f'''
<section class="block">
  <div class="wrap split">
    <div><p class="eyebrow">Our work in {esc(t["short"])}</p><h2>Local, and <em>close by.</em></h2></div>
    <div>
{about}
    </div>
  </div>
</section>
'''
    score = f'<p class="by" style="margin-top:14px"><a href="{CHECKATRADE["url"]}" target="_blank" rel="noopener">Rated {CHECKATRADE["score"]}/10 on Checkatrade from {CHECKATRADE["count"]} reviews</a></p>'
    if done:
        out += f'''
<section class="block paper">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Recent work</p><h2>Recent jobs in {esc(t["short"])}</h2>
      {review_html(rev) if rev else ""}
      {score}
    </div>
    <div>
{jobs_list(done, show_town=False)}
    </div>
  </div>
</section>
'''
    else:
        out += f'''
<section class="block paper">
  <div class="wrap split">
    <div><p class="eyebrow">Reviews</p><h2>What our customers say</h2></div>
    <div>
      {review_html(rev) if rev else ""}
      {score}
    </div>
  </div>
</section>
'''
    out += f'''
<section class="block">
  <div class="wrap split">
    <div><p class="eyebrow">What we do</p><h2>In {esc(t["short"])}</h2></div>
    {rows([(f"/jobs/{g}/", None, COMMON_BY[g]["nav"], "") for g in tags if g in COMMON_BY] + [(f"/{s}/", s, n, small) for s, n, small in SERVICE_ROWS])}
  </div>
</section>

<section class="block band">
  <div class="wrap split">
    <div><p class="eyebrow">Water and leaks</p><h2>If something\'s leaking in {esc(t["short"])}</h2></div>
    <div>
      <p class="lead" style="margin-bottom:16px">Water across the South East is hard, so limescale builds up in taps, shower heads and valves faster than in many parts of the country. It\'s one of the most common reasons taps start dripping and shower valves stick.</p>
      <p class="lead">If water is leaking inside your home, turn off your stopcock (usually under the kitchen sink) and call us. For a leak in the street or on the supply pipe before your stopcock, call your water company: Southern Water covers the Hastings area (0800 820 999) and South East Water covers most of the rest of East Sussex (0333 000 3330).</p>
    </div>
  </div>
</section>
'''
    out += faqs_html(t['faqs'], paper=True)
    out += f'''
<section class="block">
  <div class="wrap split">
    <div><p class="eyebrow">Nearby</p><h2>Other areas we cover</h2></div>
    <div class="pills">{"".join(f'<a href="/areas/{o["slug"]}/">{esc(o["short"])}</a>' for o in TOWNS if o["slug"] != t["slug"])}<a href="/areas/">All areas</a></div>
  </div>
</section>
'''
    out += cta_band() + updated_line()
    return out + footer()


def areas_hub():
    url = f'{SITE}/areas/'
    trail = [('Areas', None)]
    ld = {'@context': 'https://schema.org', '@graph': [crumb_ld(trail, url),
          {'@type': 'ItemList', 'name': 'Areas we cover', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t['name'], 'url': f'{SITE}/areas/{t["slug"]}/'} for i, t in enumerate(TOWNS)]}]}
    town_rows = rows([(f'/areas/{t["slug"]}/', None, t['name'], f'{", ".join(t["districts"])} · {sum(1 for j in JOBS_DONE if j["town"] == t["slug"])} recent jobs') for t in TOWNS])
    others = '\n'.join(f'        <li><b>{esc(o["name"])}</b> ({esc(o["districts"])}). {esc(o["note"])}</li>' for o in OTHER_AREAS)
    out = head('Areas We Cover: Bexhill, Hastings, St Leonards, Eastbourne & East Sussex | C&B',
               'C&B cover East Sussex and Kent: Bexhill, Hastings, St Leonards, Eastbourne, Battle, Rye, Hailsham and nearby villages.', url, ld)
    out += sub_hero(trail, 'Based in East Sussex', 'Areas we cover', f'We cover East Sussex and Kent, including {TOWNS_LINE}.')
    out += f'''
<section class="block">
  <div class="wrap split">
    <div><p class="eyebrow">Towns</p><h2>Where we work <em>most.</em></h2></div>
    {town_rows}
  </div>
</section>

<section class="block band">
  <div class="wrap split">
    <div><p class="eyebrow">Also covering</p><h2>Nearby towns and villages</h2></div>
    <div>
      <ul class="ticks">
{others}
        <li><b>Kent and the rest of East Sussex.</b> Not sure if you\'re in our area? Call or send us a message and we\'ll let you know.</li>
      </ul>
    </div>
  </div>
</section>
'''
    out += cta_band()
    return out + footer()


def jobs_hub():
    url = f'{SITE}/jobs/'
    trail = [('Common jobs', None)]
    ld = {'@context': 'https://schema.org', '@graph': [crumb_ld(trail, url),
          {'@type': 'ItemList', 'name': 'Common jobs', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': c['nav'], 'url': f'{SITE}/jobs/{c["slug"]}/'} for i, c in enumerate(COMMON)]}]}
    groups = ''
    for s, n, _ in SERVICE_ROWS:
        items = [c for c in COMMON if c['parent'] == s]
        if not items:
            continue
        groups += f'''
<section class="block{" band" if len(groups) % 2 else ""}">
  <div class="wrap split">
    <div><p class="eyebrow">{esc(n)}</p><h2>{esc(n)}</h2></div>
    {rows([(f"/jobs/{c['slug']}/", None, c["nav"], c["lead"].split(". ")[0].rstrip(".") + ".") for c in items])}
  </div>
</section>
'''
    out = head('Common Plumbing, Heating & Bathroom Jobs | East Sussex | C&B',
               'Dripping taps, leaks under the sink, running toilets, showers, shower trays, radiators, boiler servicing and bathroom renovations across East Sussex.', url, ld)
    out += sub_hero(trail, 'Bexhill, Hastings, St Leonards & Eastbourne', 'Common jobs we fix', 'The jobs we\'re asked about most, what usually causes them, and what we do about them.')
    out += groups + cta_band()
    return out + footer()


def privacy_page():
    url = f'{SITE}/privacy.html'
    body = (pathlib.Path(__file__).parent / 'privacy_body.html').read_text()
    ld = {'@context': 'https://schema.org', '@graph': [crumb_ld([('Privacy and cookies', None)], url)]}
    out = head('Privacy and cookies | C&B', 'How C&B uses the personal information you give us, and our use of cookies.', url, ld)
    out += f'''
<section class="sub-hero">
  <div class="wrap">
    {crumbs([("Privacy and cookies", None)])}
    <h1 style="margin-top:26px">Privacy and <em>cookies.</em></h1>
    <p class="lead">Last updated: 6 December 2026</p>
  </div>
</section>
<section class="block">
  <div class="wrap prose">
{body}
  </div>
</section>
'''
    return out + footer()


def not_found_page():
    out = head('Page not found | C&B', 'Page not found.', f'{SITE}/404.html', {'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'Page not found'}, robots='noindex')
    out += f'''
<section class="sub-hero">
  <div class="wrap">
    <h1>Page not <em>found.</em></h1>
    <p class="lead">Sorry, that page doesn\'t exist. It may have moved, or the link may be wrong. To get a quote or ask about a job, call or text {PHONE}.</p>
    <div class="actions"><a class="btn" href="/">Go to the home page {ARROW}</a><a class="tlink" href="tel:{PHONE_TEL}">{PHONE}</a></div>
  </div>
</section>
<section class="block">
  <div class="wrap">{service_rows()}</div>
</section>
'''
    return out + footer()


def sitemap(paths):
    rows_ = '\n'.join(f'  <url><loc>{SITE}{p}</loc><lastmod>{UPDATED_ISO}</lastmod></url>' for p in paths)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows_}\n</urlset>\n'


def llms_txt():
    lines = ['# C&B (Cunningham & Baker)', '',
             '> Plumbing, heating, boilers, bathrooms, air conditioning and small building work across East Sussex and Kent. '
             f'Gas and air conditioning work is done by our own Gas Safe registered (no. {GAS_SAFE_NO}), F-Gas certified (no. {FGAS_NO}) engineer. '
             f'Rated {CHECKATRADE["score"]}/10 on Checkatrade from {CHECKATRADE["count"]} reviews. '
             f'Phone {PHONE}, email {EMAIL}. Fixed price in writing before any work starts.', '',
             f'Areas covered: {TOWNS_LINE}. Postcodes include ' + ', '.join(d for t in TOWNS for d in t['districts']) + ', TN31, TN33 and BN27.', '',
             '## Services']
    lines += [f'- [{s["nav"]}]({SITE}/{s["slug"]}/): {s["desc"]}' for s in SERVICES]
    lines += ['', '## Common jobs'] + [f'- [{c["nav"]}]({SITE}/jobs/{c["slug"]}/): {c["desc"]}' for c in COMMON]
    lines += ['', '## Areas'] + [f'- [{t["name"]}]({SITE}/areas/{t["slug"]}/): {t["desc"]}' for t in TOWNS]
    lines += ['', '## Reviews', f'- [Checkatrade profile]({CHECKATRADE["url"]})', '']
    return '\n'.join(lines)


if __name__ == '__main__':
    written = []

    def write(path, text, listed=True):
        f = ROOT / path.strip('/') / 'index.html' if path.endswith('/') else ROOT / path.strip('/')
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text)
        if listed:
            written.append(path)
    write('/', home_page())
    for s in SERVICES:
        write(f'/{s["slug"]}/', service_page(s))
    for c in COMMON:
        write(f'/jobs/{c["slug"]}/', common_page(c))
    for t in TOWNS:
        write(f'/areas/{t["slug"]}/', town_page(t))
    write('/areas/', areas_hub())
    write('/jobs/', jobs_hub())
    write('/privacy.html', privacy_page())
    write('/404.html', not_found_page(), listed=False)
    (ROOT / 'sitemap.xml').write_text(sitemap(written))
    (ROOT / 'llms.txt').write_text(llms_txt())
    print(f'built {len(written)} pages + 404')
