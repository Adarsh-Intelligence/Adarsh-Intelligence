import json,re,datetime as dt,urllib.request,html,pathlib
USER='Adarsh-Intelligence'; A=pathlib.Path(__file__).resolve().parent.parent/'assets'
TH={'dark':dict(bg='#0d1117',fg='#f0f6fc',mute='#8b949e',empty='#1c1418',acc='#ff4d4f',lv=['#3d0a10','#6e0f1a','#a4161a','#e5383b','#ff7b72'],gold='#f2b84b'),
    'light':dict(bg='#ffffff',fg='#1f2328',mute='#59636e',empty='#f3eaea',acc='#c1121f',lv=['#3d0a10','#780000','#c1121f','#ef6f6c','#f8c4c2'],gold='#9a6700')}
F={'A':'01110 10001 10001 11111 10001 10001 10001','D':'11110 10001 10001 10001 10001 10001 11110','R':'11110 10001 10001 11110 10100 10010 10001','S':'01111 10000 10000 01110 00001 00001 11110','H':'10001 10001 10001 11111 10001 10001 10001','W':'10001 10001 10001 10101 10101 11011 10001','I':'11111 00100 00100 00100 00100 00100 11111','V':'10001 10001 10001 10001 10001 01010 00100','E':'11111 10000 10000 11110 10000 10000 11111'}
def sq(x,y,s,f,cls=''): return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="1.5" fill="{f}"{cls}/>'
def tx(x,y,s,size,fill,w=400,a='start'): return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{a}">{html.escape(str(s))}</text>'
def save(name,theme,w,h,body):
    css=('text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}'
      '.p{animation:i .7s cubic-bezier(.2,.8,.2,1) both}@keyframes i{from{opacity:0;transform:translateY(-16px)}}'
      '.w{animation:w 3s ease-in-out infinite}@keyframes w{50%{opacity:.45}}'
      '.pulse{animation:u 1.6s ease-out infinite;transform-box:fill-box;transform-origin:center}@keyframes u{from{opacity:.9}to{opacity:0;transform:scale(2.6)}}'
      '.sx{animation:x 5s linear infinite}@keyframes x{from{transform:translateX(-80px)}to{transform:translateX(900px)}}'
      '.sy{animation:y 3.5s ease-in-out infinite alternate}@keyframes y{to{transform:translateY(296px)}}'
      '.t{opacity:0;animation:t 12s infinite}@keyframes t{2%,31%{opacity:1}34%,100%{opacity:0}}'
      '.dash{stroke-dasharray:90 310;animation:o 4s linear infinite}@keyframes o{to{stroke-dashoffset:-400}}'
      '.mq{animation:m 24s linear infinite}@keyframes m{to{transform:translateX(-1500px)}}'
      +''.join(f'.d{i}{{animation-delay:{i*.06:.2f}s}}' for i in range(40)))
    (A/f'{name}-{theme}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>{css}</style><rect width="{w}" height="{h}" rx="12" fill="{TH[theme]["bg"]}"/>{body}</svg>')
def title(t,name,cmd): return sq(24,22,11,t['acc'])+tx(44,33,name,17,t['fg'],700)+tx(56+len(name)*11,33,cmd,13,t['mute'])
def cl(i): return f' class="p d{min(39,i)}"'

def fetch():
    req=urllib.request.Request(f'https://github.com/users/{USER}/contributions',headers={'User-Agent':'readme-builder'})
    s=urllib.request.urlopen(req,timeout=30).read().decode()
    ids={}
    for td in re.findall(r'<td[^>]*data-date[^>]*>',s):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',td)); ids[a['id']]=[a['data-date'],int(a['data-level']),0]
    for i,n in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>\s*(\d+|No) contribution',s):
        if i in ids: ids[i][2]=0 if n=='No' else int(n)
    d=sorted(ids.values())
    if not d: raise SystemExit('No contribution data found; keeping old SVGs')
    return d

def languages():
    c={}
    for page in (1,2,3):
        req=urllib.request.Request(f'https://github.com/{USER}?tab=repositories&page={page}',headers={'User-Agent':'readme-builder'})
        for l in re.findall(r'itemprop="programmingLanguage">([^<]+)<',urllib.request.urlopen(req,timeout=30).read().decode()): c[l]=c.get(l,0)+1
    return sorted(c.items(),key=lambda x:-x[1])

def main():
    langs=languages()
    days=fetch(); P=json.loads((A/'portrait.json').read_text())
    total=sum(d[2] for d in days); active=sum(d[2]>0 for d in days)
    best=run=0
    for d in days: run=run+1 if d[2] else 0; best=max(best,run)
    cur=0
    for i,d in enumerate(reversed(days)):
        if d[2]: cur+=1
        elif i: break
    months={}
    for d in days: months[d[0][:7]]=months.get(d[0][:7],0)+d[2]
    months=sorted(months.items())[-12:]
    for n,t in TH.items():
        lv=t['lv']
        # hero
        b=''.join(sq(30+x*5,30+y*5,4.3,lv[v],cl((x+y)//3)) for x,y,v in P)
        for row,(word,y0) in enumerate((('ADARSH',52),('DWIVEDI',150))):
            for k,ch in enumerate(word):
                for r,line in enumerate(F[ch].split()):
                    for c,bit in enumerate(line):
                        if bit=='1': b+=f'<g class="w" style="animation-delay:{(k*5+c)*.07+row*.4:.2f}s">'+sq(360+k*68+c*11,y0+r*11,9.5,t['acc'],cl(k*3+c))+'</g>'
        b+=tx(360,262,'AI/ML developer · full-stack · DSA',17,t['fg'],700)
        for i,line in enumerate(('> Building intelligence, one model at a time_','> Training a Mini LLM from scratch_','> Shipping RAG, vision & full-stack apps_')):
            b+=f'<g class="t" style="animation-delay:{i*4}s">'+tx(360,290,line,14,t['mute'])+'</g>'
        b+=f'<rect class="sy" x="30" y="30" width="300" height="3" fill="{t["gold"]}" opacity=".55"/>'
        b+=tx(360,316,'B.Tech CSE (AI & ML) · Bhilai, India',14,t['gold'])
        save('hero',n,860,350,b)
        # about
        log=[('HEAD -> main','still training... learning Transformers & advanced DSA','now'),('','selected as Campus Lead, OSCG \'26','Sep 2026'),('','built a fraud detection system','Sep 2026'),('','MERN full-stack training, 60 hrs','Aug 2026'),('','shipped GeoSR AI, Mini LLM and a RAG chatbot','May 2026'),('','built SafeMail AI, a phishing detector','Apr 2026'),('','init: B.Tech CSE (AI & ML)','Sep 2024')]
        b=title(t,'about','git log --graph')+f'<rect x="33" y="60" width="2" height="{(len(log)-1)*30}" fill="{lv[2]}"/>'
        for i,(ref,m,date) in enumerate(log):
            y=60+i*30
            b+=sq(28,y-6,12,t['acc'],cl(i*3))
            if ref: b+=f'<rect class="pulse" x="28" y="{y-6}" width="12" height="12" fill="none" stroke="{t["acc"]}" stroke-width="2"/>'
            label=f'({ref}) ' if ref else ''
            b+=f'<text x="56" y="{y+5}" font-size="13" fill="{t["fg"]}"><tspan fill="{t["acc"]}">{html.escape(label)}</tspan>{html.escape(m)}</text>'+tx(836,y+5,date,12,t['mute'],a='end')
        save('about',n,860,265,b)
        # stats
        b=title(t,'stats','contributions, last 12 months')
        top=max(v for _,v in months) or 1
        for i,(m,v) in enumerate(months):
            x=40+i*48; k=max(1 if v else 0,round(v/top*9))
            for j in range(9):
                for c in range(2): b+=sq(x+c*13,180-j*13,11,lv[3] if j<k else t['empty'],cl(i+j) if j<k else '')
            b+=tx(x+12,210,dt.date.fromisoformat(m+'-01').strftime('%b'),11,t['mute'],a='middle')+tx(x+12,224,v,11,t['fg'],700,'middle')
        for i,(v,l) in enumerate(((total,'contributions'),(active,'active days'))):
            b+=tx(730,100+i*70,v,30,t['acc'],700,'middle')+tx(730,120+i*70,l,12,t['mute'],a='middle')
        save('stats',n,860,240,b)
        # streak
        b=title(t,'streak','every square is a day')
        first=dt.date.fromisoformat(days[0][0]); off=(first.weekday()+1)%7
        ramp=[t['empty']]+([lv[1],lv[2],lv[3],lv[4]] if n=='dark' else [lv[4],lv[3],lv[2],lv[1]])
        for i,d in enumerate(days):
            c,r=divmod(i+off,7); b+=sq(35+c*15,55+r*15,12,ramp[d[1]],cl(c*2//3))
        b+=f'<rect class="sx" x="0" y="53" width="36" height="107" fill="{t["acc"]}" opacity=".18"/>'
        b+=tx(35,190,f'current streak: {cur} days',13,t['fg'],700)+tx(280,190,f'longest (past year): {best} days',13,t['fg'],700)+tx(825,190,'updated '+dt.date.today().strftime('%d %b %Y'),12,t['mute'],a='end')
        save('streak',n,860,210,b)
        # projects
        for key,name,l1,l2,tag in (('nexusai','NexusAI','Turn scattered knowledge into','an intelligent AI system.','Python'),('geosr','GeoSR AI','Satellite image super-resolution','for Smart India Hackathon 2026.','SwinIR · FastAPI · Next.js'),('minillm','Mini LLM From Scratch','Character-level transformer language','model: attention to generation.','PyTorch'),('agentshield','AgentShield AI','Testing, security and evaluation','platform for AI agents.','FastAPI · Docker'),('safemail','SafeMail AI','Phishing email detector with','real-time predictions.','TF-IDF · scikit-learn'),('neuroscan','NeuroScan AI','Brain tumor MRI image','classification with deep learning.','Computer Vision')):
            b=''.join(sq(20+i*12,18,9,lv[i%5],cl(i*2)) for i in range(8))+tx(20,58,name,17,t['acc'],700)+tx(20,84,l1,12.5,t['fg'])+tx(20,102,l2,12.5,t['fg'])+sq(20,121,9,t['acc'])+tx(36,130,tag,12,t['mute'])
            b+=f'<rect class="dash" x="1" y="1" width="418" height="146" rx="12" fill="none" stroke="{t["acc"]}" stroke-width="2" pathLength="400"/>'
            save(key,n,420,148,b)
        words='Python PyTorch TensorFlow scikit-learn FastAPI Next.js React Node.js MongoDB MySQL Java Docker'.split()
        b=''
        for o in (0,1500):
            for i,w in enumerate(words): b+=sq(o+i*125+10,23,10,lv[2+i%3])+tx(o+i*125+28,33,w,14,t['fg'],700)
        save('ticker',n,860,56,f'<g class="mq">{b}</g>')
        if langs:
            tot=sum(v for _,v in langs); b=title(t,'languages','share of public repos'); x=24
            for i,(k,v) in enumerate(langs[:5]):
                wd=v/tot*812; c=(lv[4],lv[3],lv[2],lv[1],t['gold'])[i]
                b+=f'<rect{cl(i*5)} x="{x:.1f}" y="55" width="{max(wd-3,2):.1f}" height="16" rx="3" fill="{c}"/>'+sq(24+i*165,91,10,c)+tx(40+i*165,100,f'{k[:16]} {v*100/tot:.0f}%',12,t['fg']); x+=wd
            save('languages',n,860,120,b)
        # push
        b=tx(24,32,'$ git push origin main',14,t['fg'],700)+tx(24,54,'Writing objects: 100%, done. Thanks for visiting!',12,t['mute'])+''.join(sq(24+i*14.5,66,11,lv[1+i*4//56],cl(i*2//3)) for i in range(56))
        save('push',n,860,92,b)
main()
