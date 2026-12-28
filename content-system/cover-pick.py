"""Pick fresh cover combinations that are not close to recent covers.
Usage: python3 content-system/cover-pick.py [article-format] [count]
Reads axes from COVER-ENGINE.md and history from covers-log.md (same folder)."""
import os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
eng = open(os.path.join(HERE, 'COVER-ENGINE.md')).read()

def section(title):
    m = re.search(r'## ' + re.escape(title) + r'.*?\n\n(.*?)(?=\n\n|\n## )', eng, re.S)
    body = m.group(1).strip()
    if re.match(r'^\d+\. ', body):
        return [re.sub(r'^\d+\. ', '', l).strip() for l in body.splitlines() if l.strip()]
    return [x.strip() for x in re.split(r',', re.sub(r'\(.*?\)', '', body)) if x.strip()]

AXES = {
    'frame': section('Axis 1: frame'),
    'object': section('Axis 2: object family'),
    'composition': section('Axis 3: composition'),
    'treatment': section('Axis 4: treatment'),
    'colour': section('Axis 5: colour field'),
    'hook': section('Axis 6: hook placement'),
    'type': section('Axis 7: type voice'),
}

log_path = os.path.join(HERE, 'covers-log.md')
hist = []
if os.path.exists(log_path):
    for line in open(log_path):
        parts = [p.strip() for p in line.split('|')]
        if len(parts) >= 10 and re.match(r'\d{4}-\d\d-\d\d', parts[0]):
            hist.append(dict(zip(['date', 'slug', 'frame', 'object', 'composition', 'treatment', 'colour', 'hook', 'type', 'idea'], parts)))
recent = hist[-12:]
accent_recent = sum(1 for h in hist[-5:] if h['colour'].startswith('full accent'))

def type_overused(c):
    last5 = [h.get('type', '') for h in hist[-4:]]
    return sum(c['type'].split(' ')[0] in t for t in last5) >= 2

def close(c):
    for h in recent:
        if c['frame'] == h['frame']:
            return True
        if sum(c[k] == h[k] for k in ['object', 'composition', 'treatment', 'colour', 'hook']) >= 3:
            return True
        if c['object'] == h['object'] and len(recent) and h is recent[-1]:
            return True
    return False

fmt = sys.argv[1] if len(sys.argv) > 1 else 'any'
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
rng = random.Random()
out, tries = [], 0
while len(out) < n and tries < 20000:
    tries += 1
    c = {k: rng.choice(v) for k, v in AXES.items()}
    if c['colour'].startswith('full accent') and accent_recent >= 1:
        continue
    if type_overused(c) or close(c) or any(c['frame'] == o['frame'] for o in out):
        continue
    out.append(c)
total = 1
for v in AXES.values():
    total *= len(v)
print(f'Article format: {fmt}. Combinations available: {total:,}. Recent covers checked: {len(recent)}.')
for i, c in enumerate(out, 1):
    print(f"{i}. frame: {c['frame']} | object: {c['object']} | composition: {c['composition']} | treatment: {c['treatment']} | colour: {c['colour']} | hook: {c['hook']} | type: {c['type']}")
