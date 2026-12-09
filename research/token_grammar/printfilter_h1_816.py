"""H1-816: adding very early trade-bearing minutes vs filled clock time."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="f8c28a22bb3cbc55c8cc4ed9a0735b782145def8"
def enc(mt,cl,active,end,cap=8*3600,n=32):
    loc=np.searchsorted(mt[active],end,side="right")-1
    i=np.maximum(loc[:,None]-np.arange(n-1,-1,-1),0)
    ix=active[i];dur=end-mt[ix[:,0]]
    ok=(loc>=n-1)&(dur<=cap)&(dur>=0)&(mt[ix[:,-1]]<=end)
    dr=np.round(np.diff(cl[ix],axis=1),12);sg=np.sign(dr)
    a=abs(dr);norm=np.maximum(a.sum(1),1e-14)
    pack=np.c_[dr.sum(1)/norm,(sg[:,1:]*sg[:,:-1]<0).mean(1),np.clip(dur/cap,0,1),a.max(1)/norm]
    return pack,ok,dur
def check():
    t=np.arange(100)*60
    a,b,u=enc(t,np.arange(100,dtype=float),np.arange(100),t[[90]],n=8)
    x,y,v=enc(t,np.arange(100,dtype=float),np.arange(0,100,2),t[[90]],n=8)
    assert b.all() and y.all() and v[0]==2*u[0]
    z=np.arange(100,dtype=float);z[-1]=-997
    np.testing.assert_array_equal(x,enc(t,z,np.arange(0,100,2),t[[90]],n=8)[0])

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1;close=np.log(mx[:,3])
    pos=np.flatnonzero(mx[:,4]>0)
    a,aa,age=enc(mt,close,pos,end)
    c,cc,ca=enc(mt,close,np.arange(len(mt)),end)
    d,dd,da=enc(mt,close,(pos+17)[pos+17<len(mt)],end)
    ok=aa&cc&dd&oo&(ca==31*60)
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2013-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()};counts={}
    assert rich.sum()>short.sum()>30000 and adj.any()
    mat=dict(full=a,civil=c,shifted=d)
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            pp[k]=q.copy();pp[k][adj]=np.clip(q[adj]+.5*fit(qx,yy,train,ii[adj]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),eligible_2012=int(rich.sum()-short.sum()),total_2012=int((ts<stamp("2013-01-01")).sum()),
      minute_age_2012=np.quantile(age[rich&~short]/60,[.1,.5,.9]).tolist(),
      minute_age_2017_2021=np.quantile(age[ii[adj]]/60,[.1,.5,.9]).tolist(),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
