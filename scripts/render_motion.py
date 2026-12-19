"""Generate theme-aware animated portfolio visuals from authenticated public GitHub data.

Logos and fonts are bundled; neither viewing nor rendering charts depends on image CDNs.
Chart values remain visible during animation; moving highlights identify real observations.
"""
from __future__ import annotations
import argparse, collections, datetime as dt, json, math
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
import render_profile as source
OUT=source.OUT
MOTION=OUT/"motion"
MOTION.mkdir(parents=True,exist_ok=True)
BRAND=OUT/"brand"
ATLAS=Image.open(BRAND/"marks.png").convert("RGBA")
MARKS=json.loads((BRAND/"marks.json").read_text())
DARK={"bg":"#0d131e","panel":"#151e2c","panel2":"#1c2938","border":"#2a394b","text":"#f1f5fa","muted":"#a2b3c5","accent":"#56e0c3","accent2":"#8ca9ff","grid":"#293748","heat":["#1e2b38","#22564f","#238b7a","#38c7a8","#8cf5d8"]}
LIGHT={"bg":"#f7f9fc","panel":"#edf2f7","panel2":"#ffffff","border":"#d4dfe8","text":"#102238","muted":"#53697c","accent":"#087d70","accent2":"#3f60bd","grid":"#dfe7ef","heat":["#e4edf1","#bde6da","#6ecbb7","#249781","#087364"]}
COLORS={"HTML":"#ef8158","TypeScript":"#438fe2","JavaScript":"#e7c550","CSS":"#9982e6","RouterOS Script":"#42c6a9","Python":"#5aa5dc","Go":"#57c8d8","Shell":"#7bc370","Rust":"#d88b64","Other":"#93a4ba"}
LANG_MARKS={"HTML":"html","TypeScript":"typescript","JavaScript":"javascript","CSS":"css","RouterOS Script":"routeros","Python":"python","Go":"go","Rust":"rust","Shell":"portfolio"}
LIGHT_TILE={"nextjs","express","rust","github","routeros","x"}
@lru_cache(maxsize=160)
def font(n,bold=False,mono=False):
    f="DMMono_400Regular.ttf" if mono else "SpaceGrotesk_700Bold.ttf" if bold else "SpaceGrotesk_400Regular.ttf"
    return ImageFont.truetype(str(OUT/"fonts"/f),n)
def txt(d,xy,s,n,c,bold=False,mono=False,anchor=None):
    d.text(xy,str(s),font=font(n,bold,mono),fill=c,anchor=anchor)
def rr(d,box,r,fill,outline=None,width=1):d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def color(s):return tuple(bytes.fromhex(s.lstrip("#"))) if isinstance(s,str) else tuple(s)
def mix(a,b,t):return tuple(round(x+(y-x)*t) for x,y in zip(color(a),color(b)))
def panel(w,h,t):
    # Slightly elevated edge, neutral interior, one coherent accent system.
    im=Image.new("RGB",(w,h),t["bg"]);d=ImageDraw.Draw(im)
    rr(d,(1,1,w-2,h-2),19,t["bg"],t["border"],2)
    return im,d
def title(d,t,heading,sub,y=26):
    txt(d,(30,y),heading,28,t["text"],True)
    txt(d,(31,y+38),sub,15,t["muted"])
def write(im,name):im.save(MOTION/name,optimize=True)
def gif(frames,durations,name):
    palette=frames[0].quantize(colors=256,method=Image.Quantize.MEDIANCUT)
    indexed=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in frames]
    indexed[0].save(MOTION/name,save_all=True,append_images=indexed[1:],duration=durations,loop=0,optimize=True,disposal=1)
@lru_cache(maxsize=256)
def logo(key,size):
    x,y,w,h=MARKS[key]["rect"];return ATLAS.crop((x,y,x+w,y+h)).resize((size,size),Image.Resampling.LANCZOS)
def mark(im,key,x,y,size,light=False):
    if key not in MARKS:return
    img=logo(key,size)
    im.paste(img,(round(x),round(y)),img)
def logo_tile(im,d,key,x,y,size,t=DARK):
    tile="#eef3f8" if key in LIGHT_TILE or MARKS.get(key,{}).get("type","").startswith("Generic") else t["panel2"]
    rr(d,(x,y,x+size,y+size),max(6,size//5),tile,t["border"],1)
    inset=max(3,round(size*.12));mark(im,key,x+inset,y+inset,size-2*inset)
def gradient_line(d,x0,y0,x1,y1,a,b,w=2):
    if x0==x1:
        for i in range(y1-y0+1):d.line((x0,y0+i,x0+w-1,y0+i),fill=mix(a,b,i/max(1,y1-y0)))
    else:
        for i in range(x1-x0+1):d.line((x0+i,y0,x0+i,y0+w-1),fill=mix(a,b,i/max(1,x1-x0)))
def render_hero():
    w,h=1000,310;base=Image.new("RGB",(w,h));d=ImageDraw.Draw(base)
    for x in range(w):
        p=x/(w-1);d.line((x,0,x,h),fill=mix("#0b111c","#182b3a",p))
    for x in range(610,w,28):d.line((x,0,x,h),fill="#243747")
    for y in range(0,h,28):d.line((610,y,w,y),fill="#243747")
    gradient_line(d,0,0,w-1,0,"#58e2c5","#8ca9ff",4)
    d.line((0,h-2,w,h-2),fill="#2a3c4b",width=2)
    cx,cy=807,154
    d.ellipse((cx-126,cy-106,cx+126,cy+106),outline="#385365",width=2)
    d.ellipse((cx-100,cy-82,cx+100,cy+82),outline="#304959",width=1)
    nodes=[("typescript",807,44),("react",921,98),("python",921,211),("docker",807,264),("postgresql",693,211),("tensorflow",693,98)]
    for _,x,y in nodes:d.line((cx,cy,x,y),fill="#3b5567",width=1)
    d.ellipse((cx-47,cy-47,cx+47,cy+47),fill="#162d38",outline="#56e0c3",width=2)
    txt(d,(cx,cy-4),"AS",36,"#ecfbf8",True,anchor="mm")
    txt(d,(cx,cy+22),"ENGINEERING",9,"#a3ccca",mono=True,anchor="mm")
    for key,x,y in nodes:logo_tile(base,d,key,x-27,y-27,54)
    txt(d,(38,32),"SOFTWARE ENGINEER",16,"#69e7cd",mono=True)
    txt(d,(35,63),"Amir Salahshur",57,"#f4f8fc",True)
    txt(d,(38,132),"Building software. Engineering systems.",23,"#b7c8d9")
    phrases=["Full-stack software engineering","DevOps & infrastructure","Workflow automation","Applied AI & intelligent systems"]
    rolelabels=["FULL-STACK","DEVOPS","AUTOMATION","APPLIED AI"]
    def frame(i,static=False):
        a=base.copy();p=ImageDraw.Draw(a);phase=2*math.pi*i/80
        for j,(rx,ry,c) in enumerate([(126,106,"#66e7cc"),(100,82,"#9cb6ff")]):
            angle=phase*(1 if not j else -1)+j*1.6;xx=cx+rx*math.cos(angle);yy=cy+ry*math.sin(angle)
            for radius,alpha in [(12,.18),(8,.38),(4,1)]:
                p.ellipse((xx-radius,yy-radius,xx+radius,yy+radius),fill=mix("#1d3442",c,alpha))
        group=min(3,i//20);progress=i%20
        # The pulse is an aesthetic emphasis on technology nodes, not a live system status.
        k=(i//7)%len(nodes);_,x,y=nodes[k]
        rr(p,(x-29,y-29,x+29,y+29),13,None,"#66e7cc",2)
        s="Full-stack · DevOps · automation · AI" if static else phrases[group][:min(len(phrases[group]),round(len(phrases[group])*min(1,progress/8)))]
        txt(p,(38,181),">",23,"#8ca9ff",mono=True)
        txt(p,(64,179),s,25,"#82efd7",True)
        if not static and progress%4!=3:
            tw=p.textlength(s,font=font(25,True));p.rectangle((69+tw,182,72+tw,205),fill="#82efd7")
        for j,label in enumerate(rolelabels):
            x=38+j*136
            rr(p,(x,239,x+123,270),8,"#234838" if j==group else "#1b2c3a","#416456" if j==group else "#2b4252")
            txt(p,(x+61,254),label,12,"#a4f3df" if j==group else "#b1c2d4",mono=True,anchor="mm")
        return a
    frames=[frame(i) for i in range(80)];dur=[95 if i%20<9 else 135 for i in range(80)]
    write(frame(10,True),"hero.png");gif(frames[10:]+frames[:10],dur[10:]+dur[:10],"hero.gif")
def render_overview(data,t,theme):
    daily=[x["count"] for x in data["daily"]];run=longest=0
    for v in daily:run=run+1 if v else 0;longest=max(longest,run)
    current=0;i=len(daily)-1
    if not daily[i]:i-=1
    while i>=0 and daily[i]:current+=1;i-=1
    im,d=panel(1000,302,t);title(d,t,"GitHub statistics","Public snapshot · "+source.format_date(data["as_of"]))
    cells=[("Visible contributions",sum(daily),"activity"),("Public repositories",data["public_repos"],"repo"),("Stars on originals",data["original_stars"],"star"),("Current streak",str(current)+"d","streak"),("Original repositories",data["original_repos"],"layers"),("Longest streak (365d)",str(longest)+"d","calendar")]
    for j,(label,value,key) in enumerate(cells):
        x=30+j%3*318;y=91+j//3*88;accent=t["accent"] if j%2==0 else t["accent2"]
        rr(d,(x,y,x+304,y+79),13,t["panel"],t["border"],1)
        logo_tile(im,d,key,x+12,y+20,40,t)
        txt(d,(x+66,y+10),label,15,t["muted"])
        txt(d,(x+66,y+29),value,34,t["text"],True)
        d.rounded_rectangle((x+287,y+15,x+291,y+64),2,fill=accent)
    txt(d,(30,279),"Public contributions and repositories only; private work is not included.",13,t["muted"])
    write(im,f"overview-{theme}.png")
def render_activity(data,t,theme):
    buckets=collections.OrderedDict()
    for x in data["daily"]:
        d=dt.date.fromisoformat(x["date"]);w=d-dt.timedelta(days=(d.weekday()+1)%7);buckets[w]=buckets.get(w,0)+x["count"]
    im,d=panel(1000,335,t);title(d,t,"Contribution activity","Weekly contributions · rolling 365 days")
    x0,x1,y0,y1=64,964,114,252;vals=list(buckets.values());high=max(4,math.ceil(max(vals)/4)*4)
    for k in range(5):
        val=round(high*k/4);y=y1-round((y1-y0)*k/4)
        d.line((x0,y,x1,y),fill=t["grid"],width=1);txt(d,(49,y),val,12,t["muted"],anchor="rm")
    n=len(vals);bw=(x1-x0)/max(1,n-1)
    pts=[(round(x0+i*bw),y1-round((y1-y0)*v/high)) for i,v in enumerate(vals)]
    # True weekly series. A translucent fill carries no additional data encoding.
    overlay=Image.new("RGBA",im.size,(0,0,0,0));o=ImageDraw.Draw(overlay)
    o.polygon([(x0,y1)]+pts+[(x1,y1)],fill=(*color(t["accent"]),37 if theme=="dark" else 25))
    im=Image.alpha_composite(im.convert("RGBA"),overlay).convert("RGB");d=ImageDraw.Draw(im)
    d.line(pts,fill=t["accent"],width=3,joint="curve")
    month=None
    for i,((week,v),(xx,yy)) in enumerate(zip(buckets.items(),pts)):
        if v:
            d.ellipse((xx-4,yy-4,xx+4,yy+4),fill=t["accent"],outline=t["bg"],width=1)
        if (i==0 or week.month%2==0) and week.month!=month and i<n-2:
            txt(d,(xx,267),week.strftime("%b"),12,t["muted"],anchor="mm");month=week.month
    txt(d,(30,307),f"{sum(vals)} visible contributions",14,t["text"],True)
    txt(d,(966,307),f"Peak week: {max(vals)}",14,t["muted"],anchor="ra")
    write(im,f"activity-{theme}.png");frames=[];dur=[];items=list(buckets)
    for i in range(n):
        a=im.copy();p=ImageDraw.Draw(a);xx,yy=pts[i]
        p.line((xx,107,xx,258),fill=t["accent2"],width=1)
        p.ellipse((xx-9,yy-9,xx+9,yy+9),outline=t["accent2"],width=2)
        p.ellipse((xx-4,yy-4,xx+4,yy+4),fill=t["accent2"])
        label=f"Week of {items[i].strftime('%d %b')}  ·  {vals[i]}"
        tw=p.textlength(label,font=font(14,True))
        rr(p,(966-tw-25,24,966,55),8,t["panel"],t["border"])
        txt(p,(953,39),label,14,t["text"],True,anchor="rm")
        frames.append(a);dur.append(330 if vals[i] else 95)
    dur[-1]=max(dur[-1],700);gif(frames,dur,f"activity-{theme}.gif")
def render_languages(data,t,theme):
    languages=sorted(data["languages"].items(),key=lambda x:x[1],reverse=True);total=sum(x[1] for x in languages)
    if total<=0:return
    visible=languages[:6]
    if len(languages)>6:visible.append(("Other",sum(v for _,v in languages[6:])))
    h=max(330,112+len(visible)*40+35);im,d=panel(1000,h,t)
    title(d,t,"Code language composition","GitHub-reported language bytes in public original repositories")
    cx,cy=168,h//2+34;rad=102;angle=-90;arcs=[]
    for name,val in visible:
        end=angle+val/total*360;c=COLORS.get(name,COLORS["Other"]);arcs.append((angle,end,c))
        d.arc((cx-rad,cy-rad,cx+rad,cy+rad),start=angle,end=end,fill=c,width=30);angle=end
    txt(d,(cx,cy-8),len(languages),45,t["text"],True,anchor="mm")
    txt(d,(cx,cy+27),"languages",14,t["muted"],anchor="mm")
    rows=[]
    for i,(name,val) in enumerate(visible):
        y=105+i*40;c=COLORS.get(name,COLORS["Other"]);ratio=val/total;rows.append((y,c))
        key=LANG_MARKS.get(name)
        if key:logo_tile(im,d,key,316,y-3,29,t)
        else:d.ellipse((324,y+4,336,y+16),fill=c)
        txt(d,(355,y),name,17,t["text"],True)
        rr(d,(560,y+5,846,y+17),6,t["panel"])
        if ratio>0:rr(d,(560,y+5,560+max(2,round(286*ratio)),y+17),6,c)
        txt(d,(960,y),f"{ratio*100:.1f}%",17,t["text"],True,anchor="ra")
    txt(d,(30,h-25),"Code size distribution, not proficiency.",12,t["muted"])
    write(im,f"languages-{theme}.png");frames=[];dur=[]
    # Highlight each actual segment and matching row; the proportions remain fixed.
    for i,(start,end,c) in enumerate(arcs):
        for j in range(6):
            a=im.copy();p=ImageDraw.Draw(a);y,_=rows[i]
            p.rounded_rectangle((308,y-7,965,y+28),radius=8,outline=mix(c,t["border"],.15),width=2)
            angle=math.radians(start+(end-start)*(j+1)/6);xx=cx+rad*math.cos(angle);yy=cy+rad*math.sin(angle)
            p.ellipse((xx-7,yy-7,xx+7,yy+7),fill=t["text"],outline=t["bg"],width=2)
            frames.append(a);dur.append(110 if j<5 else 570)
    gif(frames,dur,f"languages-{theme}.gif")
def render_calendar(data,t,theme):
    counts={dt.date.fromisoformat(x["date"]):x["count"] for x in data["daily"]}
    start=min(counts);end=max(counts);first=start-dt.timedelta(days=(start.weekday()+1)%7);weeks=((end-first).days//7)+1
    step=16;x0=91;y0=119;im,d=panel(1000,283,t);title(d,t,"Contribution trail","Animated route across real daily contribution activity")
    for j,label in [(1,"Mon"),(3,"Wed"),(5,"Fri")]:txt(d,(35,y0+j*step),label,12,t["muted"])
    maximum=max(1,max(counts.values()));month=None;positions=[]
    for w in range(weeks):
        day0=first+dt.timedelta(days=w*7)
        if day0.month!=month and x0+w*step<950:txt(d,(x0+w*step,99),day0.strftime("%b"),12,t["muted"]);month=day0.month
        for weekday in (range(7) if w%2==0 else range(6,-1,-1)):
            day=day0+dt.timedelta(days=weekday)
            if day not in counts:continue
            val=counts[day];level=0 if not val else min(4,max(1,math.ceil(4*val/maximum)))
            x=x0+w*step;y=y0+weekday*step;rr(d,(x,y,x+12,y+12),3,t["heat"][level]);positions.append((x,y,day,val))
    txt(d,(30,257),"Less",12,t["muted"])
    for i,c in enumerate(t["heat"]):rr(d,(75+i*17,257,87+i*17,269),3,c)
    txt(d,(167,257),"More",12,t["muted"]);txt(d,(960,257),source.format_date(data["as_of"]),12,t["muted"],anchor="ra")
    write(im,f"calendar-{theme}.png");frames=[];dur=[];n=len(positions)
    for i in list(range(0,n,5))+[n-1]:
        a=im.copy();p=ImageDraw.Draw(a)
        for k in range(15,0,-1):
            if i-k<0:continue
            x,y,_,_=positions[i-k];col=mix(t["bg"],t["accent"],.24+.74*(1-k/16))
            p.rounded_rectangle((x-1,y-1,x+13,y+13),radius=4,outline=col,width=2)
            nx,ny,_,_=positions[i-k+1]
            p.line((x+6,y+6,nx+6,ny+6),fill=col,width=2)
        x,y,day,val=positions[i];p.rounded_rectangle((x-2,y-2,x+14,y+14),radius=4,outline=t["accent2"],width=3)
        p.ellipse((x+3,y+3,x+9,y+9),fill=t["accent2"])
        label=f"{day.strftime('%d %b')}  ·  {val} contributions";tw=p.textlength(label,font=font(14,True))
        rr(p,(967-tw-24,24,967,56),8,t["panel"],t["border"])
        txt(p,(955,40),label,14,t["text"],True,anchor="rm")
        frames.append(a);dur.append(100 if i<n-1 else 600)
    gif(frames,dur,f"calendar-{theme}.gif")
def render_pipeline():
    im,d=panel(1000,153,DARK);txt(d,(30,18),"Engineering delivery workflow",23,DARK["text"],True)
    nodes=[("DESIGN","design"),("BUILD","build"),("TEST","test"),("DEPLOY","deploy"),("OBSERVE","observe")];centers=[104,302,500,698,896]
    for i,(x,(label,key)) in enumerate(zip(centers,nodes)):
        rr(d,(x-76,61,x+76,125),11,DARK["panel"],DARK["border"],1);logo_tile(im,d,key,x-61,76,33)
        txt(d,(x+10,93),label,15,DARK["text"],True,anchor="mm")
        if i<len(centers)-1:
            d.line((x+77,93,centers[i+1]-77,93),fill="#4b6677",width=2)
            d.polygon([(centers[i+1]-84,88),(centers[i+1]-76,93),(centers[i+1]-84,98)],fill="#4b6677")
    write(im,"pipeline.png");frames=[];dur=[]
    for i in range(40):
        a=im.copy();p=ImageDraw.Draw(a);x=104+i*792/39;group=min(4,round(i*4/39));c=centers[group]
        p.ellipse((x-5,53,x+5,63),fill=DARK["accent"])
        p.rounded_rectangle((c-76,61,c+76,125),11,outline=DARK["accent"],width=2)
        frames.append(a);dur.append(90)
    gif(frames,dur,"pipeline.gif")
def render_projects(data):
    items=[
      ("network","Auto-Update-iranian-ips","NETWORK AUTOMATION","IP routing automation","RouterOS · split tunneling","Scheduled IP-list updates","routeros","#56e0c3"),
      ("catalog","delta-products-website.html","WEB ENGINEERING","Industrial catalog","HTML · JavaScript · RTL","Responsive bilingual product experience","html","#f3ab7c"),
      ("portfolio","amirsalahshur","PORTFOLIO","Engineering portfolio","Next.js · TypeScript","Profile, work and technical capabilities","nextjs","#8ca9ff")]
    repos={r["name"]:r for r in data.get("repositories",[])}
    for key,repo,tag,name,tech,desc,icon,accent in items:
        im,d=panel(480,204,DARK);logo_tile(im,d,icon,407,20,48)
        txt(d,(25,22),tag,13,accent,mono=True)
        txt(d,(24,56),name,27,DARK["text"],True)
        txt(d,(25,96),tech,16,DARK["muted"])
        txt(d,(25,124),desc,14,DARK["muted"])
        d.line((25,150,455,150),fill=DARK["border"],width=1)
        if repo in repos:
            item=repos[repo];updated=(item.get("pushed_at") or "")[:10]
            meta=f"{item['stars']} "+("star" if item["stars"]==1 else "stars")+("  ·  Last push "+updated if updated else "")
            txt(d,(25,170),meta,13,accent,True)
        d.line((435,181,451,165),fill=accent,width=2)
        d.line((440,165,451,165,451,176),fill=accent,width=2)
        write(im,f"project-{key}.png")
def render_buttons():
    items=[("portfolio","Portfolio","portfolio"),("github","Repositories","github"),("linkedin","LinkedIn","linkedin"),("email","Email","email"),("telegram","Telegram","telegramapi"),("x","X / Twitter","x")]
    for key,label,ic in items:
        width=round(font(21,True).getlength(label))+90;im,d=panel(width,58,DARK)
        logo_tile(im,d,ic,9,10,38);txt(d,(57,17),label,21,DARK["text"],True)
        d.line((width-20,34,width-12,26),fill=DARK["accent"],width=2);d.line((width-20,26,width-12,26,width-12,34),fill=DARK["accent"],width=2)
        write(im,f"button-{key}.png")
def render_skills():
    for group in source.SKILLS.values():
        for key,label,accent in group:
            ids=["html","css"] if key=="htmlcss" else [key]
            w=round(font(25,True).getlength(label))+len(ids)*43+30
            im,d=panel(w,64,DARK)
            for i,ic in enumerate(ids):logo_tile(im,d,ic,9+i*43,9,46)
            txt(d,(16+len(ids)*43,17),label,25,DARK["text"],True)
            im.save(OUT/"skills"/(key+".png"),optimize=True)
def main():
    parser=argparse.ArgumentParser();parser.add_argument("--charts-only",action="store_true");parser.add_argument("--snapshot",type=source.Path)
    args=parser.parse_args();data=json.loads(args.snapshot.read_text()) if args.snapshot else source.fetch_public()
    (OUT/"public-data.json").write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    for theme,t in [("dark",DARK),("light",LIGHT)]:
        render_overview(data,t,theme);render_activity(data,t,theme);render_languages(data,t,theme);render_calendar(data,t,theme)
    render_projects(data)
    if not args.charts_only:render_hero();render_pipeline();render_buttons();render_skills()
    print("Rendered profile brand visuals:",data["as_of"])
if __name__=="__main__":main()
