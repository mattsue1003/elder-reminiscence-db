import json,re,subprocess,concurrent.futures as cf
d=json.load(open('cand.json')); idx=[int(x) for x in open('picks.txt').read().split()]
def chk(i):
    x=d[i]
    try:
        h=subprocess.run(["curl","-sL","-m","25","-A","Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126 Safari/537.36","-e","https://mattsue1003.github.io/","https://www.youtube.com/embed/"+x['id']],capture_output=True,text=True).stdout
        m=re.search(r'previewPlayabilityStatus\\?":\{\\?"status\\?":\\?"([A-Z_]+)',h)
        st=m.group(1) if m else ('NA%d'%len(h))
    except Exception as e: st='ERR'
    return i,st
res={}
with cf.ThreadPoolExecutor(8) as ex:
    for i,st in ex.map(chk,idx): res[i]=st
json.dump(res,open('embed.json','w'))
from collections import Counter; print(Counter(res.values()))
print([ (i,d[i]['title'][:14],(d[i]['ch'] or '')[:8],s) for i,s in res.items() if s!='OK'][:40])
