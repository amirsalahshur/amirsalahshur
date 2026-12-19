"""Render a self-contained, animated GitHub profile from real public data.

No JavaScript or third-party image service is needed to display the assets.
All chart labels retain their real values throughout the animations.
"""
from __future__ import annotations
import argparse, collections, datetime as dt, json, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import render_profile as source

OUT=source.OUT
MOTION=OUT/"motion"
MOTION.mkdir(parents=True,exist_ok=True)
DARK={"bg":"#0b1423","panel":"#111e31","border":"#253851","text":"#f2f7ff","muted":"#a2b3c9","blue":"#56d8ff","violet":"#b9a2ff","grid":"#203149","empty":"#1c2b40","heat":["#1c2b40","#24576a","#258aa3","#46c1d9","#95ebff"]}
LIGHT={"bg":"#f7faff","panel":"#eaf1fa","border":"#d4e0ef","text":"#142740","muted":"#5a6e89","blue":"#007caa","violet":"#6545c2","grid":"#dce6f3","empty":"#e1e9f2","heat":["#e1e9f2","#a4d5e6","#58b6d2","#1686ad","#075d85"]}
COLORS={"HTML":"#ed8a60","TypeScript":"#4f9ceb","JavaScript":"#e3bf3e","CSS":"#ad8df4","RouterOS Script":"#42c6a9","Python":"#548bda","Go":"#49c0d8","Shell":"#7bc370","Rust":"#d88b64","Other":"#93a4ba"}
def font(n,bold=False,mono=False):return source.font(n,bold,mono)
def txt(d,xy,s,n,c,bold=False,mono=False,anchor=None):
    d.text(xy,str(s),font=font(n,bold,mono),fill=c,anchor=anchor)
def roundrect(d,box,r,fill,outline=None,width=1):d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def color(s):return tuple(bytes.fromhex(s.lstrip("#")))
def mix(a,b,t):
    a=color(a) if isinstance(a,str) else a;b=color(b) if isinstance(b,str) else b
    return tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def panel(w,h,t):
    im=Image.new("RGB",(w,h),t["bg"]);d=ImageDraw.Draw(im)
    roundrect(d,(1,1,w-2,h-2),19,t["bg"],t["border"],2)
    return im,d
def title(d,t,heading,sub,y=26):
    txt(d,(30,y),heading,26,t["text"],True)
    txt(d,(30,y+39),sub,15,t["muted"])
def write(im,name):
    im.save(MOTION/name,optimize=True)
def gif(frames,durations,name):
    # Shared 128-colour palette limits file size and prevents frame-to-frame colour flicker.
    palette=frames[0].quantize(colors=128,method=Image.Quantize.MEDIANCUT)
    indexed=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in frames]
    indexed[0].save(MOTION/name,save_all=True,append_images=indexed[1:],duration=durations,loop=0,optimize=True,disposal=1)
def render_hero():
    w,h=1000,286
    base=Image.new("RGB",(w,h));d=ImageDraw.Draw(base)
    # Restrained navy gradient with a luminous orbital motif, not a blinking status indicator.
    for x in range(w):
        t=x/(w-1)
        d.line((x,0,x,h),fill=mix("#08101e","#172b49",t))
    for x in range(610,w,25):d.line((x,0,x,h),fill="#20324e")
    for y in range(0,h,25):d.line((610,y,w,y),fill="#20324e")
    # Mask grid behind text and draw the right-side orbit.
    d.line((0,0,w,0),fill="#59d7fb",width=3)
    d.line((0,h-2,w,h-2),fill="#8868dc",width=3)
    cx,cy=810,139
    for rx,ry,c in [(124,99,"#315372"),(101,78,"#415b8c"),(76,58,"#38516e")]:
        d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline=c,width=2)
    for dx,dy in [(-124,0),(124,0),(0,99),(0,-99)]:
        d.ellipse((cx+dx-3,cy+dy-3,cx+dx+3,cy+dy+3),fill="#6b9dbf")
    d.ellipse((cx-48,cy-48,cx+48,cy+48),fill="#12233f",outline="#76dbf7",width=2)
    txt(d,(cx,cy),"AS",38,"#e2f4ff",True,True,"mm")
    txt(d,(35,30),"SOFTWARE ENGINEER",16,"#80e5ff",True,True)
    txt(d,(33,58),"Amir Salahshur",53,"#f4f8ff",True)
    txt(d,(37,122),"Building software. Engineering systems.",23,"#a8bcd8")
    phrases=["Full-stack engineering","DevOps & infrastructure","Workflow automation","Applied AI & intelligent systems"]
    total_frames=72;frames=[];dur=[]
    def render(i,static=False):
        im=base.copy();a=ImageDraw.Draw(im)
        phase=2*math.pi*i/total_frames
        # The position of the bright nodes changes continuously along elliptical paths.
        for j,(rx,ry,c) in enumerate([(124,99,"#79e5ff"),(101,78,"#bca2ff"),(76,58,"#e8f7ff")]):
            angle=phase*(1 if j!=1 else -1)+j*2.15
            xx=cx+rx*math.cos(angle); yy=cy+ry*math.sin(angle)
            for radius,col in [(10,mix(c,"#172b49",.76)),(6,mix(c,"#172b49",.32)),(3,c)]:
                a.ellipse((xx-radius,yy-radius,xx+radius,yy+radius),fill=col)
        group=min(3,i//18); progress=i%18
        phrase=phrases[group]
        if static:
            s="Full-stack · DevOps · automation · AI"
        else:
            n=min(len(phrase),round(len(phrase)*min(1,progress/8)))
            s=phrase[:n]
        txt(a,(37,173),">",25,"#bca2ff",True,True)
        txt(a,(64,173),s,25,"#85e7ff",True)
        if not static and progress%4!=3:
            width=a.textlength(s,font=font(25,True))
            a.rectangle((68+width,178,72+width,203),fill="#85e7ff")
        for j,lbl in enumerate(["BUILD","AUTOMATE","DEPLOY","OPTIMIZE"]):
            x=37+j*135
            roundrect(a,(x,231,x+121,254),7,"#213852" if j==group else "#14243a")
            txt(a,(x+60,243),lbl,12,"#d1e8ff" if j==group else "#95acc7",True,True,"mm")
        return im
    for i in range(total_frames):
        frames.append(render(i));dur.append(90 if i%18<9 else 110)
    write(render(8,True),"hero.png");gif(frames[8:]+frames[:8],dur[8:]+dur[:8],"hero.gif")

def render_overview(data,t,theme):
    daily=[x["count"] for x in data["daily"]]
    streak=longest=0
    for v in daily:
        streak=streak+1 if v else 0;longest=max(longest,streak)
    current=0;i=len(daily)-1
    if not daily[i]:i-=1
    while i>=0 and daily[i]:current+=1;i-=1
    im,d=panel(1000,270,t)
    title(d,t,"GitHub statistics","Public snapshot · "+source.format_date(data["as_of"]))
    cells=[("Visible contributions",sum(daily)),("Public repositories",data["public_repos"]),("Stars on originals",data["original_stars"]),("Current streak",str(current)+"d"),("Original repositories",data["original_repos"]),("Longest streak (365d)",str(longest)+"d")]
    for j,(label,value) in enumerate(cells):
        x=30+j%3*318;y=91+j//3*75
        roundrect(d,(x,y,x+304,y+67),12,t["panel"])
        d.rounded_rectangle((x+10,y+13,x+14,y+54),2,fill=t["blue"] if j%2==0 else t["violet"])
        txt(d,(x+25,y+9),label,15,t["muted"])
        txt(d,(x+25,y+29),value,28,t["text"],True)
    txt(d,(30,249),"Public repositories and contribution history only; private work is not included.",12,t["muted"])
    write(im,f"overview-{theme}.png")

def render_activity(data,t,theme):
    buckets=collections.OrderedDict()
    for x in data["daily"]:
        d=dt.date.fromisoformat(x["date"]);w=d-dt.timedelta(days=(d.weekday()+1)%7)
        buckets[w]=buckets.get(w,0)+x["count"]
    im,d=panel(1000,290,t)
    title(d,t,"Contribution activity","Weekly public contributions · rolling 365 days")
    x0,x1,y0,y1=66,965,103,217
    high=max(4,math.ceil(max(buckets.values())/4)*4)
    for k in range(5):
        val=round(high*k/4);y=y1-round((y1-y0)*k/4)
        d.line((x0,y,x1,y),fill=t["grid"],width=1)
        txt(d,(47,y),val,12,t["muted"],anchor="rm")
    n=len(buckets);bw=(x1-x0)/n
    vals=list(buckets.values());pts=[]
    lastmonth=None
    for i,(week,v) in enumerate(buckets.items()):
        xx=round(x0+(i+.5)*bw);yy=y1-round((y1-y0)*v/high);pts.append((xx,yy))
        if v:
            roundrect(d,(xx-5,yy,xx+5,y1),3,t["blue"])
        if (i==0 or week.month%2==0) and week.month!=lastmonth and i<n-2:
            txt(d,(xx,230),week.strftime("%b"),12,t["muted"],anchor="mm");lastmonth=week.month
    txt(d,(30,262),f"{sum(vals)} visible contributions · values remain unchanged during playback.",13,t["muted"])
    write(im,f"activity-{theme}.png")
    frames=[];dur=[]
    for j in range(27):
        a=im.copy();p=ImageDraw.Draw(a);index=min(n-1,round(j*(n-1)/26))
        xx,yy=pts[index]
        # Scan the actual bar chart and spotlight the exact data for that week.
        p.line((xx,96,xx,222),fill=t["violet"],width=2)
        p.ellipse((xx-5,yy-5,xx+5,yy+5),fill=t["violet"],outline=t["text"],width=1)
        label=f"{list(buckets)[index].strftime('%d %b')}  ·  {vals[index]}"
        tw=p.textlength(label,font=font(14,True))
        x=max(31,min(965-tw-25,xx+10))
        roundrect(p,(x,18,x+tw+24,47),8,t["panel"],t["border"])
        txt(p,(x+12,24),label,14,t["text"],True)
        frames.append(a);dur.append(150 if j<26 else 1200)
    gif(frames,dur,f"activity-{theme}.gif")

def render_languages(data,t,theme):
    languages=sorted(data["languages"].items(),key=lambda x:x[1],reverse=True)
    total=sum(x[1] for x in languages)
    if total<=0:return
    visible=languages[:6]
    if len(languages)>6:visible.append(("Other",sum(v for _,v in languages[6:])))
    h=max(304,112+len(visible)*34+34)
    im,d=panel(1000,h,t)
    title(d,t,"Code language composition","GitHub-reported language bytes in public original repositories")
    cx,cy=167,h//2+31;rad=95;angle=-90
    # Solid donut; actual proportions are always visible, even while the cursor travels.
    for name,val in visible:
        end=angle+val/total*360
        d.arc((cx-rad,cy-rad,cx+rad,cy+rad),start=angle,end=end,fill=COLORS.get(name,COLORS["Other"]),width=25)
        angle=end
    txt(d,(cx,cy-5),len(languages),40,t["text"],True,anchor="mm")
    txt(d,(cx,cy+23),"languages",14,t["muted"],anchor="mm")
    for i,(name,val) in enumerate(visible):
        y=105+i*34;c=COLORS.get(name,COLORS["Other"]);ratio=val/total
        d.ellipse((325,y+4,337,y+16),fill=c)
        txt(d,(348,y),name,16,t["text"],True)
        roundrect(d,(548,y+5,848,y+17),5,t["panel"])
        if ratio>0:roundrect(d,(548,y+5,548+max(2,round(300*ratio)),y+17),5,c)
        txt(d,(958,y),f"{ratio*100:.1f}%",16,t["muted"],True,anchor="ra")
    txt(d,(30,h-25),"Code size distribution, not skill level.",12,t["muted"])
    write(im,f"languages-{theme}.png")
    frames=[];dur=[]
    for j in range(26):
        a=im.copy();p=ImageDraw.Draw(a);angle=2*math.pi*j/26-math.pi/2
        xx=cx+rad*math.cos(angle);yy=cy+rad*math.sin(angle)
        p.ellipse((xx-7,yy-7,xx+7,yy+7),fill=t["text"],outline=t["bg"],width=2)
        frames.append(a);dur.append(130)
    gif(frames,dur,f"languages-{theme}.gif")

def render_calendar(data,t,theme):
    counts={dt.date.fromisoformat(x["date"]):x["count"] for x in data["daily"]}
    start=min(counts);end=max(counts);first=start-dt.timedelta(days=(start.weekday()+1)%7)
    weeks=((end-first).days//7)+1;step=16;x0=91;y0=112
    im,d=panel(1000,267,t)
    title(d,t,"Contribution trail","A moving trail over the real public contribution calendar")
    for j,label in [(1,"Mon"),(3,"Wed"),(5,"Fri")]:txt(d,(35,y0+j*step),label,11,t["muted"])
    maxcount=max(1,max(counts.values()));lastmonth=None;positions=[]
    for w in range(weeks):
        day0=first+dt.timedelta(days=w*7)
        if day0.month!=lastmonth and x0+w*step<950:
            txt(d,(x0+w*step,90),day0.strftime("%b"),11,t["muted"]);lastmonth=day0.month
        for weekday in (range(7) if w%2==0 else range(6,-1,-1)):
            day=day0+dt.timedelta(days=weekday)
            if day not in counts:continue
            val=counts[day];level=0 if not val else min(4,max(1,math.ceil(4*val/maxcount)))
            x=x0+w*step;y=y0+weekday*step
            roundrect(d,(x,y,x+12,y+12),3,t["heat"][level])
            positions.append((x,y))
    txt(d,(30,243),"Less",12,t["muted"])
    for i,c in enumerate(t["heat"]):roundrect(d,(76+i*17,242,88+i*17,254),3,c)
    txt(d,(170,243),"More",12,t["muted"])
    txt(d,(960,243),source.format_date(data["as_of"]),12,t["muted"],anchor="ra")
    write(im,f"calendar-{theme}.png")
    frames=[];dur=[]
    # Serpentine trail outlined over the calendar: cells never disappear or change intensity.
    n=len(positions)
    for i in list(range(0,n,5))+[n-1]:
        a=im.copy();p=ImageDraw.Draw(a)
        for k in range(11,0,-1):
            if i-k<0:continue
            x,y=positions[i-k];col=mix(t["bg"],t["blue"],.25+.65*(1-k/12))
            p.rounded_rectangle((x-1,y-1,x+13,y+13),radius=4,outline=col,width=2)
        x,y=positions[i]
        p.rounded_rectangle((x-2,y-2,x+14,y+14),radius=4,outline=t["violet"],width=3)
        p.ellipse((x+4,y+4,x+8,y+8),fill=t["text"])
        frames.append(a);dur.append(100 if i<n-1 else 600)
    gif(frames,dur,f"calendar-{theme}.gif")

def render_pipeline():
    im,d=panel(1000,135,DARK)
    txt(d,(30,18),"Engineering delivery workflow",20,DARK["text"],True)
    labels=["DESIGN","BUILD","TEST","DEPLOY","OBSERVE"]
    centers=[104,302,500,698,896]
    for i,(x,label) in enumerate(zip(centers,labels)):
        roundrect(d,(x-70,59,x+70,108),10,DARK["panel"],DARK["border"],2)
        txt(d,(x,83),label,17,DARK["text"],True,True,"mm")
        if i<len(centers)-1:
            d.line((x+71,83,centers[i+1]-71,83),fill="#577aa2",width=2)
            d.polygon([(centers[i+1]-75,78),(centers[i+1]-68,83),(centers[i+1]-75,88)],fill="#577aa2")
    write(im,"pipeline.png");frames=[];dur=[]
    for i in range(30):
        a=im.copy();p=ImageDraw.Draw(a);x=104+i*792/29
        p.ellipse((x-5,49,x+5,59),fill=DARK["blue"])
        group=min(4,round(i*4/29));c=centers[group]
        p.rounded_rectangle((c-70,59,c+70,108),10,outline=DARK["blue"],width=2)
        frames.append(a);dur.append(105)
    gif(frames,dur,"pipeline.gif")

def render_projects(data):
    items=[
      ("network","Auto-Update-iranian-ips","NETWORK AUTOMATION","IP routing automation","RouterOS · split tunneling","Scheduled IP-list updates", "#79e6ff"),
      ("catalog","delta-products-website.html","WEB ENGINEERING","Industrial catalog","HTML · JavaScript · RTL","Responsive bilingual product experience", "#b9a2ff"),
      ("portfolio","amirsalahshur","PORTFOLIO","Engineering portfolio","Next.js · TypeScript","Profile, work and technical capabilities", "#6ce4b9")]
    repos={r["name"]:r for r in data.get("repositories",[])}
    for key,repo,tag,name,tech,desc,accent in items:
        im,d=panel(480,202,DARK)
        d.rounded_rectangle((18,20,25,182),3,fill=accent)
        txt(d,(39,20),tag,13,accent,True,True)
        txt(d,(38,49),name,25,DARK["text"],True)
        txt(d,(39,89),tech,15,DARK["muted"])
        txt(d,(39,119),desc,14,DARK["muted"])
        if repo in repos:
            item=repos[repo];updated=(item.get("pushed_at") or "")[:10]
            meta=f"{item['stars']} stars"+("  ·  Updated "+updated if updated else "")
            txt(d,(39,162),meta,13,accent,True)
        d.line((435,180,452,163),fill=accent,width=3)
        d.line((440,163,452,163,452,175),fill=accent,width=3)
        write(im,f"project-{key}.png")

def render_buttons():
    # Keep one high-contrast color system across both GitHub themes.
    for key,label,ic,accent in [
      ("portfolio","Portfolio","<>","#79e6ff"),("github","Repositories","{}","#79e6ff"),("linkedin","LinkedIn","in","#9bc4ff"),("email","Email","@","#ffc289"),("telegram","Telegram","↑","#79e6ff"),("x","X / Twitter","X","#d4d4e6")]:
        width=round(font(21,True).getlength(label))+90
        im,d=panel(width,58,DARK)
        roundrect(d,(10,10,46,46),9,"#203551")
        txt(d,(28,28),ic,19,accent,True,True,"mm")
        txt(d,(56,17),label,21,DARK["text"],True)
        d.line((width-20,34,width-12,26),fill=accent,width=2);d.line((width-20,26,width-12,26,width-12,34),fill=accent,width=2)
        write(im,f"button-{key}.png")

def render_skills():
    for group in source.SKILLS.values():
        for key,label,accent in group:
            w=round(font(21,True).getlength(label))+50
            im,d=panel(w,46,DARK)
            roundrect(d,(11,13,17,33),3,accent)
            txt(d,(26,9),label,21,DARK["text"],True)
            im.save(OUT/"skills"/(key+".png"),optimize=True)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--charts-only",action="store_true")
    parser.add_argument("--snapshot",type=Path)
    args=parser.parse_args()
    data=json.loads(args.snapshot.read_text()) if args.snapshot else source.fetch_public()
    (OUT/"public-data.json").write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    for theme,t in [("dark",DARK),("light",LIGHT)]:
        render_overview(data,t,theme);render_activity(data,t,theme);render_languages(data,t,theme);render_calendar(data,t,theme)
    render_projects(data)
    if not args.charts_only:
        render_hero();render_pipeline();render_buttons();render_skills()
    print("Rendered profile motion assets:",data["as_of"])
if __name__=="__main__":main()
