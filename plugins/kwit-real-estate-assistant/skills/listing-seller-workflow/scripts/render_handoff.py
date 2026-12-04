#!/usr/bin/env python3
"""Create a private, local seller continuity draft from agent-supplied evidence."""
import argparse
import html
import json
from decimal import Decimal
from pathlib import Path
import re

STAGES = ('appointment', 'launch', 'update')
KINDS = {'official', 'portal', 'listing', 'authorized-mls', 'agent', 'authorized-file', 'synthetic'}

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def normalize(s):
    return ' '.join(s.casefold().split())

def text(s):
    # Preserve prose, but never let a note create a Markdown link, tag, heading or row.
    return re.sub(r'([\\`*_\[\]<>#|])', r'\\\1', html.escape(' '.join(str(s).split()), quote=False))

def validate(d):
    require(d['mode'] in {'research', 'synthetic'}, 'invalid mode')
    synthetic = d['mode'] == 'synthetic'
    subject = normalize(d['subject'])
    require(bool(subject) and subject.startswith('synthetic ') == synthetic, 'subject/demo mode mismatch')
    sources = d['sources']
    ids = {s['id'] for s in sources}
    require(len(ids) == len(sources), 'duplicate source')
    for s in sources:
        require(s['kind'] in KINDS and s['as_of'] and s['reference'], 'source incomplete')
        require((s['kind'] == 'synthetic') == synthetic, 'fictional/real source mix')
        if not synthetic:
            require('.invalid' not in s['reference'].lower(), 'fictional/real source mix')
    def evidence(row):
        require(row['source_id'] in ids, 'missing evidence source')
    require(bool(d['as_of']), 'missing as-of date')
    stage_names = [x['stage'] for x in d['stages']]
    require(bool(stage_names) and tuple(stage_names) == STAGES[:len(stage_names)], 'expected appointment → launch → update')
    for x in d['stages']:
        require(normalize(x['subject']) == subject, 'different property or unit in handoff')
        require(bool(x['as_of']), 'missing stage date')
        for claim in x['findings']:
            evidence(claim)
        for dec in x['decisions']:
            require(dec['status'] in {'pending', 'confirmed'}, 'invalid seller decision state')
            if dec['status'] == 'confirmed':
                evidence(dec)
                ref = next(s for s in sources if s['id'] == dec['source_id'])
                require(ref['kind'] in {'agent', 'authorized-file', 'synthetic'}, 'decision needs agent/authorized deal evidence, not a public listing')
                require(normalize(dec['subject']) == subject and bool(dec['confirmed_at']), 'decision is from another subject or lacks a confirmation date')
        for activity in x.get('activity', []):
            if activity.get('count') is not None:
                require(type(activity['count']) is int and activity['count'] >= 0, 'activity counts must be nonnegative integers or unknown')
                evidence(activity)
        price = x.get('estimated_range')
        if price is not None:
            require(len(price) == 2 and 0 < Decimal(str(price[0])) <= Decimal(str(price[1])), 'invalid estimated range')
            require(x['findings'] and x.get('range_basis'), 'range needs evidence and basis')
    return d

def render(d):
    validate(d)
    out = [f'# Weatherly seller handoff | {text(d["subject"])}', '',
           '**SYNTHETIC DEMO – fictional only.**' if d['mode'] == 'synthetic' else '**Private agent draft. Not sent, posted or booked.**',
           f'As of: {text(d["as_of"])}', '']
    for x in d['stages']:
        out += [f'## {x["stage"].capitalize()} | {text(x["as_of"])}',
                'This stage is a draft. It does not replace earlier evidence.']
        for claim in x['findings']:
            out.append(f'- Finding: {text(claim["summary"])} [{text(claim["source_id"])}]')
        if x.get('estimated_range'):
            low, high = (Decimal(str(n)) for n in x['estimated_range'])
            out.append(f'- Estimated range (not seller approval): ${low:,.0f}–${high:,.0f}. {text(x["range_basis"])}')
        for dec in x['decisions']:
            label = 'Reported confirmed (verify evidence)' if dec['status'] == 'confirmed' else 'Pending'
            proof = (' [' + text(dec['source_id']) + '] ' + text(dec['confirmed_at'])) if dec['status'] == 'confirmed' else ''
            out.append(f'- Seller decision, {label}: {text(dec["summary"])}{proof}')
        for activity in x.get('activity', []):
            count = activity.get('count')
            value = 'not verified' if count is None else f'{count} [{text(activity["source_id"])}]'
            out.append(f'- {text(activity["label"])}: {value}')
        for q in x.get('unknowns', []):
            out.append(f'- Check: {text(q)}')
        for action in x.get('next_steps', []):
            out.append(f'- Draft next step: {text(action)}')
        if x.get('draft_update'):
            out += ['', '**Draft to seller (not sent)**', text(x['draft_update'])]
        out.append('')
    out.append('## Evidence ledger (supplied sources)')
    for s in d['sources']:
        out.append(f'- {text(s["id"])} | {text(s["kind"])} | {text(s["as_of"])} | {text(s["reference"])}')
    return '\n'.join(out) + '\n'

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    try:
        doc = render(json.loads(args.input.read_text(encoding='utf8')))
        with args.output.open('x', encoding='utf8') as target:
            target.write(doc)
    except (KeyError, TypeError, ValueError, ArithmeticError, OSError) as exc:
        p.exit(1, f'Cannot render handoff: {exc}\n')
    print(args.output)

if __name__ == '__main__':
    main()
