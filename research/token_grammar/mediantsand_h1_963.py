"""H1-963 exact mediant sandwich."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from functools import lru_cache

from fractions import Fraction

LETTER={(x,y):Fraction(x,x+y) for x in range(4) for y in range(1,5)}

def parse(word):
    events=[];gate=[];seen=set();num=den=0
    for i,(x,y) in enumerate(word,1):
        num+=x;den+=x+y
        lows=[r for r in seen if r.numerator*den<num*r.denominator]
        highs=[r for r in seen if r.numerator*den>num*r.denominator]
        def hits(a,b):
            return num*(a.denominator+b.denominator)==den*(a.numerator+b.numerator)
        if lows and highs:
            if hits(max(lows),min(highs)):events.append(i)
            if hits(min(lows),max(highs)):gate.append(i)
        seen.add(LETTER[x,y])
    return events,gate

@lru_cache(maxsize=90000)
def row(word,s):
    a,b=parse(word);z,_=parse(word[::-1])
    def feat(events):
        return len(events)/8,(events[0]/8 if events else 0.),sum(s[q-1] for q in events)/8
    u=sum(x for x,y in word);v=sum(y for x,y in word)
    basic=(1.,u/(u+v),u/24.,v/32.,sum(s)/8.)
    return dict(front=(*basic,*feat(a)),outer=(*basic,*feat(b)),reverse=(*basic,*feat(z)),simple=(*basic,0.,0.,0.)),bool(a)

def make(t,rows,end):
    n=len(end); mat={k:np.zeros((n,8)) for k in ("front","simple","reverse","outer")};ok=np.zeros(n,bool);active=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(7,-1,-1)
        ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
        ok[s]=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
        o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
        body=c-o;wick=h-l-abs(body)
        bins=lambda a:(a>=.0006).astype(int)+(a>=.0018)+(a>=.0045)
        for k,(x,y,sgn) in enumerate(zip(bins(abs(body)).tolist(),(bins(wick)+1).tolist(),np.sign(body).astype(int).tolist(),strict=True),i):
            arms,active[k]=row(tuple(zip(x,y,strict=True)),tuple(sgn))
            for key,m in mat.items():m[k]=arms[key]
    return mat,ok,active

def check():
    a=((1,3),(3,1),(2,2))
    b=(a[0],a[2],a[1])
    assert sorted(a)==sorted(b) and parse(a)[0]==[3] and parse(b)[0]==[]
    for x in LETTER:
        assert [j for j in parse(a+(x,))[0] if j<=3]==[3]

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
