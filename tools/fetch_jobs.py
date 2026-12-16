"""Fetches finished jobs from the C&B job app for the website (job type, postcode district and month only).

Writes tools/jobs_live.json. Uses the same public key as the enquiry form; the database function
website_jobs() only ever returns those four fields, and holds back titles containing a customer's name.
"""
import json, pathlib, urllib.request

URL = 'https://sbkhayldmeuatszvmwxx.supabase.co/rest/v1/rpc/website_jobs'
KEY = 'sb_publishable_T7uSCj3HzQPmVGt3LE95HA_Vz8LviT1'
OUT = pathlib.Path(__file__).parent / 'jobs_live.json'

req = urllib.request.Request(URL, data=b'{}', method='POST',
                             headers={'apikey': KEY, 'Content-Type': 'application/json', 'Accept': 'application/json'})
with urllib.request.urlopen(req, timeout=30) as r:
    rows = json.load(r)
rows = [{k: row.get(k) for k in ('ref', 'what', 'district', 'month', 'finished')} for row in rows]
rows.sort(key=lambda x: (x['finished'] or '', x['ref'] or 0), reverse=True)
OUT.write_text(json.dumps(rows, indent=1, ensure_ascii=False) + '\n')
print(f'{len(rows)} finished jobs')
