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
    # Images (Elvis, 2026-12-29): total 1 to 10 including the cover, random mix of made and sourced.
    # Fully random total 1 to 10 (Elvis, 2026-12-29). Only back-to-back repeats are skipped:
    # not the same total as the last logged article or today's other article.
    lastm = re.match(r'(\d+) total', hist[-1].get('images', '')) if hist else None
    avoid = ([int(lastm.group(1))] if lastm else []) + taken.get('totals', [])
    total = rng.choice([n for n in range(1, 11) if n not in avoid])
    taken.setdefault('totals', []).append(total)
    # Cover (Elvis, 2026-12-29): usually made, sometimes a real sourced image.
    cover = rng.choice(['cover (made)'] * 3 + ['cover (sourced screenshot)', 'cover (sourced imported image)'])
    rest = total - 1
    made = rng.randint(0, min(rest, len(imgs)))
    sourced = rest - made
    shots = rng.randint(0, sourced)
    parts = [cover]
    if made:
        parts.append(f"{made} made ({', '.join(rng.sample(imgs, made))})")
    if sourced:
        parts.append(f"{sourced} sourced ({shots} screenshots, {sourced - shots} imported)")
    r['Images'] = f"{total} total: " + ' + '.join(parts)
    recent_recipes = [h.get('images', '') for h in hist[-10:]] + taken.get('recipes', [])
    if r['Images'] in recent_recipes:
        return roll(track, taken)
    taken.setdefault('recipes', []).append(r['Images'])
    # Everything else (Elvis, 2026-12-29): every element is rolled, nothing is fixed.
    R = rng.randint
    r['Length'] = f"about {R(16, 60) * 50} words"
    r['Sections (h2)'] = R(3, 12)
    r['Section rhythm'] = rng.choice(['mostly short sections', 'one very long section among short ones', 'even mid-length sections', 'long opening, quick-fire finish', 'quick-fire opening, one deep section', 'alternating long and short'])
    r['Format'] = rng.choice(['how-to guide', 'data/benchmarks', 'news explainer', 'comparison', 'checklist/template', 'myth-busting', 'case breakdown', 'calendar/dates', 'glossary/definition', 'opinion with evidence', 'what changed this week', 'tool roundup', 'FAQ answer', 'mistakes list', 'interview-style Q&A', 'diary or log', 'teardown', 'prediction list'])
    r['Original research'] = rng.choice(['search test (run real searches, log results)', 'count or audit (rules, posts, pages, ads)', 'timing study (when things appear or change)', 'price or cost check', 'side-by-side test of tools or formats', 'read-through of N threads or comments, coded by theme', 'official-page fact check of what others report', 'small survey of public data (ad libraries, changelogs)', 'a real Viko case study from src/case-studies/items/'])
    r['Practical extra'] = rng.choice(['worked calculation', 'checklist', 'test to run tomorrow', 'comparison table', 'Kenya/Africa angle', 'template to copy', 'decision guide', 'script or swipe text', 'mini glossary', 'none beyond the research'])
    r['YouTube embeds'] = R(0, 2)
    r['Link cards'] = R(0, 3)
    r['Callouts'] = R(0, 3)
    r['Tables'] = R(0, 3)
    r['Quotes from sources'] = R(0, 5)
    r['Lists'] = rng.choice(['none', 'one short list', 'two or three lists', 'list-heavy'])
    r['What to watch'] = rng.choice(['none', 'two lines', 'a short section', 'a long section', 'the whole article looks ahead', 'woven through the text'])
    faq = rng.choice(['none'] * 2 + ['end', 'middle', 'right after the opening', 'split across the article'])
    r['FAQ'] = 'none' if faq == 'none' else f"{R(2, 7)} questions, placed: {faq}"
    r['Outbound sources'] = R(4, 14)
    r['Internal links'] = R(1, 7)
    r['Reddit links'] = R(0, 1) if track == 'B' else R(1, 6)
    r['LinkedIn links'] = R(0, 2)
    r['Meme or joke graphic'] = rng.choice(['yes', 'no', 'no'])
    r['Headings style'] = rng.choice(['plain labels', 'questions', 'statements', 'numbers', 'quotes', 'a mix'])
    if track == 'A':
        r['Viko section'] = f"about {R(5, 14) * 25} words, placed: " + rng.choice(['end', 'end', 'middle', 'after the research', 'as a sidebar callout'])
        r['CTA buttons'] = R(1, 2)
    else:
        r['CTA buttons'] = 0
    return r

# Day-level rolls
lt = os.path.join(HERE, 'topic-log.md')
tracks = [l.split('|')[1].strip() for l in open(lt) if re.match(r'\d{4}-\d\d-\d\d \|', l)] if os.path.exists(lt) else []
n = rng.choice([1, 2, 2, 2, 3, 3])
seq = []
for i in range(n):
    last10 = tracks[-10:] + seq
    a_, b_ = last10.count('A'), last10.count('B')
    seq.append('A' if a_ < b_ else 'B' if b_ < a_ else rng.choice('AB'))
h, m = rng.randint(5, 21), rng.randint(0, 59)
print(f"Today: {n} article(s), tracks {' + '.join(seq)} (A = Reddit, B = general marketing; the split stays about 1:1 over time)")
print(f"Next run time: {h:02d}:{m:02d} Africa/Nairobi -> set the scheduled task cron to: CRON_TZ=Africa/Nairobi {m} {h} * * *\n")
taken = {}
for i, t in enumerate(seq):
    r = roll(t, taken)
    print(f'Article {i + 1} (track {t}):')
    for k, val in r.items():
        print(f'  {k}: {val}')
print('\nThen roll covers: python3 content-system/cover-pick.py <format> 3')
print('Log line: date | track | slug | opening | voice | structure | title pattern | faq | ending | images')
