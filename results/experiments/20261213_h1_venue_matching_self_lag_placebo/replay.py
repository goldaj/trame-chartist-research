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
    r=Path('exotic54/private_predictions.npz')
    assert sha256(r.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(r,allow_pickle=False) as g:t=g['t']
    assert t.max()<END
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
        end=int(close)-2*H; tt=list(range(end-8*H,end+1,H))
        if not all(j in bh and j in bb for j in tt):continue
        a8,b8=signs(bh,tt),signs(bb,tt)
        a,b=a8[1:],b8[1:]
        actual=compare(a,b8[:-1])[0]
        self_a=compare(a,a8[:-1])[0]
        self_b=compare(b,b8[:-1])[0]
        sync=compare(a,b)[0]
        ident=a8==b8
        if ident: assert actual==self_a==self_b and sync==0
        book[k].append((actual,self_a,self_b,sync,ident))
    out={}
    for yr,rs in book.items():
        out[yr]=dict(n=len(rs),equal_rails=sum(e for a,b,c,d,e in rs),
            inter_lag=sum(a>0 for a,b,c,d,e in rs),local_bitstamp=sum(b>0 for a,b,c,d,e in rs),local_binance=sum(c>0 for a,b,c,d,e in rs),
            synchronised=sum(d>0 for a,b,c,d,e in rs),inter_lag_and_same_sign_rails=sum(a>0 and e for a,b,c,d,e in rs),
            inter_on_neither_local=sum(a>0 and not b and not c for a,b,c,d,e in rs),
            inter_not_either_same_step=sum(a>0 and a!=b and a!=c for a,b,c,d,e in rs),
            binary_diff_bitstamp=sum(bool(a)!=bool(b) for a,b,c,d,e in rs),binary_diff_binance=sum(bool(a)!=bool(c) for a,b,c,d,e in rs),
            step_diff_bitstamp=sum(a!=b for a,b,c,d,e in rs),step_diff_binance=sum(a!=c for a,b,c,d,e in rs))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
