import re,sys,html,glob,os
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    title=re.search(r'id="viewad-title"[^>]*>(.*?)</h1>',s,re.S)
    price=re.search(r'id="viewad-price"[^>]*>(.*?)</h2>',s,re.S)
    loc=re.search(r'id="viewad-locality"[^>]*>(.*?)</span>',s,re.S)
    date=re.search(r'id="viewad-extra-info"(.*?)</div>',s,re.S)
    desc=re.search(r'id="viewad-description-text"[^>]*>(.*?)</p>',s,re.S)
    clean=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub(r'<br\s*/?>',' / ',re.sub(r'<(?!br)[^>]+>',' ',x)))).strip() if x else ''
    d=clean(date.group(1)) if date else ''
    print('=== ',os.path.basename(f)[:-5],'|',clean(title.group(1)) if title else '','|',clean(price.group(1)) if price else '','|',clean(loc.group(1)) if loc else '','|',d[:40])
    print(clean(desc.group(1))[:1500] if desc else '(no desc)')
