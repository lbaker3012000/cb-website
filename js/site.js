// C&B website: optional sections and the enquiry form.
// Fill these in to switch on the matching parts of the page.
const SITE = {
  checkatrade: '',          // e.g. 'https://www.checkatrade.com/trades/...'
  gasSafeNo: '',            // Henry's Gas Safe registration number
  fGasNo: '',               // Henry's F-Gas certificate number
  photos: [],               // e.g. [{ src: 'img/work/bathroom-1.jpg', caption: 'Bathroom refit, Bexhill' }]
};

// Enquiries go into the C&B job app (as a new enquiry) and a copy is emailed to info@
const SUPABASE_URL = 'https://sbkhayldmeuatszvmwxx.supabase.co';
const SUPABASE_KEY = 'sb_publishable_T7uSCj3HzQPmVGt3LE95HA_Vz8LviT1';
const EMAIL_TO = 'b42404ac59568a0692392c8032387ceb'; // FormSubmit's code for info@ (keeps the address out of the page source)

document.getElementById('yr').textContent = new Date().getFullYear();

function show(name) { document.querySelectorAll(`[data-optional="${name}"]`).forEach(el => { el.hidden = false; el.style.display = ''; }); }
document.querySelectorAll('.nav [data-optional]').forEach(el => { el.style.display = 'none'; });

if (SITE.checkatrade) {
  document.querySelectorAll('[data-fill-href="checkatrade"]').forEach(a => { a.href = SITE.checkatrade; });
  show('reviews');
}
if (SITE.gasSafeNo || SITE.fGasNo) {
  document.querySelectorAll('[data-fill="gas-safe-no"]').forEach(b => { b.textContent = SITE.gasSafeNo; });
  document.querySelectorAll('[data-fill="f-gas-no"]').forEach(b => { b.textContent = SITE.fGasNo; });
  document.querySelectorAll('.badge').forEach((b, i) => { if (!(i === 0 ? SITE.gasSafeNo : SITE.fGasNo)) b.remove(); });
  document.querySelectorAll('.badge img[data-src]').forEach(i => { i.src = i.dataset.src; });
  show('badges');
}
if (SITE.photos.length) {
  const g = document.querySelector('.gallery');
  g.innerHTML = SITE.photos.map(p => `<figure><img src="${p.src}" alt="${p.caption || 'Our work'}" loading="lazy">${p.caption ? `<figcaption>${p.caption}</figcaption>` : ''}</figure>`).join('');
  show('work');
}

const form = document.getElementById('enquiry');
const note = document.getElementById('form-note');
const say = (text, kind) => { note.textContent = text; note.className = `form-note ${kind || ''}`; };

form.addEventListener('submit', async e => {
  e.preventDefault();
  const d = Object.fromEntries(new FormData(form).entries());
  if (d.company) return; // filled in by a bot
  for (const k of Object.keys(d)) d[k] = String(d[k]).trim();
  if (!d.name) { say('Please add your name.', 'err'); form.elements.name.focus(); return; }
  if (!d.phone && !d.email) { say('Please add a phone number or email so we can get back to you.', 'err'); form.elements.phone.focus(); return; }
  if (d.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(d.email)) { say('That email address doesn\'t look quite right.', 'err'); form.elements.email.focus(); return; }
  const btn = form.querySelector('button[type=submit]');
  btn.disabled = true; btn.textContent = 'Sending…'; say('');
  const row = { name: d.name, phone: d.phone, email: d.email, address: d.address, postcode: d.postcode, service: d.service, message: d.message };
  // Never leave the button spinning: give up on any request after 12 seconds
  const timed = (url, opts, ms = 12000) => { const c = new AbortController(); const t = setTimeout(() => c.abort(), ms); return fetch(url, { ...opts, signal: c.signal }).finally(() => clearTimeout(t)); };
  // Email copy to info@ goes in the background; the page doesn't wait for it
  const mail = timed(`https://formsubmit.co/ajax/${EMAIL_TO}`, {
    method: 'POST', keepalive: true,
    headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify({
      _subject: `Website enquiry: ${d.service || 'General'} – ${d.name}`, _template: 'table', _captcha: 'false',
      Name: d.name, Phone: d.phone || '—', Email: d.email || '—', Address: d.address || '—', Postcode: d.postcode || '—',
      Service: d.service || '—', Message: d.message || '—',
    }),
  }).then(r => r.ok).catch(() => false);
  let saved = false;
  try {
    const r = await timed(`${SUPABASE_URL}/rest/v1/web_enquiries`, {
      method: 'POST',
      headers: { apikey: SUPABASE_KEY, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
      body: JSON.stringify(row),
    });
    saved = r.ok;
  } catch { /* fall back to the email result */ }
  const ok = saved || await mail;
  btn.disabled = false; btn.textContent = 'Send enquiry';
  if (ok) {
    form.reset();
    say('Thanks, your enquiry has been sent. We\'ll be in touch soon.', 'ok');
  } else {
    say('Sorry, that didn\'t send. Please call or text us on 07534 632490.', 'err');
  }
});
