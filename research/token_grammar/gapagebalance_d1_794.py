"""D1-794: match gap-clause lengths and clock bins across eras."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="63672466e19c370f47a42084a7a6c587836c23e5"
from research.token_grammar.gaprepay_d1_793 import forms,check as check_gap


def match(group,early,late):
    a=np.zeros(len(group),bool);b=a.copy();rows=[]
    for z in range(9):
        x=np.flatnonzero(early&(group==z));y=np.flatnonzero(late&(group==z))
        c=min(len(x),len(y));rows.append((len(x),len(y),c))
        if not c:continue
        pos=np.linspace(0,len(x)-1,c,dtype=int);a[x[pos]]=True
        pos=np.linspace(0,len(y)-1,c,dtype=int);b[y[pos]]=True
    return a,b,rows


def check():
    check_gap()
    g=np.array([0,2,3,3,0,1,1,3]);old=np.arange(8)<4
    a,b,_=match(g,old,~old)
    assert a.sum()==b.sum()==2;np.testing.assert_equal(g[a],g[b])
    x=np.arange(8.)[:,None];y=np.arange(8)%3==0
    z=fit(x,y,a,np.arange(8))
    y[~a]=~y[~a]
    np.testing.assert_equal(z,fit(x,y,a,np.arange(8)))


def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    a,v=forms(mt,mx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()}
    x=a["full"];closed=x[:,0]>0;c=adj&closed[ii];sel=ii[c]
    span=np.rint(360*x[:,2]).astype(int)
    hour=np.rint(360*x[:,1]).astype(int)
    group=np.minimum((np.maximum(hour,1)-1)//120,2)*3+np.where(span<=2,0,np.where(span<=4,1,2))
    age1=(rich&~short)&closed;age2=short&closed
    old_match,new_match,rows=match(group,age1,age2)
    arms=dict(old=old_match,new=new_match,cross=old_match|new_match,recent=age2,long=rich&closed)
    assert old_match.sum()>=40 and old_match.sum()==new_match.sum()
    resid={k:fit(x,yy,tr0,sel) for k,tr0 in arms.items()}
    resid["avg"]=(resid["old"]+resid["new"])/2
    for name,pred in resid.items():
        pp[name]=q.copy();pp[name][c]=np.clip(q[c]+.5*pred,0,1)
    diag=dict(strata=rows,unmatched_phase=int(sum(r[2]==0 and (r[0] or r[1]) for r in rows)),
        train_counts={k:int(v.sum()) for k,v in arms.items()},monitor_counts=np.bincount(group[sel],minlength=9).tolist())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=diag,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
