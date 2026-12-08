import subprocess, json, sys, concurrent.futures as cf
qs=[l.strip().split("|",1) for l in open("queries.txt") if "|" in l]
def run(cq):
    c,q=cq
    try:
        o=subprocess.run(["yt-dlp","--flat-playlist","-J",f"ytsearch7:{q}"],capture_output=True,text=True,timeout=90).stdout
        d=json.loads(o)
        return [dict(cat=c,q=q,id=e["id"],title=e.get("title"),ch=e.get("channel") or e.get("uploader"),dur=e.get("duration"),views=e.get("view_count")) for e in d.get("entries",[]) if e and e.get("id")]
    except Exception as ex:
        return [dict(cat=c,q=q,err=str(ex)[:80])]
out=[]
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(run,qs): out+=r
json.dump(out,open("cand.json","w"),ensure_ascii=False,indent=0)
print(len(out), sum(1 for x in out if "err" in x))
