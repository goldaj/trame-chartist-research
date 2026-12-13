from hashlib import sha256
from pathlib import Path
import math,json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.binance_full import MONTHS,load_month
H=3600
END=1640995200

def compare(x,y):
    # diagonal and off-diagonal cells at radius one.
    def band(swap):
        d=g=h=prev=0; out=[]
        e=lambda i,j:int(bool(x[i]) and x[i]==y[j])
        for i in range(len(x)):
            j=i-1
            g1=max(d,g+(e(i,j) if j>=0 else 0))
            h1=max(d,h+(e(j,i) if j>=0 else 0))
            exch=prev+2 if swap and j>=0 and e(i,j) and e(j,i) else 0
            d,g,h,prev=max(g1,h1,d+e(i,i),exch),g1,h1,d
            out.append(d)
        return out
    gaps=[a-b for a,b in zip(band(True),band(False))]
    k=next((i for i,v in enumerate(gaps) if v),None)
    sync=next((i+1 for i,(a,b) in enumerate(zip(x,y)) if a*b<0),0)
    return (0 if k is None else k+1,sync,bool(k is not None and k+1<len(gaps) and not gaps[k+1]))
def main():
    assert compare((1,-1),(-1,1))[:2]==(2,1) and compare((1,-1),(1,-1))[:2]==(0,0)
    r=Path('daily39/private_predictions.npz')
    assert sha256(r.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(r,allow_pickle=False) as g:t,y,c,p=(g[n] for n in ('t','y','additive','prior'))
    assert t.max()<END and np.all(t%(24*H)==0)
    pins=json.loads(Path("exotic629/a/metrics.json").read_text())["binance_sources"]
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1);bh=dict(zip(ht,hx[:,3]));bb={}
    for month in MONTHS:
        if not month.startswith(("2020","2021")):continue
        info,v=load_month(Path("crossvenue02"),month,False);assert info==pins[month]
        assert not bb.keys()&v.keys();bb.update(v)
    year=lambda d:int(np.datetime64(int(d),'s').astype('datetime64[Y]').astype(int))+1970
    book={2020:[],2021:[]}
    def signs(m,ts):
        v=[m[i] for i in ts];assert all(k>0 for k in v)
        return [int(b>a)-int(b<a) for a,b in zip(v,v[1:])]
    for i,close in enumerate(t):
        k=year(close)
        if k not in book:continue
        end=int(close)-25*H; tt=list(range(end-25*H,end+1,H))
        if not all(j in bh and j in bb for j in tt):continue
        a,b=signs(bh,tt[1:]),signs(bb,tt[1:])
        lag=signs(bb,tt[:-1])
        real,sync,drop=compare(a,b); lag_c,_,lag_drop=compare(a,lag)
        book[k].append((i,real,sync,lag_c,drop,lag_drop))
    out={}
    wrong=(c>p)!=(y==1)
    for yr,rows in book.items():
        cohort=np.array([year(v)==yr for v in t]);mask=np.array([x[0] for x in rows]);classes=np.bincount(y[cohort].astype(int))
        weight=.5/classes[y.astype(int)]
        base=float(weight[cohort&~wrong].sum())
        a={}
        for j,key in ((1,"cross"),(2,"sync"),(3,"lag")):
            s=np.array([x[j] for x in rows]);m=mask[s>0];e=0;last=0
            for k in m:
                if int(t[k])-last>=24*H:e+=1;last=int(t[k])
            a[key]=dict(closures=len(m),disjoint=e,step_hist=np.bincount(s,minlength=25).tolist(),errors=int(wrong[m].sum()),perfect=base+float(weight[m[wrong[m]]].sum()))
            if j in (1,3):a[key]["disappears_next"]=sum(bool(x[4 if j==1 else 5]) for x in rows)
        out[yr]=dict(full=int(cohort.sum()),common=len(mask),baseline=base,controls=a)
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
