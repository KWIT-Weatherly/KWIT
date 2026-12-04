#!/usr/bin/env python3
"""Render supplied research; no network, booking, credentials, or factual verification."""
import argparse, html, json
from pathlib import Path
from urllib.parse import urlparse


def validate(d):
    assert d.get('mode') in ('synthetic', 'research'), 'mode must be synthetic or research'
    assert 1 <= len(d.get('properties', [])) <= 8, 'between 1 and 8 properties required'
    sources = d.get('sources', [])
    ids = [s['id'] for s in sources]
    assert len(ids) == len(set(ids)), 'duplicate source id'
    kinds = {'official', 'listing', 'portal', 'user', 'synthetic'}
    for s in sources:
        assert s['kind'] in kinds and s.get('checked_at') and s.get('title'), 'incomplete source'
        u = urlparse(s['url'])
        assert u.scheme in ('http', 'https') and u.hostname, 'unsafe source URL'
        if d['mode'] == 'research':
            assert s['kind'] != 'synthetic' and not u.hostname.endswith('.invalid'), 'synthetic source in research'
        else:
            assert s['kind'] == 'synthetic' and u.hostname.endswith('.invalid'), 'real source in synthetic demo'
    pids = [p['id'] for p in d['properties']]
    assert len(pids) == len(set(pids)), 'duplicate property id'
    for p in d['properties']:
        assert p.get('address') and p.get('unknowns') is not None and p.get('walkthrough') is not None
        if d['mode'] == 'synthetic':
            assert p['address'].startswith('SYNTHETIC'), 'unmarked demo property'
        for f in p.get('facts', []):
            assert f.get('label') and f.get('value') and f['source_id'] in ids, 'unsourced fact'
        for h in p.get('history', []):
            assert h['type'] in ('listing_price', 'listing_status', 'recorded_transfer', 'portal_reported_sale'), 'ambiguous history type'
            assert h.get('date') and h.get('value') and h['source_id'] in ids, 'unsourced history'
    slots = d.get('itinerary', [])
    seen = set()
    for a in slots:
        assert a['property_id'] in pids and a['property_id'] not in seen, 'invalid/duplicate itinerary property'
        seen.add(a['property_id'])
        assert a['status'] in ('not requested', 'requested', 'confirmed'), 'invalid appointment status'
        if a['status'] != 'not requested':
            assert a.get('evidence_source_id') in ids, 'requested/confirmed needs evidence'
        assert a.get('arrival'), 'arrival must be explicit or TBD'
        assert isinstance(a['visit_minutes'], int) and 0 < a['visit_minutes'] <= 240
        if a.get('travel_minutes') is not None:
            assert isinstance(a['travel_minutes'], int) and a['travel_minutes'] >= 0 and a.get('travel_basis'), 'travel estimate needs basis'
    return d


def render(d):
    validate(d)
    e = lambda v: html.escape(str(v), quote=True)
    source_map = {s['id']: s for s in d['sources']}
    def cite(i):
        return '<a href="'+e(source_map[i]['url'])+'">['+e(i)+']</a>'
    def items(v):
        return '<ul>'+''.join('<li>'+e(x)+'</li>' for x in v)+'</ul>'
    out = ['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>KWIT Showing Prep</title><style>body{font:16px/1.5 system-ui,sans-serif;max-width:1000px;margin:32px auto;padding:0 24px;color:#242424}h1,h2{line-height:1.2}h2{border-top:2px solid #b51f36;padding-top:16px}h3{margin-bottom:4px}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border:1px solid #ddd;padding:9px;text-align:left;vertical-align:top}.banner{padding:16px;background:#f7f1e9;border-left:4px solid #b51f36}.muted{color:#555}a{color:#8d1a2e}.property{break-inside:avoid}@media print{body{font-size:11pt;margin:0;max-width:none}table{font-size:9pt}a{color:inherit}.property{break-inside:avoid}}</style>']
    out += ['<h1>KWIT | Showing prep</h1>', '<p class="banner">'+('SYNTHETIC DEMO - fictional properties, prices, sources and travel times. NOT A REAL TOUR.' if d['mode']=='synthetic' else 'AGENT PREP - source-based research, not a CMA or appraisal. Review before sharing.')+'</p>']
    out += ['<p><b>Tour:</b> '+e(d.get('tour_date','TBD'))+' | '+e(d.get('timezone','America/New_York'))+'<br><b>Prepared:</b> '+e(d.get('prepared_at','not recorded'))+'</p>', '<p>'+e(d.get('coverage','Coverage not stated'))+'</p>']
    for p in d['properties']:
        out += ['<section class="property"><h2>'+e(p['address'])+'</h2><table><tr><th>Fact</th><th>Evidence / caveat</th></tr>']
        for f in p.get('facts',[]):
            out += ['<tr><td>'+e(f['label'])+'</td><td>'+e(f['value'])+' '+cite(f['source_id'])+(' <br><em>'+e(f['note'])+'</em>' if f.get('note') else '')+'</td></tr>']
        out += ['</table><h3>Listing history (not completed sales)</h3><ul>']
        for h in p.get('history',[]):
            if h['type'].startswith('listing_'):out += ['<li>'+e(h['date'])+' | '+e(h['type'])+' | '+e(h['value'])+' '+cite(h['source_id'])+'</li>']
        out += ['</ul><h3>Sale / transfer evidence (separate)</h3><ul>']
        transfers = [h for h in p.get('history',[]) if not h['type'].startswith('listing_')]
        for h in transfers:out += ['<li>'+e(h['date'])+' | '+e(h['type'])+' | '+e(h['value'])+' '+cite(h['source_id'])+'</li>']
        if not transfers:out += ['<li>No transfer evidence supplied; not verified.</li>']
        out += ['</ul><h3>Unresolved / needs verification</h3>',items(p['unknowns']),'<h3>At the walkthrough</h3>',items(p['walkthrough']),'</section>']
    out += ['<h2>Compare the homes</h2><p>No ranking without buyer priorities. Different source measurements are not directly interchangeable.</p><table><tr><th>Field</th>']
    for p in d['properties']:out += ['<th>'+e(p['address'])+'</th>']
    out += ['</tr>']
    labels = list(dict.fromkeys(f['label'] for p in d['properties'] for f in p.get('facts',[])))
    for label in labels:
        out += ['<tr><th>'+e(label)+'</th>']
        for p in d['properties']:
            facts=[f for f in p.get('facts',[]) if f['label']==label]
            out += ['<td>'+('<br>'.join(e(f['value'])+' '+cite(f['source_id'])+(' ('+e(f['note'])+')' if f.get('note') else '') for f in facts) or 'Not verified')+'</td>']
        out += ['</tr>']
    out += ['</table><h2>Tentative itinerary</h2><p>Proposed times are not bookings. Agent approval, sent requests and seller confirmations are separate.</p><table><tr><th>Home</th><th>Arrival / visit</th><th>Travel after this stop</th><th>Appointment</th></tr>']
    for a in d.get('itinerary',[]):
        p=next(p for p in d['properties'] if p['id']==a['property_id'])
        travel='Not verified' if a.get('travel_minutes') is None else str(a['travel_minutes'])+' min ESTIMATE: '+a['travel_basis']
        out += ['<tr><td>'+e(p['address'])+'</td><td>'+e(a['arrival'])+' / '+str(a['visit_minutes'])+' min</td><td>'+e(travel)+'</td><td>'+e(a['status'])+((' '+cite(a['evidence_source_id'])) if a.get('evidence_source_id') else '')+'</td></tr>']
    out += ['</table><h2>Next actions</h2>',items(d.get('next_actions',[])),'<h2>Evidence ledger</h2><ul>']
    for s in d['sources']:out += ['<li>'+cite(s['id'])+' '+e(s['title'])+' | '+e(s['kind'])+' | checked '+e(s['checked_at'])+'</li>']
    return ''.join(out+['</ul><p class="muted">Prepared for agent review. Property status and access can change. No appointments or communications are created by this report builder.</p></html>'])


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('input');ap.add_argument('output');a=ap.parse_args()
    d=json.loads(Path(a.input).read_text());report=render(d)
    p=Path(a.output);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8') as f:f.write(report)
    print(p)
if __name__=='__main__':main()
