import csv, hashlib, io, json
from datetime import date,timedelta
from urllib.parse import urlencode
from urllib.request import urlopen
from urllib.error import HTTPError,URLError
ORIGINS=["2019-05-01","2020-03-16","2021-09-27"]
def download(series,obs,offset):
    vintage=(date.fromisoformat(obs)+timedelta(days=offset)).isoformat()
    query=urlencode({"id":series,"cosd":obs,"coed":obs,"vintage_date":vintage})
    with urlopen("https://alfred.stlouisfed.org/graph/alfredgraph.csv?"+query,timeout=3) as r:
        raw=r.read(8193)
    if len(raw)>8192: raise ValueError("unbounded response")
    reader=csv.reader(io.StringIO(raw.decode("utf-8-sig")));header=next(reader)
    if len(header)!=2 or header[1]!=series+"_"+vintage.replace("-",""): raise ValueError("wrong vintage header")
    rows=list(reader)
    if any(len(x)!=2 or x[0]!=obs for x in rows): raise ValueError("out of requested date")
    valid=[float(x[1]) for x in rows if x[1] not in ("",".")]
    if len(valid)>1: raise ValueError("duplicate observation")
    return valid[0] if valid else None,hashlib.sha256(raw).hexdigest()
def run():
    out=[]
    try:
        for obs in ORIGINS:
            for series in ("GVZCLS","VIXCLS"):
                seen=[]
                for off in (0,1,2):
                    value,sha=download(series,obs,off);seen.append(value)
                    out.append(dict(observation=obs,series=series,offset_days=off,present=value is not None,changed_since_previous=off>0 and value is not None and seen[-2] is not None and value!=seen[-2],sha256=sha))
    except HTTPError as e:
        return {"outcome":"blocked","http_status":e.code,"successful_requests":len(out)}
    except (URLError,ValueError,TimeoutError,StopIteration) as e:
        return {"outcome":"unverified","type":type(e).__name__,"successful_requests":len(out)}
    return {"outcome":"sampled","checks":out}
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
