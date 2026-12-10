"""D1-877 daily transfer of duel regret grammar."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.duelregret_h1_965 import duel,check
from research.trame_parallel.valid_midnight_marker import check_midnight

def desc(events,j,n):
    return [len(events)/n,events[0][0]/n if events else 0.,events[-1][1] if events else 0.,(n-j)/n]

def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:4]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
    o,h,l,c=np.log(np.where(np.isfinite(p)&(p>0),p,1.0)).transpose(2,0,1)
    body=c-o;s=np.sign(body).astype(int);m=1+(np.abs(body)>=.0018).astype(int)+(np.abs(body)>=.0045)
    mats={k:np.zeros((len(end),10)) for k in ("front","simple","quarters","flat")}
    active=np.zeros(len(end),bool)
    for i in np.flatnonzero(ok):
        sign=tuple(map(int,s[i])); weight=tuple(map(int,m[i]))
        ev,z,j=duel(sign,weight);fv,r,k=duel(sign,(1,)*24)
        basic=(1.,s[i].mean(),np.count_nonzero(s[i])/24.,m[i].mean()/3.,z/72.,r/24.)
        q=[]
        for a in range(0,24,6):
            w,_,b=duel(sign[a:a+6],weight[a:a+6])
            q.append(desc(w,b,6))
        mats["front"][i]=(*basic,*desc(ev,j,24))
        mats["quarters"][i]=(*basic,*np.mean(q,axis=0))
        mats["flat"][i]=(*basic,*desc(fv,k,24))
        mats["simple"][i]=(*basic,0.,0.,0.,0.)
        active[i]=bool(ev)
    return mats,ok,active

def run(out):
    check();check_midnight(1577836800)
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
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
    pack=dict(switch_days=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
