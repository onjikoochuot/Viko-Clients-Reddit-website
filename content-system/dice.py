"""Roll an article recipe for today's Article A and Article B.
Usage: python3 content-system/dice.py
Reads options from VARIETY.md and recent history from variety-log.md."""
import os, random, re

HERE = os.path.dirname(os.path.abspath(__file__))
v = open(os.path.join(HERE, 'VARIETY.md')).read()

def opts(label):
    m = re.search(r'\*\*' + re.escape(label) + r'[^*]*:\*\*[ \t]*(.*?)\n', v)
    if m and m.group(1).strip():
        return [re.sub(r'\(.*?\)', '', x).strip().strip('"') for x in m.group(1).split('|') if x.strip()]
    m = re.search(r'\*\*' + re.escape(label) + r'[^*]*:\*\*\s*\n((?:- .*\n)+)', v)
    return [re.split(r' \(', l[2:])[0].strip() for l in m.group(1).splitlines()]

KEYS = ['Opening', 'Voice register', 'Structure', 'Title pattern', 'FAQ style', 'Ending', 'Viko section on A']
AX = {k: opts(k) for k in KEYS}
imgs = [x.strip() for x in re.search(r'from this list, and neither may copy the cover\'s frame: (.*?)\. Fonts', v).group(1).split('|')]

log = os.path.join(HERE, 'variety-log.md')
hist = []
if os.path.exists(log):
    for line in open(log):
        p = [x.strip() for x in line.split('|')]
        if len(p) >= 10 and re.match(r'\d{4}-\d\d-\d\d', p[0]):
            hist.append(dict(zip(['date', 'track', 'slug'] + KEYS[:-1] + ['images'], p)))
recent = hist[-6:]
rng = random.Random()

def pick(k, used, avoid_n=None):
    pool = [o for o in AX[k] if o not in [h.get(k) for h in (recent if avoid_n is None else recent[-avoid_n:])] and o not in used]
    return rng.choice(pool or AX[k])

def roll(track, taken):
    r = {}
    for k in KEYS:
        if k == 'Viko section on A' and track == 'B':
            continue
        avoid = 3 if k in ('Voice register', 'Title pattern') else None
        r[k] = pick(k, taken.get(k, []), avoid)
        taken.setdefault(k, []).append(r[k])
    colon_recent = sum('colon' in h.get('Title pattern', '') for h in recent[-2:])
    if colon_recent and r['Title pattern'] == 'a colon title':
        r['Title pattern'] = rng.choice([o for o in AX['Title pattern'] if o != 'a colon title'])
    r['Infographics'] = ' + '.join(rng.sample(imgs, 2))
    return r

taken = {}
for t in ('A', 'B'):
    r = roll(t, taken)
    print(f'Article {t}:')
    for k, val in r.items():
        print(f'  {k}: {val}')
print('\nThen roll covers: python3 content-system/cover-pick.py <format> 3')
print('Log line: date | track | slug | opening | voice | structure | title pattern | faq | ending | infographics')
