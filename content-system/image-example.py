# Fonts (chosen by Elvis 2026-12-28): Young Serif for titles (400 only, no italic: accent word in colour), Instrument Sans for labels.
# npm i @fontsource/young-serif @fontsource/instrument-sans in a temp folder, then set F.
import os,subprocess
from PIL import Image
F='FONT_DIR_HERE'
OUT='/home/claude/viko-clients-reddit-website/src/media/uploads/'
CSS=f"""@font-face{{font-family:N;src:url({F}/young-serif/files/young-serif-latin-400-normal.woff2)}}
@font-face{{font-family:N;src:url({F}/instrument-sans/files/instrument-sans-latin-600-normal.woff2);unicode-range:U+0030-0039}}
@font-face{{font-family:I;src:url({F}/instrument-sans/files/instrument-sans-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:I;src:url({F}/instrument-sans/files/instrument-sans-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:I;src:url({F}/instrument-sans/files/instrument-sans-latin-600-normal.woff2);font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#f6f4ef;color:#1d1b17;font-family:I;overflow:hidden}}
.wrap{{position:relative;padding:56px 60px 70px}}
.kick{{font:600 15px I;letter-spacing:.14em;text-transform:uppercase;color:#c4421f}}
.h{{font:500 40px/1.15 N;letter-spacing:-.02em;margin-top:10px}}
em{{font-style:normal;color:#c4421f}}
.h,.N{{font-variant-numeric:lining-nums}}
.card{{background:#fffefa;border:2px solid #1d1b17;border-radius:8px}}
.mut{{color:#5a5448}}
.mark{{position:absolute;right:60px;bottom:26px;font:600 15px I;letter-spacing:.08em}}
.mark b{{color:#c4421f}}
"""
def render(slug,name,body,w=1600,h=900):
    tmp='/tmp/viko-imgs/'+name
    open(tmp+'.html','w').write(f'<html><head><style>{CSS}</style></head><body style="width:{w}px;height:{h}px">{body}</body></html>')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={w},{h}',f'--screenshot={tmp}.png','--virtual-time-budget=3000',f'file://{tmp}.html'],capture_output=True)
    os.makedirs(OUT+slug,exist_ok=True)
    Image.open(tmp+'.png').convert('RGB').save(OUT+slug+f'/{name}.webp','WEBP',quality=88)
    return tmp+'.png'
MARK='<div class=mark>VIKO<b>.</b></div>'
# Cover layout keeps everything inside x=190..1250 so the 4:3 mobile crop works (see PLAYBOOK, Cover craft).
def cover(slug,name,kicker,cat,title,sub,mock):
    body=f'''<div style="position:absolute;left:190px;top:40px;font:600 16px I;letter-spacing:.08em">VIKO<b style="color:#c4421f">.</b></div>
<div class=kick style="position:absolute;left:190px;top:110px;color:#5a5448">{kicker}</div>
<div style="position:absolute;left:190px;top:150px;width:500px"><div class=kick>{cat}</div>
<div style="font:400 112px/1.0 N;letter-spacing:-.03em;margin-top:18px;text-wrap:balance">{title}</div></div>
<div style="position:absolute;left:735px;top:80px;width:515px">{mock}</div>
<div class=mut style="position:absolute;left:190px;bottom:50px;width:500px;font:400 20px/1.4 I">{sub}</div>'''
    return render(slug,name,body,1440,810)

os.makedirs('/tmp/viko-imgs',exist_ok=True)
# ---- Example: the approved Reddit search ads article (cover + timeline + stat cards) ----
A='reddit-search-ads-what-we-know-about-the-test-and-how-to-prepare'
mock='''<div class=card style="padding:20px 22px">
<div style="border:2px solid #1d1b17;border-radius:999px;padding:10px 18px;font:400 17px I">&#9906;&nbsp; best crm for small business</div>
<div style="margin-top:16px;border:2px solid #c4421f;border-radius:6px;padding:14px 16px;background:#fbefe9">
<div style="display:flex;justify-content:space-between;font:600 12px I;color:#5a5448"><span>u/yourbrand &middot; <span style="background:#c4421f;color:#fff;padding:1px 6px;border-radius:3px">Ad</span></span><span>yourbrand.com</span></div>
<div style="font:500 22px/1.25 N;margin-top:8px">A CRM built for teams of five, with no setup fee</div>
<div style="margin-top:10px;display:inline-block;border:2px solid #1d1b17;border-radius:4px;padding:5px 12px;font:600 13px I">Shop Now</div></div>
<div style="margin-top:14px;border:2px solid #d9d4ca;border-radius:6px;padding:12px 16px">
<div style="font:600 12px I;color:#5a5448">r/CRM &middot; 3d</div>
<div style="font:500 20px/1.3 N;margin-top:6px">Best inexpensive CRM for a small business?</div>
<div style="font:500 12px I;color:#5a5448;margin-top:6px">&#9650; 9 &nbsp; 49 comments</div></div></div>'''
print(cover(A,'reddit-search-ads-cover','What we know so far','Reddit ads','Reddit search ads: what we know about the <em>test</em>','What Reddit confirmed, how targeting works, and what 100 buyer searches show.',mock))
ev=[('2024','Huffman: "There are no ads today on search result pages."','#1d1b17'),('Q4 2025','80M+ weekly searchers, up from 60M a year earlier','#1d1b17'),('Q1 2026','Weekly users of search up 30% year over year','#1d1b17'),('May 2026','Reddit Answers joins search','#1d1b17'),('Oct 2026','Outside search referrals down 1M+ a week','#1d1b17'),('Nov 3, 2026','Search ads test starts with invited advertisers','#c4421f')]
items=''.join(f'<div style="width:230px"><div style="width:20px;height:20px;border-radius:50%;background:{c};margin-left:2px"></div><div style="font:500 28px N;margin-top:22px;color:{c if c!="#1d1b17" else "#1d1b17"}">{d}</div><div class=mut style="font:400 18px/1.4 I;margin-top:10px">{t}</div></div>' for d,t,c in ev)
body=f'<div class=wrap><div class=kick>From tease to test</div><div class=h>Reddit took two years to put ads in search</div><div style="position:relative;margin-top:56px"><div style="position:absolute;left:12px;right:60px;top:10px;height:2px;background:#d9d4ca"></div><div style="position:relative;display:flex;gap:28px">{items}</div></div><div class=mut style="font:400 15px I;margin-top:40px">Sources: Search Engine Land, PPC Land, Search Engine Journal, Gadget Review.</div>{MARK}</div>'
print(render(A,'reddit-search-ads-timeline',body,1600,475))
stats=[('61','of 100 results posted in the last 90 days','42 in the last 30 days'),('5','results older than one year','Reddit search favours fresh threads'),('64','different subreddits across 100 results','Ten queries, few repeat communities'),('12','median upvotes per result','42 results had fewer than 10'),('49','median comments per result','Threads with real back-and-forth'),('61','titles phrased as questions','Searchers land on questions like theirs')]
cards=''.join(f'<div class=card style="padding:24px 26px;{"background:#c4421f;border-color:#c4421f;color:#fff" if i==0 else ""}"><div style="font:500 56px/1 N;{"color:#fff" if i==0 else "color:#c4421f"}">{n}</div><div style="font:500 21px/1.3 N;margin-top:14px">{a}</div><div style="font:400 16px/1.4 I;margin-top:8px;{"color:#fbe7df" if i==0 else "color:#5a5448"}">{b}</div></div>' for i,(n,a,b) in enumerate(stats))
body=f'<div class=wrap><div class=kick>What we found in 100 Reddit search results</div><div class=h>Buyers searching Reddit mostly find <em>fresh</em> questions</div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:40px">{cards}</div><div class=mut style="font:400 15px I;margin-top:30px">Top 10 posts for 10 buyer searches, sorted by relevance, logged December 24 and 25, 2026. Logged out, no personalisation.</div>{MARK}</div>'
print(render(A,'reddit-search-results-study',body,1600,690))
