import json, re, sys
ads=json.load(open(sys.argv[1]))
def num_price(p):
    m=re.search(r'([\d.]+)\s*€',p); return int(m.group(1).replace('.','')) if m else None
res=[]
for a in ads:
    T=(a['title']+' '+a['desc']); t=T.lower()
    if re.search(r'macbook|imac|chromebook|ipad|tablet\b|defekt|bastler|ersatzteil|\bsuche\b|tausch gegen|mainboard|display kaputt|ohne festplatte|ohne ssd|ohne ram|nur gehäuse|ladekabel$',t): continue
    if re.search(r'celeron|pentium|atom|athlon|\bn100\b|\bn4020|\bn5000|amd a\d|e-?350',t): continue
    ram=[int(x) for x in re.findall(r'(\d{1,2})\s*gb\s*(?:ddr\d\w*\s*)?(?:ram|arbeitsspeicher|ddr)',t)]
    ram+= [int(x) for x in re.findall(r'(?:ram|arbeitsspeicher)\s*[:\-]?\s*(\d{1,2})\s*gb',t)]
    ram=max([r for r in ram if r in (4,6,8,12,16,20,24,32,40,64)],default=None)
    cpu=None; gen=None; score=0
    m=re.search(r'\bi([3579])[\s\-]*(\d{4,5})([a-z]{0,2}\d?)\b',t)
    if m:
        fam,mod,suf=m.groups(); cpu=f'i{fam}-{mod}{suf.upper()}'
        gen=int(mod[:2]) if (len(mod)==5 or mod[0]=='1') else int(mod[0])
    else:
        m=re.search(r'(\d{1,2})\.?\s*gen(?:eration)?',t)
        if m and re.search(r'\bi[57]\b|core',t): gen=int(m.group(1)); cpu=f'Intel {gen}. Gen'
    rz=re.search(r'ryzen\s*([3579])\s*(?:pro\s*)?(\d{4})([a-z]{0,2})',t)
    if rz:
        fam,mod,suf=rz.groups(); cpu=f'Ryzen {fam} {mod}{suf.upper()}'; gen=('R',int(mod[0]))
    elif 'ryzen' in t and not cpu: cpu='Ryzen ?'; gen=('R',0)
    m2=re.search(r'core\s*ultra\s*([579])',t) or re.search(r'\bm[13]\b',t) and None
    if re.search(r'core\s*ultra',t): cpu='Core Ultra'; gen=99
    # CPU tier
    tier=0
    if isinstance(gen,int):
        if cpu and cpu.startswith('i3'): tier = 1 if gen>=11 else 0
        elif gen>=11: tier=3
        elif gen>=10: tier=2
        elif gen>=8: tier=2 if (cpu or '').endswith(('H','HQ','HK')) or True else 1
        else: tier=0
        if gen>=8 and gen<10 and not (cpu or '').startswith('i3'): tier=2
    elif isinstance(gen,tuple):
        g=gen[1]; tier= 3 if g>=5 else 2 if g==4 else 1 if g in (2,3) else 1
    gpu=re.search(r'(gtx\s*\d{3,4}\w*|rtx\s*\d{3,4}\w*|mx\s*\d{3}|radeon\s*rx\s*\d+\w*|quadro\s*\w+)',t)
    gpu=gpu.group(1).upper() if gpu else ''
    ssd=re.search(r'(\d{3,4})\s*gb\s*(?:m\.?2\s*|nvme\s*|pcie\s*)*ssd|(\d)\s*tb\s*(?:m\.?2\s*|nvme\s*)*ssd|ssd\s*[:\-]?\s*(\d{3,4})\s*gb|ssd\s*[:\-]?\s*(\d)\s*tb',t)
    ssdgb=None
    if ssd:
        g=[x for x in ssd.groups() if x]; v=int(g[0]); ssdgb=v*1000 if v<10 else v
    p=num_price(a['price'])
    a.update(cpu=cpu,tier=tier,ram=ram,gpu=gpu,ssd=ssdgb,p=p,vb='VB' in a['price'])
    res.append(a)
json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(res), Counter((r['tier'],r['ram']) for r in res).most_common(30))
