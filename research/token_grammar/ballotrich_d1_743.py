"""D1-743: rich recoverable evidence at unchanged BALLOTRESOLVE cuts."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="ce52b13c58d407ddd5abad1e5234537bf7528aef"
from research.token_grammar.ballotresolve_d1_741 import pack,check,daily_fields
def votes(t):
    return np.sign(t[:,[0,0,1],:]-t[:,[1,2,2],:])


def nw(v):
    edge=(v>0).sum(2)>=2
    back=(v<0).sum(2)>=2
    score=np.c_[edge[:,0]+edge[:,1].astype(int),back[:,0]+edge[:,2].astype(int),
                back[:,1]+back[:,2].astype(int)]
    return score, (edge|back).all(1)


def richpack(a,b,c):
    basic=pack(a,b,c)
    rows=np.flatnonzero(basic[:,0]>0)
    k=np.rint(basic[rows,1]*24).astype(int)-1
    x=np.round(np.stack((a,b,c),axis=2),12)
    z0=x[rows[:,None],k[:,None]-np.array([3,2,1])]
    z1=x[rows[:,None],k[:,None]-np.array([2,1,0])]
    u,v=votes(z0),votes(z1)
    nn,ok=nw(u); mm,vok=nw(v)
    assert (nn==1).all() and ok.all() and vok.all() and (mm.max(1)==2).all()
    np.testing.assert_array_equal(mm.argmax(1)+1,np.rint(basic[rows,2]*3).astype(int))
    den=abs(z1).sum(1,keepdims=True)
    norm=np.divide(z1,den,out=np.zeros_like(z1),where=den>0)
    rich=np.zeros((len(a),27))
    rich[rows]=np.c_[u.reshape(-1,9),v.reshape(-1,9),norm.reshape(-1,9)]
    return basic,rich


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
    s,a,b,proxy,vol,ok=daily_fields(ht,hx,mt,mx,end)
    _s,ap,prev,_proxy,pvol,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    good=oo&ok&op
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    cur,rr=richpack(a,b,vol); prior,oldrich=richpack(ap,prev,pvol)
    oldrich[cur[:,0]==0]=0
    mat=dict(full=np.c_[cur,rr],compact=cur,votes=np.c_[cur,rr[:,:18]],shifted=np.c_[cur,oldrich])
    rank={k:int(np.linalg.matrix_rank(v[rich&(v[:,0]>0)])) for k,v in mat.items()}
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(24*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            assert eligible.any() and c.any()
            pp[k]=q.copy();pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_hours=age,train_matrix_rank=rank,
      recoverable=int((cur[ii[adj],0]>0).sum()),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
