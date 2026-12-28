"""The terminal half of the README: spinning pyramid, signals, bubble sort and a small network, all in ASCII."""
import math,random
from pathlib import Path
from html import escape
IMAGES=Path(__file__).parent.parent/"images"
R=random.Random(7)
GL="!<>-_\\/[]{}=+*^?#%&$@0123456789abcdefxyz"
CREDIT="<!-- Text scramble and orbit spinner adapted from ascii.rest, MIT License, Copyright (c) 2026 bas3line, https://github.com/bas3line/ascii -->"
BASE="""svg{--i:#151614;--b:#FAFAF8;--g:#7A7A77}@media (prefers-color-scheme:dark){svg{--i:#FAFAF8;--b:#151614;--g:#8d8d89}}
text{font-family:ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace;white-space:pre;fill:var(--i)}.g{fill:var(--g)}.bg{fill:var(--b)}
.fr{fill:none;stroke:var(--g);stroke-dasharray:1;stroke-dashoffset:1;animation:dr 1.7s cubic-bezier(.65,0,.35,1) forwards}@keyframes dr{to{stroke-dashoffset:0}}
@keyframes bl{0%{opacity:1}50%,100%{opacity:0}}.c{animation:bl 1s step-end infinite}"""
def frame(w,h,label,m=12,foot=None):
    s=f'<rect class="bg" width="{w}" height="{h}"/><path class="fr" pathLength="1" d="M{m} {m}H{w-m}V{h-m}H{m}Z"/>'
    lw=len(label)*7.3+12
    s+=f'<rect class="bg" x="{m+12}" y="0" width="{lw}" height="{m*2-1}"/><text x="{m+18}" y="{m+4}" font-size="12">{label}</text>'
    if foot:
        fw=len(foot)*7.3+12
        s+=f'<rect class="bg" x="{w-m-12-fw}" y="{h-m*2+1}" width="{fw}" height="{m*2-1}"/><text x="{w-m-6-fw}" y="{h-m+4}" font-size="12">{foot}</text>'
    return s
def block(rows,x,y,fs,lh,cls):
    return f'<text class="{cls}" xml:space="preserve" font-size="{fs}">'+"".join(f'<tspan x="{x}" y="{y+i*lh}">{escape(r)}</tspan>' for i,r in enumerate(rows) if r.strip())+'</text>'
def cyc(css,name,n,ms):
    """n frames looping forever, frame k gets class name+k"""
    css.append(f"@keyframes {name}{{0%{{opacity:1}}{100*(ms+3)/(n*ms):.4f}%{{opacity:0}}100%{{opacity:0}}}}")
    for k in range(n):css.append(f".{name}{k}{{opacity:0;animation:{name} {n*ms}ms step-end {(k-n-.3)*ms:.0f}ms infinite}}")
def slot(css,cls,a,b,L):
    k=("0%{opacity:0}" if a>0 else "")+f"{a/L*100:.2f}%{{opacity:1}}"+(f"{b/L*100:.2f}%{{opacity:0}}" if b<L else "")+f"100%{{opacity:{0 if b<L else 1}}}"
    css.append(f"@keyframes {cls}{{{k}}}.{cls}{{opacity:0;animation:{cls} {L}s step-end infinite}}")
def dec(t,s):
    n=max(1,len(t)-1)
    return "".join(c if c==" " or s>i/n*.9+((i*37)%11)/110 else R.choice(GL) for i,c in enumerate(t))
def save(n,w,h,css,body,aria,still):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{aria}">{CREDIT}<style>{BASE}{"".join(css)}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.fr{{stroke-dashoffset:0}}.f,.camel{{opacity:0}}{still}{{opacity:1!important}}}}</style>{body}</svg>'
    open(IMAGES / f"{n}.svg", "w", encoding="utf-8").write(s);print(n,len(s))

# ---------- hero ----------
def pyramid(th,CW=52,RH=25,cw=6.6,lh=11):
    H=1.35;tilt=.36;ct,st=math.cos(tilt),math.sin(tilt);S=112.
    lx,ly,lz=(-.62,.42,-.66)
    fr=[]
    faces=[]
    for q in range(4):
        a=th+q*math.pi/2
        n=(math.sin(a)*H,1.0,math.cos(a)*H);l=math.hypot(*n[:2],n[2]);faces.append([v/l for v in n])
    fd=[f[1]*H for f in faces]
    rows=[]
    for r in range(RH):
        o=""
        for c in range(CW):
            u=(c-CW/2+.5)*cw/S; v=((RH*.56)-r)*lh/S+.42
            # orthographic ray, camera looks down slightly
            ox,oy,oz=u,v*ct+3*st,v*st*1-3*ct
            dx,dy,dz=0,-st,ct
            tn,tf,hit=-9,99,None
            for f,d in zip(faces,fd):
                den=f[1]*dy+f[2]*dz;num=d-(f[0]*ox+f[1]*oy+f[2]*oz)
                if abs(den)<1e-9:
                    if num<0:tn=1e9
                    continue
                t=num/den
                if den<0:
                    if t>tn:tn,hit=t,f
                else:tf=min(tf,t)
            if dy<0:tf=min(tf,-oy/dy)
            if hit is None or tn>tf:o+=" ";continue
            y=oy+dy*tn
            b=max(0,hit[0]*lx+hit[1]*ly+hit[2]*lz)
            if y>H*.76:o+="*";continue
            lum=.02+.86*b
            k=int((1-min(1,lum))*8.9)
            if int(y*9.5)%2==0:k=max(0,k-2)
            o+=".:-=+*#%@"[k]
        rows.append(o.rstrip())
    return rows
W,H=800,340;css=[];b=frame(W,H,"~yaya",foot="lives in lahti")
N=24;cyc(css,"y",N,110)
for k in range(N):b+=block(pyramid(k/N*math.pi/2),432,48,11,11,f"y{k}")
L=16.0
def scr(t,x,y,fs,cls0,a,e,steps=12,dt=.07):
    global b
    for i in range(steps):
        c=f"{cls0}{i}";slot(css,c,a+i*dt,a+(i+1)*dt,L);b+=f'<text class="{c}" x="{x}" y="{y}" font-size="{fs}">{escape(dec(t,i/steps))}</text>'
    c=cls0+"h";slot(css,c,a+steps*dt,e-.5,L);b+=f'<text class="{c}" x="{x}" y="{y}" font-size="{fs}">{escape(t)}</text>'
    for i in range(5):
        c=f"{cls0}q{i}";slot(css,c,e-.5+i*.1,e-.4+i*.1,L);b+=f'<text class="{c}" x="{x}" y="{y}" font-size="{fs}">{escape(dec(t,1-(i+1)/5))}</text>'
scr("Hi, I'm Yehia",44,132,44,"n",.2,16)
b+='<text x="46" y="180" font-size="18">$</text>'
for j,t in enumerate(["systems","software engineering","ai","egyptian btw"]):scr(t,68,180,18,"w"+"abcd"[j],j*4,j*4+4,8)
P=[(0,1),(0,2),(0,3),(1,4),(2,3),(2,2),(2,1),(1,0)];cyc(css,"o",8,100)
for s in range(8):
    b+=f'<g class="o{s}">'+"".join(f'<text x="{46+c*9}" y="{216+r*12}" font-size="14"{"" if i in(s,(s-1)%8) else " class=\"g\""}>{"o" if i==s else "°" if i==(s-1)%8 else "·"}</text>' for i,(r,c) in enumerate(P))+'</g>'
for i in range(34):
    x=R.uniform(400,785);d=R.uniform(5,9)
    b+=f'<text class="f g" x="{x:.0f}" y="26" font-size="13" style="animation-duration:{d:.1f}s;animation-delay:{-R.uniform(0,9):.1f}s">{R.choice("**.·+")}</text>'
css.append("@keyframes fall{0%{transform:translateY(0);opacity:0}6%,94%{opacity:1}100%{transform:translate(-22px,276px);opacity:0}}.f{animation:fall 7s linear infinite}")
b+=f'<text class="g" x="24" y="318" font-size="12" textLength="752">{"".join(R.choice("~~~-~^~.") for _ in range(104))}</text>'
camel=[["         __ ","   __   /o_>","  /  \\_/ / ","~/______/  ","  |\\  |\\   "],["         __ ","   __   /o_>","  /  \\_/ / ","~/______/  ","  /|  /|   "]]
cyc(css,"k",2,320)
b+='<g class="camel">'+block(camel[0],0,262,12,12,"k0")+block(camel[1],0,262,12,12,"k1")+'</g>'
css.append("@keyframes walk{from{transform:translateX(24px)}to{transform:translateX(690px)}}.camel text{stroke:var(--b);stroke-width:5px;paint-order:stroke;stroke-linejoin:round}.camel{animation:walk 26s linear infinite}")
save("hero",W,H,css,b,"Hi, I'm Yehia. A spinning ASCII pyramid in the snow and a passing camel. Systems, software engineering, AI, Egyptian by the way. Lives in Lahti.",".y3,.nh,.wah,.o0")

# ---------- panels ----------
w,h=270,200
def cap(t):return f'<text class="g" x="{w/2}" y="172" font-size="12" text-anchor="middle">{t}</text>'
# systems: logic analyser
css=[];b=frame(w,h,"systems")+f'<clipPath id="c"><rect x="84" y="30" width="162" height="120"/></clipPath>'
for i,(nm,bits,sp) in enumerate([("linux","1011001110100101",7),("arduino","1010101010101010",5),("pi","1110010001101100",9)]):
    y=64+i*36;b+=f'<text x="28" y="{y}" font-size="12">{nm}</text>'
    u=12;d=f"M0 {y+2}";
    for rep in range(3):
        for j,ch in enumerate(bits):
            yy=y-14 if ch=="1" else y+2;d+=f"V{yy}h{u}"
    css.append(f".l{i}{{animation:sc {sp}s linear infinite}}")
    b+=f'<g clip-path="url(#c)"><g transform="translate(84 0)"><path class="l{i}" d="{d}" fill="none" stroke="var(--i)"/></g></g>'
css.append(f"@keyframes sc{{from{{transform:translateX(-{16*12}px)}}to{{transform:translateX(0)}}}}")
save("systems",w,h,css,b+cap("low-level tinkering"),"Systems: Linux, Arduino and Raspberry Pi drawn as live signal traces","")
# software: bubble sort
a=[5,2,8,1,7,3,6,4];fr=[(a[:],None)]
x=a[:]
for i in range(8):
    for j in range(7-i):
        if x[j]>x[j+1]:x[j],x[j+1]=x[j+1],x[j];fr.append((x[:],j))
fr+= [(x[:],None)]*8
css=[];b=frame(w,h,"software");cyc(css,"s",len(fr),260)
for k,(v,j) in enumerate(fr):
    rows=["".join(("@@ " if j is not None and c in(j,j+1) else "## ") if v[c]>=8-r else "   " for c in range(8)) for r in range(8)]
    b+=block(rows,54,44,12,14.5,f"s{k}")
save("software",w,h,css,b+cap("python · javascript · web"),"Software: a bubble sort running in ASCII. Python, JavaScript, web",f".s{len(fr)-1}")
# ai: network
css=[];b=frame(w,h,"ai");ly=[3,4,4,2];pt=[]
for i,n in enumerate(ly):pt.append([(48+i*58,92+(k-(n-1)/2)*30) for k in range(n)])
T=2.6;css.append(f"@keyframes pu{{0%{{stroke-dashoffset:.18}}28%,100%{{stroke-dashoffset:-1}}}}.p{{fill:none;stroke:var(--i);stroke-width:1.6;stroke-dasharray:.18 3;stroke-dashoffset:.18;animation:pu {T}s linear infinite}}")
for i in range(3):
    for A in pt[i]:
        for B in pt[i+1]:
            d=f'd="M{A[0]} {A[1]}L{B[0]} {B[1]}"';b+=f'<path {d} stroke="var(--g)" stroke-opacity=".35" fill="none"/>'
            if R.random()<.6:b+=f'<path class="p" pathLength="1" {d} style="animation-delay:{i*.8+R.uniform(0,.25)-T:.2f}s"/>'
css.append(f"@keyframes no{{0%{{fill:var(--i)}}22%,100%{{fill:var(--b)}}}}.n{{stroke:var(--i);fill:var(--b);animation:no {T}s ease-out infinite}}")
for i,l in enumerate(pt):
    for X,Y in l:b+=f'<circle class="n" cx="{X}" cy="{Y}" r="6" style="animation-delay:{i*.85-T:.2f}s"/>'
save("ai",w,h,css,b+cap("inclusive ai · building zeyada"),"AI: signals moving through a small neural network. Building Zeyada, inclusive AI","")
