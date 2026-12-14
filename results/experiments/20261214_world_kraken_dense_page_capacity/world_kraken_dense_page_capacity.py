from world_kraken_trades_posttrade_match import get,dt
from decimal import Decimal as D
import time,json

def run():
    start=int(dt('2021-05-19T12:00:00Z').timestamp())
    stop=int(dt('2022-01-01T00:00:00Z').timestamp())
    before=start*10**9-1;cursor=before;rows_all=[];meta=[];begin=time.monotonic()
    for _ in range(2):
        t=time.monotonic()
        status,j=get('Trades',dict(pair='XXBTZUSD',since=cursor,count=1000))
        r=dict(http=status,error=j.get('error',[]),roundtrip_s=round(time.monotonic()-t,3));meta.append(r)
        if status!=200 or r['error']:break
        result=j.get('result',{});rows=result.get('XXBTZUSD',[])
        if not rows:break
        if not all(start<=D(row[2])<stop for row in rows):
            r['market_date_valid']=False
            break
        c=result.get('last','')
        r.update(n=len(rows),cursor_advanced=isinstance(c,str) and c.isdigit() and int(c)>cursor,market_date_valid=True)
        if not r['cursor_advanced']:break
        rows_all.extend(rows); cursor=int(c)
        if len(meta)<2:time.sleep(max(0.,1.05-(time.monotonic()-t)))
    out=dict(pages=meta,total_s=round(time.monotonic()-begin,3),n=len(rows_all))
    if rows_all:
        unique={};valid=True
        for row in rows_all:
            k=int(row[6])
            if k in unique and unique[k]!=row:
                valid=False
            unique.setdefault(k,row)
        out['exact_overlap']=valid
        out['unique_n']=len(unique)
        if not valid:return out
        ks=list(unique)
        out['deduplicated_id_gaps']=sum(b!=a+1 for a,b in zip(ks,ks[1:]))
        ts=[D(r[2]) for r in rows_all]
        ids=[int(r[6]) for r in rows_all if len(r)>6 and r[6] is not None]
        out.update(side_present=sum(r[3] in ('b','s') for r in rows_all),
                   seconds_covered=float(max(ts)-start),time_backwards=sum(a>b for a,b in zip(ts,ts[1:])),
                   ids_present=len(ids),ids_duplicates=len(ids)-len(set(ids)),
                   ids_nonconsecutive=sum(b!=a+1 for a,b in zip(ids,ids[1:])) if len(ids)==len(rows_all) else None)
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
