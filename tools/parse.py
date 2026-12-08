import re, json, sys, glob, html
out={}
for f in sorted(glob.glob(sys.argv[1]+'/p*.html')):
    s=open(f,encoding='utf-8').read()
    for a in s.split('<article ')[1:]:
        m=re.search(r'data-adid="(\d+)" data-href="([^"]+)"',a)
        if not m: continue
        aid,href=m.groups()
        ld=re.search(r'<script type="application/ld\+json">(.*?)</script>',a,re.S)
        desc=title=''
        if ld:
            try:
                j=json.loads(ld.group(1)); desc=j.get('description',''); title=j.get('title','')
            except Exception: pass
        t=re.sub(r'<svg.*?</svg>','',a,flags=re.S); t=re.sub(r'<script.*?</script>','',t,flags=re.S)
        parts=[html.unescape(x.strip()) for x in re.sub(r'<[^>]+>','|',t).split('|') if x.strip()]
        loc=next((p for p in parts if re.match(r'^\d{5} ',p)),'')
        dist=next((p for p in parts if re.match(r'^\(\d+ km\)$',p)),'')
        price=next((p for p in parts if '€' in p or p in ('VB','Zu verschenken')),'')
        out[aid]=dict(id=aid,url='https://www.kleinanzeigen.de'+href,title=title,loc=loc,dist=dist,price=price,
                      ship='Versand möglich' in parts, pro='PRO' in parts, desc=desc)
print(len(out),file=sys.stderr)
json.dump(list(out.values()),open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
