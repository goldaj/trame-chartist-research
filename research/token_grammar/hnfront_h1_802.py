"""H1-802: bounded Hacker News creation clock and host aggregates, no texts published."""
from collections import Counter
from datetime import datetime,timedelta,timezone
from hashlib import sha256
import json,re,sys
from pathlib import Path
from urllib.parse import urlsplit
PROTOCOL="1c269b93e05672b4f043565d1ba5526d8ed58c1c"
PINS={
 "2018-04-02":"e9df0b85df9906d747e3754a89e275b09ce14f0dc13b8688476db056fc719e7c",
 "2021-04-05":"184c185e87625df954d527965b897204fce869a709f0181861163193d950d62d"}
def hostname(url):
    p=urlsplit(url)
    return (p.hostname or "").lower().removeprefix("www.") if p.scheme in ("https","http") else ""
def read(path,maxlen):
    b=path.read_bytes()
    assert len(b)<=maxlen
    return json.loads(b),sha256(b).hexdigest(),len(b)
def run(root,out):
    obj={};bytes_=0
    for d,expected in PINS.items():
        a,sha,n=read(root/(d+".json"),64000);bytes_+=n;assert sha==expected
        lo=datetime.fromisoformat(d).replace(tzinfo=timezone.utc);hi=lo+timedelta(days=7)
        hits=a["hits"];assert len(hits)<=50 and len({r["objectID"] for r in hits})==len(hits)
        for r in hits:
            dt=datetime.fromtimestamp(r["created_at_i"],timezone.utc)
            assert lo<=dt<hi and dt==datetime.fromisoformat(r["created_at"])
        exact=sorted((r for r in hits if re.search(r"\bbitcoin\b",r.get("title") or "",re.I)),
                     key=lambda r:(r["created_at_i"],int(r["objectID"])))
        assert len(exact)>=4
        host=Counter();u=set();absent=0;bad=0;hours=Counter()
        for r in exact:
            hours[r["created_at_i"]//3600]+=1
            url=r.get("url") or ""
            h=hostname(url)
            if h:
                host[h]+=1;u.add(url)
            elif not url:absent+=1
            else:bad+=1
        files=[];match=0;covered=0;missing=0
        for r in exact[:4]:
            f=root/("item-"+r["objectID"]+".json")
            if not f.exists():missing+=1;continue
            val,h,n=read(f,12000);bytes_+=n;files.append(h)
            if not isinstance(val,dict):continue
            covered+=1
            if val.get("id")==int(r["objectID"]) and val.get("time")==r["created_at_i"] and val.get("type")=="story":match+=1
        m=sum(host.values())
        obj[d]=dict(search_sha256=sha,official_receipt_shas=sorted(files),official_clock_matches=match,
            official_item_objects=covered,official_fetch_missing=missing,returned=len(hits),reported_count=a["nbHits"],
            reported_pages=a["nbPages"],index_count_exhaustive=a.get("exhaustiveNbHits",False),
            exact_titles=len(exact),active_hours=len(hours),max_posts_in_one_observed_hour=max(hours.values()),
            with_url=m,without_url=absent,unusable_url=bad,distinct_urls=len(u),distinct_hosts=len(host),
            max_host_share=max(host.values())/m if m else None,effective_host_count=m*m/sum(v*v for v in host.values()) if m else 0)
    assert bytes_<250000
    res=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence_bytes=bytes_,historical_first_access_proven=0,windows=obj)
    out.write_text(json.dumps(res,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
