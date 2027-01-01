#!/usr/bin/env python3
"""Human-voice check for an article. Usage: python3 content-system/check-writing.py src/insights/posts/<slug>.md
Fails (exit 1) on banned words, AI phrases, dashes or curly quotes. Warns on template-like rhythm."""
import re, sys, statistics
p = sys.argv[1]
raw = open(p, encoding='utf-8').read()
body = raw.split('---', 2)[2] if raw.startswith('---') else raw
text = re.sub(r'<[^>]+>', ' ', body)
text = re.sub(r'&amp;', '&', text)
low = text.lower()
fails, warns = [], []
BANNED = ['delve', 'crucial', 'leverage', 'robust', 'landscape', 'valuable', 'moreover', 'ensure', 'ensuring', 'seamless',
          'game-changer', 'game changer', 'unlock', 'elevate', 'furthermore', 'fast-paced', 'navigate', 'navigating', 'realm',
          'tapestry', 'testament', 'pivotal', 'harness', 'empower', 'foster', 'streamline', 'cutting-edge', 'ever-evolving',
          'in conclusion', 'ultimately', 'at the end of the day', 'journey']
for w in BANNED:
    if re.search(r'\b' + re.escape(w) + r'\b', low):
        fails.append(f'banned word: {w}')
PHRASES = [r"in today's", r'picture this', r"let's dive", r"here's the thing", r'imagine a world', r'not just\b.*\bbut',
           r"it'?s not (about )?\w+[^.]{0,40}, it'?s", r"whether you'?re an? ", r'on one hand', r'in the ever',
           r'look no further', r'a deep dive', r'stands out as', r'plays a (key|vital|crucial) role']
for ph in PHRASES:
    if re.search(ph, low):
        fails.append(f'AI phrase: /{ph}/')
for ch, name in [('\u2014', 'em dash'), ('\u2013', 'en dash'), ('\u2018', 'curly quote'), ('\u2019', 'curly quote'),
                 ('\u201c', 'curly quote'), ('\u201d', 'curly quote')]:
    if ch in raw:
        fails.append(name)
# rhythm: sentence length spread, repeated openings, paragraph and heading shapes
sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if len(s.split()) > 2]
lens = [len(s.split()) for s in sents]
if len(lens) > 10 and statistics.pstdev(lens) < 6:
    warns.append(f'sentence lengths too even (spread {statistics.pstdev(lens):.1f}); mix short and long sentences')
paras = [re.sub(r'<[^>]+>', '', m).strip() for m in re.findall(r'<p>(.*?)</p>', body, re.S)]
starts = [p.split()[0].lower() for p in paras if p.split()]
for w in set(starts):
    if starts.count(w) >= 4 and w not in ('the', 'a'):
        warns.append(f'{starts.count(w)} paragraphs start with "{w}"')
heads = [re.sub(r'<[^>]+>', '', h) for h in re.findall(r'<h2>(.*?)</h2>', body)]
if heads and sum(h.lower().startswith('how to') for h in heads) > len(heads) / 2:
    warns.append('most headings start with "How to"')
endings = [p.split('.')[-2].strip().lower() if p.count('.') > 1 else '' for p in paras]
tidy = sum(bool(re.match(r'^(so|in short|the bottom line|the lesson|that is why|in other words)', e)) for e in endings)
if tidy >= 3:
    warns.append(f'{tidy} paragraphs end with a tidy summary line')
tricolons = len(re.findall(r'\b\w+, \w+,? and \w+\b', text))
if sents and tricolons / len(sents) > 0.12:
    warns.append(f'many three-item lists in sentences ({tricolons}); vary them')
print(f'{len(text.split())} words, {len(sents)} sentences')
for f in fails: print('FAIL', f)
for w in warns: print('WARN', w)
sys.exit(1 if fails else 0)
