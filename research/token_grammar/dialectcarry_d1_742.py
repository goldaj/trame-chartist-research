"""D1-742: previous day selects the stopping relation."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="eb8f80227c1db5a8a4c4ed5761746a322dde480f"
def route(s,move):
    civil=np.sign(s.sum(1)); net=np.sign(np.round((s*move).sum(1),12))
    return np.where(civil*net>0,-1,1)


def pack(s,w,mode):
    n,d=s.shape
    x=s.cumsum(1)/np.arange(1,d+1)
    g=np.round((s*w).cumsum(1),12)
    den=w.cumsum(1)
    v=np.divide(g,den,out=np.zeros_like(g),where=den>0)
    out=np.zeros((n,5))
    links=(np.sign(x)*np.sign(v))==mode[:,None]
    for k in range(4,d):
        hit=(out[:,0]==0)&links[:,k]&links[:,k-1]
        out[hit]=np.c_[np.ones(n),np.full(n,(k+1)/24),mode,x[:,k],v[:,k]][hit]
    return out


def check():
    s=np.array([[1,1,1,-1,1]])
    p=np.array([[1.,1.,1.,.1,1.]])
    on=np.ones(1)
    f=pack(s,p,on)
    assert f[0,1]==5/24 and not pack(s,p,-on)[0,0]
    np.testing.assert_array_equal(f,pack(np.c_[s,[-1]],np.c_[p,[20]],on))
    assert route(s,p)[0]==-1


def daily_fields(ht,hx,mt,mx,end):
    w=end[:,None]-tr.H1*np.arange(24,-1,-1)
    j=np.minimum(np.searchsorted(ht,w),len(ht)-1)
    i=np.minimum(np.searchsorted(mt,w),len(mt)-1)
    h=np.log(hx[j,3]);m=np.log(mx[i,3])
    sign=lambda a:np.sign(np.round(a,12))
    hsign=sign(np.diff(h,axis=1));msign=sign(np.diff(m,axis=1))
    nv=np.r_[0,np.cumsum(mx[:,4]>0,dtype=np.int32)]
    pref=np.r_[0,np.cumsum(abs(np.diff(np.log(mx[:,3]))))]
    travel=np.diff(pref[i],axis=1)
    ok=(ht[j]==w).all(1)&(mt[i]==w).all(1)&(np.diff(i,axis=1)==60).all(1)&(np.diff(nv[i[:,::6]+1],axis=1)>0).all(1)
    agree=(hsign==msign).all(1)
    return hsign,abs(np.diff(h,axis=1)),travel,np.log(hx[j[:,1:],1]/hx[j[:,1:],2]),ok&agree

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
    s,a,b,proxy,ok=daily_fields(ht,hx,mt,mx,end)
    sp,ap,prev,_proxy,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    sw,aw,_week,_q,ow=daily_fields(ht,hx,mt,mx,end-7*tr.DAY)
    good=oo&ok&op&ow
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mode=route(sp,ap)
    mat=dict(full=pack(s,b,mode),native=pack(s,a,mode),shifted=pack(s,b,route(sw,aw)),
             agree=pack(s,b,np.ones(len(s))),disagree=pack(s,b,-np.ones(len(s))))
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
      coverage=int(adj.sum()),counts=counts,mean_close_hours=age,
      agree_selected=int((mode[ii[adj]]==1).sum()),shift_disagreement=int((mode[ii[adj]]!=route(sw,aw)[ii[adj]]).sum()),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
