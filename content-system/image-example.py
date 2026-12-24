import os, subprocess
from PIL import Image
F='FONT_DIR_HERE'
CSS=f"""@font-face{{font-family:N;src:url({F}/newsreader/files/newsreader-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:N;src:url({F}/newsreader/files/newsreader-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:I;src:url({F}/inter/files/inter-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:I;src:url({F}/inter/files/inter-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:I;src:url({F}/inter/files/inter-latin-700-normal.woff2);font-weight:700}}
*{{margin:0;box-sizing:border-box}}body{{width:1600px;height:900px;background:#f6f4ef;color:#1d1b17;font-family:I;overflow:hidden}}
.k{{font:600 22px I;letter-spacing:.14em;text-transform:uppercase;color:#d94d2b}}
h1{{font:700 92px/1.02 N;letter-spacing:-.01em}} h2{{font:700 54px/1.1 N}}
.m{{color:#5a5448}} .card{{background:#fffefa;border:2px solid #d9d4ca;border-radius:22px}}
.brand{{position:absolute;left:90px;bottom:60px;font:600 22px I;color:#5a5448}}"""
R='/home/claude/viko-clients-reddit-website/src/media/uploads/'
def cover(slug,name,kicker,title,sub,big):
    return slug,name,f"""<div style="position:absolute;left:90px;top:90px;width:1020px"><div class=k>{kicker}</div>
<h1 style="margin-top:34px">{title}</h1><p class=m style="font:400 32px/1.4 I;margin-top:34px;color:#5a5448">{sub}</p></div>
<div style="position:absolute;right:0;top:0;width:420px;height:900px;background:#1d1b17;display:flex;align-items:center;justify-content:center">
<div style="font:700 150px N;color:#d94d2b;text-align:center;line-height:1">{big}</div></div>
<div class=brand>vikoredditexperts.com</div>"""
def stick(x,y,mood,col='#1d1b17'):
    mouth = f'M{x-14} {y+8} Q{x} {y+22} {x+14} {y+8}' if mood=='h' else (f'M{x-14} {y+18} Q{x} {y+4} {x+14} {y+18}' if mood=='s' else f'M{x-12} {y+14} L{x+12} {y+14}')
    return f'''<g stroke="{col}" stroke-width="6" fill="none" stroke-linecap="round"><circle cx="{x}" cy="{y}" r="42" fill="#fffefa"/>
<circle cx="{x-14}" cy="{y-8}" r="3" fill="{col}"/><circle cx="{x+14}" cy="{y-8}" r="3" fill="{col}"/><path d="{mouth}"/>
<line x1="{x}" y1="{y+42}" x2="{x}" y2="{y+170}"/><line x1="{x}" y1="{y+80}" x2="{x-60}" y2="{y+130}"/><line x1="{x}" y1="{y+80}" x2="{x+60}" y2="{y+120}"/>
<line x1="{x}" y1="{y+170}" x2="{x-40}" y2="{y+250}"/><line x1="{x}" y1="{y+170}" x2="{x+40}" y2="{y+250}"/></g>'''
def panels(p1,p2,cap1,cap2,title):
    return f"""<div style="position:absolute;left:60px;top:40px;font:700 46px N">{title}</div>
<div class=card style="position:absolute;left:60px;top:120px;width:715px;height:720px;overflow:hidden"><div style="padding:26px 30px;font:600 30px I">{cap1}</div><svg width="715" height="620">{p1}</svg></div>
<div class=card style="position:absolute;left:825px;top:120px;width:715px;height:720px;overflow:hidden"><div style="padding:26px 30px;font:600 30px I">{cap2}</div><svg width="715" height="620">{p2}</svg></div>"""
def chart(x,y,pts,col):
    return f'<rect x="{x}" y="{y}" width="330" height="220" rx="12" fill="#f6f4ef" stroke="#d9d4ca" stroke-width="3"/><polyline points="{pts}" fill="none" stroke="{col}" stroke-width="7" stroke-linejoin="round"/>'
items=[]
S1='reddit-api-shutdown-2027-what-marketers-need-to-do-before-march'
items.append(cover(S1,'api-shutdown-cover','Viko insights · 2027','Reddit API shutdown: what to do before March','Free data access starts closing on January 12. A plain guide for marketers.','Jan<br>12'))
def box(x,y,w,h,t,fill='#fffefa',fc='#1d1b17'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="#1d1b17" stroke-width="3"/><foreignObject x="{x+18}" y="{y+10}" width="{w-36}" height="{h-20}"><div xmlns="http://www.w3.org/1999/xhtml" style="height:100%;display:flex;align-items:center;justify-content:center;text-align:center;font:600 25px/1.3 I;color:{fc}">{t}</div></foreignObject>'
def arr(x1,y1,x2,y2,lab=''):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#5a5448" stroke-width="4" marker-end="url(#a)"/>'+(f'<text x="{(x1+x2)/2+10}" y="{(y1+y2)/2}" font-family="I" font-size="22" fill="#5a5448">{lab}</text>' if lab else '')
dec=f'''<div style="position:absolute;left:70px;top:40px;font:700 50px N">How does Reddit data reach you?</div>
<svg width="1600" height="900" style="position:absolute;top:0"><defs><marker id="a" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" refX="16" refY="9" orient="auto"><path d="M0 0 L18 9 L0 18 z" fill="#5a5448"/></marker></defs>
{box(70,170,400,120,'I post and comment by hand')}{box(600,170,400,120,'I pay for a listening or analytics tool')}{box(1130,170,400,120,'I run my own scripts or bots')}
{arr(270,290,270,430)}{arr(800,290,800,430)}{arr(1330,290,1330,430)}
{box(70,440,400,190,'Nothing changes. The app and website work as normal.','#e3efe8')}{box(600,440,400,190,'Ask the vendor in writing: licensed access after March 2027?','#fbe7df')}{box(1130,440,400,190,'Developer Platform, a licensed partner, or manual checks','#fbe7df')}
{arr(800,630,800,720)}{box(600,730,400,110,'No clear yes? Export your data now')}</svg>'''
items.append((S1,'api-shutdown-decision',dec))
busy='60,560 110,500 160,530 210,450 260,480 310,400 360,420'
p1=stick(160,180,'h')+chart(300,150,'320,330 370,270 420,300 470,220 520,250 570,180 610,200','#2f6b4f')
p2=stick(160,180,'s')+chart(300,150,'320,300 610,300','#b93b20')+'<text x="465" y="290" text-anchor="middle" font-family="I" font-weight="700" font-size="30" fill="#b93b20">no new data</text>'
items.append((S1,'api-shutdown-meme',panels(p1,p2,'January 11: "Mentions up 40%!"','January 12: "Mentions... flat?"','The Monday Reddit report')))
S2='how-much-do-reddit-ads-cost-in-2027-cpc-cpm-and-real-budgets'
items.append(cover(S2,'ads-cost-cover','Viko insights · 2027','How much do Reddit ads cost in 2027?','CPC, CPM and what $500, $1,500 or $5,000 a month really buys.','<span style="font-size:110px">$1.25</span>'))
bars=[('$0.60 a click (strong)',2500,'#2f6b4f'),('$1.30 a click (average)',1154,'#d94d2b'),('$2.90 a click (weak)',517,'#b93b20')]
bh=''.join(f'<div style="margin-top:56px"><div style="font:600 28px I">{l}</div><div style="display:flex;align-items:center;margin-top:14px"><div style="height:74px;width:{v/2500*1080}px;background:{c};border-radius:10px"></div><div style="font:700 40px N;margin-left:24px">{v:,} clicks</div></div></div>' for l,v,c in bars)
items.append((S2,'ads-cost-chart',f'<div style="position:absolute;left:90px;top:60px;width:1420px"><div class=k>Clicks per month</div><h2 style="margin-top:16px">What $1,500 a month buys on Reddit</h2>{bh}<p class=m style="font:400 22px I;margin-top:50px">Cost per click tiers: Affect Group, US Q4 2026 (preliminary). Clicks = budget divided by cost per click.</p></div>'))
p1=stick(170,180,'h')+'<rect x="330" y="200" width="300" height="160" rx="14" fill="#fffefa" stroke="#1d1b17" stroke-width="4"/><text x="480" y="270" text-anchor="middle" font-family="N" font-weight="700" font-size="54">$0.60</text><text x="480" y="320" text-anchor="middle" font-family="I" font-size="24" fill="#5a5448">per click</text>'
p2=stick(170,180,'s')+'<rect x="300" y="110" width="360" height="400" rx="14" fill="#fffefa" stroke="#1d1b17" stroke-width="4"/><text x="480" y="190" text-anchor="middle" font-family="I" font-weight="700" font-size="26">INVOICE</text><text x="480" y="300" text-anchor="middle" font-family="N" font-weight="700" font-size="70" fill="#b93b20">$2.90</text><text x="480" y="350" text-anchor="middle" font-family="I" font-size="24" fill="#5a5448">per click</text><text x="480" y="440" text-anchor="middle" font-family="I" font-weight="600" font-size="24" fill="#b93b20">holiday auction</text>'
items.append((S2,'ads-cost-meme',panels(p1,p2,'January: "Reddit clicks are so cheap!"','December: "Why is the bill bigger?"','Me, running Reddit ads in 2027')))
S3='does-reddit-still-help-seo-in-2027-what-the-traffic-data-says'
items.append(cover(S3,'seo-cover','Viko insights · 2027','Does Reddit still help SEO in 2027?','Google clicks are falling. AI citations are mixed. Here is what still works.','SEO<br>?'))
def col(x,t,v,c,d):
    return f'<div class=card style="position:absolute;left:{x}px;top:190px;width:440px;height:600px;padding:40px"><div style="font:600 28px I">{t}</div><div style="font:700 72px N;color:{c};margin-top:40px">{v}</div><p style="font:400 26px/1.45 I;color:#5a5448;margin-top:30px">{d}</p></div>'
items.append((S3,'seo-scorecard','<div style="position:absolute;left:90px;top:60px;font:700 54px N">What Reddit does for search in 2027</div>'+col(90,'Clicks from Google','Falling','#b93b20','Search referrals fell by more than 1 million a week in October 2026.')+col(580,'Citations in AI answers','Mixed','#d94d2b','Strong in ChatGPT. YouTube leads in Google AI Overviews.')+col(1070,'Research into buyers','Strong','#2f6b4f','Threads still show the exact questions and words people use.')))
p1=stick(140,200,'h')+'<rect x="260" y="120" width="420" height="70" rx="35" fill="#fffefa" stroke="#1d1b17" stroke-width="4"/><text x="290" y="165" font-family="I" font-size="26">best crm reddit</text><rect x="260" y="240" width="420" height="120" rx="12" fill="#e3efe8" stroke="#2f6b4f" stroke-width="4"/><text x="290" y="290" font-family="I" font-weight="700" font-size="24">r/smallbusiness thread</text><text x="290" y="330" font-family="I" font-size="22" fill="#2f6b4f">clicked</text>'
p2=stick(140,200,'n')+'<rect x="260" y="100" width="420" height="190" rx="12" fill="#fbe7df" stroke="#d94d2b" stroke-width="4"/><text x="290" y="150" font-family="I" font-weight="700" font-size="24">AI summary</text><text x="290" y="195" font-family="I" font-size="22">"Users on Reddit suggest..."</text><rect x="260" y="320" width="420" height="100" rx="12" fill="#fffefa" stroke="#d9d4ca" stroke-width="4"/><text x="290" y="365" font-family="I" font-size="22" fill="#5a5448">r/smallbusiness thread</text><text x="290" y="400" font-family="I" font-size="20" fill="#b93b20">0 clicks</text>'
items.append((S3,'seo-meme',panels(p1,p2,'2024: add "reddit", open the thread','2027: the AI reads it for you','Same thread, different ending')))
S4='the-2027-reddit-marketing-calendar-dates-to-plan-around'
items.append(cover(S4,'calendar-cover','Viko insights · 2027','The 2027 Reddit marketing calendar','Every big date, the communities that wake up, and how early to start.','2027'))
months=[('Jan','API access closes',0),('Feb','Super Bowl + Valentine\'s, Feb 14',2),('Mar','Eid, Easter Mar 28',1),('Apr','College basketball final',0),('May','US Mother\'s Day',0),('Jun','Women\'s World Cup',1),('Jul','World Cup final Jul 25',1),('Aug','Plan Q4',0),('Sep','Read deal-sub rules',0),('Oct','Rugby + Cricket World Cups',2),('Nov','Black Friday Nov 26',2),('Dec','Christmas',0)]
cols={0:'#fffefa',1:'#fbe7df',2:'#d94d2b'}
cells=''.join(f'<div style="width:116px;height:520px;background:{cols[b]};border:2px solid #d9d4ca;border-radius:14px;padding:16px 10px;color:{"#fff" if b==2 else "#1d1b17"}"><div style="font:700 34px N">{m}</div><div style="font:600 19px/1.35 I;margin-top:24px">{t}</div></div>' for m,t,b in months)
items.append((S4,'calendar-year',f'<div style="position:absolute;left:60px;top:50px"><div class=k>Reddit marketing</div><h2 style="margin-top:14px">2027 at a glance</h2></div><div style="position:absolute;left:60px;top:230px;display:flex;gap:9px">{cells}</div><div style="position:absolute;left:60px;bottom:40px;font:400 22px I;color:#5a5448">Darker = busier. Dates: Vista Social 2027 calendar, ICC.</div>'))
notes=[('Super Bowl LXI',120,150,'#fbe7df'),("Valentine's Day",840,130,'#fbe7df'),('Ramadan begins',160,560,'#fbe7df'),('Lunar New Year week',820,560,'#fbe7df')]
nh=''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:600px;height:190px;background:{c};border:3px solid #1d1b17;border-radius:18px;display:flex;align-items:center;justify-content:center;font:700 46px N">{t}</div>' for t,x,y,c in notes)
items.append((S4,'calendar-meme',nh+'<div style="position:absolute;left:640px;top:370px;width:320px;text-align:center;font:700 40px N;color:#d94d2b">Feb 14, 2027</div><div style="position:absolute;left:700px;top:430px;width:200px;height:90px;background:#fff6a8;border:2px solid #1d1b17;transform:rotate(-4deg);display:flex;align-items:center;justify-content:center;font:600 24px I">our post</div>'))
for slug,name,body in items:
    os.makedirs(R+slug,exist_ok=True)
    h=f'/home/claude/imgs/{name}.html'; png=f'/home/claude/imgs/{name}.png'
    open(h,'w').write(f'<html><head><style>{CSS}</style></head><body>{body}</body></html>')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1600,900',f'--screenshot={png}','--virtual-time-budget=3000',f'file://{h}'],capture_output=True)
    Image.open(png).convert('RGB').save(R+slug+f'/{name}.webp','WEBP',quality=86)
    print(name)
