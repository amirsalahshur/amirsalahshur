"""Generate self-contained profile visuals from public GitHub data.

Run from repository root: python scripts/render_profile.py
The scheduled workflow refreshes only public charts, not the header or buttons.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import html
import json
import math
import os
import re
import urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OWNER = "amirsalahshur"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "profile"
BG, PANEL, BORDER, TEXT, MUTED, ACCENT, GREEN = "#14241f", "#1a3027", "#365146", "#f0f7f2", "#acbfb3", "#a4e1b9", "#63b98a"
FONT_PATH = Path("/usr/share/fonts/truetype/dejavu")
COLORS = {"TypeScript":"#55a9e7","JavaScript":"#e7c84e","HTML":"#ec8e66","CSS":"#b3a5f4","RouterOS Script":"#7ad1a0","Python":"#5aa5dc","Shell":"#9bcc81","Go":"#69bfd3","Rust":"#d99774","Other":"#8ca49b"}

def font(size: int, bold=False, mono=False):
    fam = "DejaVuSansMono" if mono else "DejaVuSans"
    path = FONT_PATH / (fam + ("-Bold" if bold else "") + ".ttf")
    return ImageFont.truetype(str(path), size)

def write(im: Image.Image, name: str):
    target = OUT / name
    target.parent.mkdir(parents=True, exist_ok=True)
    im.save(target, optimize=True)

def centered(draw, pos, label, size, fill=TEXT, bold=False, mono=False):
    draw.text(pos, label, font=font(size,bold,mono), fill=fill, anchor="mm")

def text(draw, xy, s, size=17, fill=TEXT, bold=False, mono=False):
    draw.text(xy,s,font=font(size,bold,mono),fill=fill)

def canvas(w,h):
    im=Image.new("RGB",(w,h),BG)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((1,1,w-2,h-2),radius=18,fill=BG,outline=BORDER,width=2)
    return im,d

def heading(d,title,sub,w=1000):
    text(d,(30,24),title,25,TEXT,True)
    text(d,(30,61),sub,15,MUTED)
    d.line((30,89,w-30,89),fill=BORDER,width=1)

def request(url, api=False):
    headers={"User-Agent":"amirsalahshur-profile-visuals/1.0"}
    if api:
        headers["Accept"]="application/vnd.github+json"
        token=os.getenv("GITHUB_TOKEN")
        if token:
            headers["Authorization"]="Bearer "+token
    req=urllib.request.Request(url,headers=headers)
    with urllib.request.urlopen(req,timeout=30) as resp:
        return resp.read()

def fetch_public():
    calendar=request(f"https://github.com/users/{OWNER}/contributions").decode()
    td=re.findall(r'<td\b[^>]*data-date="[^"]+"[^>]*>',calendar,re.I)
    tooltips={i:html.unescape(re.sub(r"<[^>]+>","",v)).strip() for i,v in re.findall(r'<tool-tip\b[^>]*\bfor="([^"]+)"[^>]*>(.*?)</tool-tip>',calendar,re.S|re.I)}
    days={}
    for tag in td:
        date=re.search(r'data-date="([^"]+)"',tag)
        key=re.search(r'\bid="([^"]+)"',tag)
        if not (date and key): continue
        description=tooltips.get(key.group(1),"")
        if not description: continue
        m=re.search(r'([\d,]+) contributions?\b',description,re.I)
        if m: days[date.group(1)]=int(m.group(1).replace(",",""))
        elif re.search(r'no contributions?',description,re.I): days[date.group(1)]=0
    if len(days)<360:
        raise ValueError(f"Contribution calendar incomplete: {len(days)} dates")
    last=dt.date.fromisoformat(max(days))
    dates=[last-dt.timedelta(days=i) for i in reversed(range(365))]
    if any(d.isoformat() not in days for d in dates):
        raise ValueError("Missing daily contribution counts")
    daily=[{"date":d.isoformat(),"count":days[d.isoformat()]} for d in dates]
    repos=[]
    for page in range(1,11):
        data=json.loads(request(f"https://api.github.com/users/{OWNER}/repos?type=owner&per_page=100&page={page}",True))
        if not isinstance(data,list): raise ValueError("Public repository API did not return a list")
        repos.extend(r for r in data if not r["private"] and r["owner"]["login"].lower()==OWNER)
        if len(data)<100: break
    if not repos: raise ValueError("No public repositories returned")
    owned=[r for r in repos if not r["fork"]]
    languages=collections.Counter()
    for repo in owned:
        values=json.loads(request(f"https://api.github.com/repos/{OWNER}/{repo['name']}/languages",True))
        if not isinstance(values,dict) or not all(isinstance(v,int) for v in values.values()):
            raise ValueError("Unexpected language breakdown")
        languages.update(values)
    return {"as_of":last.isoformat(),"public_repos":len(repos),"original_repos":len(owned),
            "original_stars":sum(r["stargazers_count"] for r in owned),
            "languages":dict(languages),"daily":daily,
            "repositories":[{"name":r["name"],"stars":r["stargazers_count"],"pushed_at":r.get("pushed_at"),"fork":r["fork"]} for r in sorted(repos,key=lambda r:r["name"].lower())]}

def format_date(s):
    return dt.date.fromisoformat(s).strftime("%d %b %Y")

def render_overview(data):
    im,d=canvas(1000,330)
    heading(d,"GitHub at a glance","Public GitHub data  /  Snapshot: "+format_date(data["as_of"]))
    days=[x["count"] for x in data["daily"]]
    longest=run=0
    for v in days:
        run=run+1 if v else 0
        longest=max(run,longest)
    current=0
    # A streak can still be active on the previous day before today's first contribution.
    i=len(days)-1
    if not days[i]: i-=1
    while i>=0 and days[i]>0:
        current+=1;i-=1
    cells=[("Public repos",data["public_repos"]),("Original repos",data["original_repos"]),("Stars on originals",data["original_stars"]),
           ("365-day contributions",sum(days)),("Current streak",f"{current}d"),("Longest streak / 365d",f"{longest}d")]
    for i,(label,v) in enumerate(cells):
        x=30+(i%3)*318; y=107+(i//3)*96
        d.rounded_rectangle((x,y,x+304,y+81),radius=12,fill=PANEL)
        text(d,(x+16,y+11),label,16,MUTED)
        text(d,(x+16,y+36),str(v),28,ACCENT,True)
    text(d,(30,305),"Includes only public repository and visible contribution data; private work is not represented.",12,MUTED)
    write(im,"overview.png")

def render_languages(data):
    langs=sorted(data["languages"].items(),key=lambda x:x[1],reverse=True)
    total=sum(v for _,v in langs)
    if total<=0: raise ValueError("No public language bytes")
    visible=langs[:7]
    if len(langs)>7: visible.append(("Other",sum(v for _,v in langs[7:])))
    h=160+math.ceil(len(visible)/2)*42+25
    im,d=canvas(1000,h)
    heading(d,"Code language distribution","Share of GitHub-reported language bytes across public original repositories")
    x=30; width=940
    cumulative=0
    for language,value in visible:
        end=30+round(width*(cumulative+value)/total)
        d.rectangle((x,112,max(x,end-1),140),fill=COLORS.get(language,"#9ac7b2"))
        x=end;cumulative+=value
    for i,(language,value) in enumerate(visible):
        x=30+(i%2)*480; y=164+(i//2)*42
        d.rounded_rectangle((x,y+4,x+14,y+18),radius=4,fill=COLORS.get(language,"#9ac7b2"))
        text(d,(x+25,y),language,18,TEXT,True)
        text(d,(x+340,y),f"{value/total*100:.1f}%",18,MUTED)
    text(d,(30,h-24),"Language share measures code size, not skill level. Updated "+format_date(data["as_of"])+".",12,MUTED)
    write(im,"languages.png")

def render_activity(data):
    daily=data["daily"]
    buckets=collections.OrderedDict()
    for day in daily:
        d=dt.date.fromisoformat(day["date"])
        week=d-dt.timedelta(days=(d.weekday()+1)%7)
        buckets[week]=buckets.get(week,0)+day["count"]
    im,d=canvas(1000,300)
    heading(d,"Contribution activity","Weekly public-profile activity  /  Rolling 365-day window")
    x0,y0,x1,y1=64,112,965,231
    maxcount=max(1,max(buckets.values())); scale=max(2,math.ceil(maxcount/4)*4)
    for k in range(5):
        val=round(scale*k/4); y=y1-round((y1-y0)*k/4)
        d.line((x0,y,x1,y),fill=BORDER,width=1)
        text(d,(29,y-8),str(val),12,MUTED)
    n=len(buckets); bw=(x1-x0)/n
    prevmonth=None
    for i,(week,v) in enumerate(buckets.items()):
        xx=round(x0+i*bw); hh=round((y1-y0)*v/scale)
        if hh: d.rounded_rectangle((xx+2,y1-hh,round(xx+bw)-2,y1),radius=3,fill=ACCENT)
        if week.month!=prevmonth and (i==0 or week.month%2==0):
            if i>=n-2: continue
            text(d,(xx,242),week.strftime("%b"),12,MUTED)
            prevmonth=week.month
    text(d,(30,277),f"{sum(x['count'] for x in daily):,} visible contributions. Open the GitHub profile for the live calendar.",13,MUTED)
    write(im,"activity.png")

def render_calendar(data):
    counts={dt.date.fromisoformat(x["date"]):x["count"] for x in data["daily"]}
    start=min(counts); end=max(counts); start_week=start-dt.timedelta(days=(start.weekday()+1)%7)
    weeks=((end-start_week).days//7)+1
    step=16; left=95; top=126
    palette=["#2a4135","#416b51","#579769","#77c294","#b8efcb"]
    highest=max(1,max(counts.values()))
    base,d=canvas(1000,286)
    heading(d,"Contribution pulse","Animated traversal of real daily contribution counts")
    for j,label in [(1,"Mon"),(3,"Wed"),(5,"Fri")]:
        text(d,(35,top+j*step),label,11,MUTED)
    occupied=[]
    prevmonth=None
    for w in range(weeks):
        day0=start_week+dt.timedelta(days=w*7)
        if day0.month!=prevmonth and left+w*step<940:
            text(d,(left+w*step,103),day0.strftime("%b"),12,MUTED)
            prevmonth=day0.month
        for weekday in range(7):
            day=day0+dt.timedelta(days=weekday)
            if day not in counts: continue
            val=counts[day]
            level=0 if val==0 else max(1,min(4,math.ceil(4*val/highest)))
            x=left+w*step;y=top+weekday*step
            d.rounded_rectangle((x,y,x+12,y+12),radius=3,fill=palette[level])
            if val>0:occupied.append((day,x,y))
    text(d,(30,261),"Less",12,MUTED)
    for i,c in enumerate(palette): d.rounded_rectangle((74+i*17,261,87+i*17,274),radius=3,fill=c)
    text(d,(166,261),"More",12,MUTED)
    text(d,(617,261),"Public calendar · "+format_date(data["as_of"]),12,MUTED)
    write(base,"calendar.png")
    # Slow, smooth pulse that travels between weeks; underlying data never changes.
    frames=[]; durations=[]
    for w in list(range(0,weeks,2))+[weeks-1]:
        im=base.copy();fd=ImageDraw.Draw(im)
        xx=left+w*step
        fd.rounded_rectangle((xx-2,top-3,xx+14,top+6*step+15),radius=4,outline=ACCENT,width=2)
        for day,x,y in occupied:
            if x==xx:fd.rounded_rectangle((x-2,y-2,x+14,y+14),radius=4,outline="#ffffff",width=1)
        frames.append(im);durations.append(160)
    frames[0].save(OUT/"contribution-pulse.gif",save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=True,disposal=1)

def render_header():
    # A deliberately gentle typewriter animation, in the same forest-green palette.
    phrases=["Full-stack software engineering","DevOps and infrastructure","Workflow automation","Applied AI and intelligent systems"]
    frames=[];dur=[];w,h=1000,112
    for phrase in phrases:
        steps=list(range(0,len(phrase)+1,2))
        if steps[-1]!=len(phrase):steps.append(len(phrase))
        for i in steps:
            im,d=canvas(w,h)
            d.rounded_rectangle((25,29,79,83),radius=12,fill=ACCENT)
            centered(d,(52,56),"AS",21,BG,True,True)
            text(d,(102,22),"BUILDING SOFTWARE. ENGINEERING SYSTEMS.",13,MUTED,True,True)
            s=phrase[:i]
            text(d,(102,48),s,30,ACCENT,True,True)
            tw=d.textlength(s,font=font(30,True,True))
            if 104+tw+6<w-20:
                d.rounded_rectangle((106+tw,53,112+tw,82),radius=2,fill=ACCENT)
            frames.append(im);dur.append(90 if i<len(phrase) else 1500)
    frames[0].save(OUT/"typing.gif",save_all=True,append_images=frames[1:],duration=dur,loop=0,optimize=True,disposal=1)
    im,d=canvas(w,h)
    d.rounded_rectangle((25,29,79,83),radius=12,fill=ACCENT)
    centered(d,(52,56),"AS",21,BG,True,True)
    text(d,(102,22),"BUILDING SOFTWARE. ENGINEERING SYSTEMS.",13,MUTED,True,True)
    text(d,(102,48),"FULL-STACK / DEVOPS / AUTOMATION / AI",29,ACCENT,True,True)
    write(im,"typing-static.png")


BUTTONS=[("portfolio","PORTFOLIO SOURCE","#17684f"),("github","GITHUB","#303b36"),("linkedin","LINKEDIN","#0a66c2"),("email","EMAIL","#a64036"),("telegram","TELEGRAM","#1677a5"),("x","X / TWITTER","#303b36")]
SKILLS={
"full-stack":[("typescript","TypeScript","#55a9e7"),("javascript","JavaScript","#e7c84e"),("react","React","#75cdeb"),("nextjs","Next.js","#e1e9e5"),("nodejs","Node.js","#89c67a"),("express","Express","#c5d6c9"),("htmlcss","HTML / CSS","#e79470")],
"backend":[("python","Python","#5aa5dc"),("go","Go","#69bfd3"),("rust","Rust","#d99774"),("postgresql","PostgreSQL","#679ac5"),("mongodb","MongoDB","#78c98b"),("redis","Redis","#e5827b"),("rabbitmq","RabbitMQ","#eea261")],
"infra":[("linux","Linux","#e7c84e"),("docker","Docker","#55a9e7"),("nginx","Nginx","#67c38b"),("githubactions","GitHub Actions","#87b4e8"),("prometheus","Prometheus","#eea261"),("grafana","Grafana","#dba66c"),("routeros","RouterOS","#98c8af"),("git","Git","#f05032"),("kubernetes","Kubernetes","#326ce5")],
"automation":[("n8n","n8n","#e982ac"),("clickup","ClickUp","#b3a5f4"),("telegramapi","Telegram API","#69bfd3"),("playwright","Playwright","#7ad1a0"),("tensorflow","TensorFlow","#eea261"),("lstm","LSTM","#a5c9b9"),("nsgaiii","NSGA-III","#a5c9b9")]}

def render_badges():
    for key,label,color in BUTTONS:
        f=font(22,True)
        width=round(f.getlength(label))+74
        im=Image.new("RGBA",(width,60),(0,0,0,0));d=ImageDraw.Draw(im)
        d.rounded_rectangle((0,0,width-1,59),radius=12,fill=color)
        centered(d,((width-27)/2,30),label,22,"#ffffff",True)
        # Discreet open-link arrow, drawn instead of relying on fonts.
        d.line((width-35,36,width-23,24),fill="#ffffff",width=3)
        d.line((width-35,24,width-23,24,width-23,36),fill="#ffffff",width=3)
        write(im,"buttons/"+key+".png")
    for group in SKILLS.values():
        for key,label,color in group:
            f=font(20,True); width=round(f.getlength(label))+50
            im=Image.new("RGBA",(width,46),(0,0,0,0));d=ImageDraw.Draw(im)
            d.rounded_rectangle((0,0,width-1,45),radius=10,fill=PANEL,outline=BORDER,width=2)
            d.ellipse((12,17,24,29),fill=color)
            centered(d,((width+23)/2,23),label,20,TEXT,True)
            write(im,"skills/"+key+".png")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--charts-only",action="store_true")
    parser.add_argument("--snapshot",type=Path,help="Use a previously fetched and verified public-data snapshot")
    args=parser.parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    data=json.loads(args.snapshot.read_text()) if args.snapshot else fetch_public()
    render_overview(data);render_languages(data);render_activity(data);render_calendar(data)
    (OUT/"public-data.json").write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
    if not args.charts_only:
        render_header();render_badges()
    print("Rendered public-data charts and profile visuals:",data["as_of"])
if __name__=="__main__":
    main()
