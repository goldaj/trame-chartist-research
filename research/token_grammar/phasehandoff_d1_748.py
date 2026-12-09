"""D1-748: cut when the minute phases swap agreement."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="fc7ebfe22547c34865229e23c89ea83859444b9e"
def pack(s,a,b,first=False):
    x=np.sign(a)*s;y=np.sign(b)*s
    leader=np.where((x==1)&(y==-1),1,np.where((x==-1)&(y==1),-1,0))
    n,w=s.shape;out=np.zeros((n,5))
    for k in range(w):
        live=(out[:,0]==0)&(leader[:,k]!=0)
        if not first:
            if k==0:continue
            live&=leader[:,k]*leader[:,k-1]==-1
        out[live]=np.c_[np.ones(n),np.full(n,(k+1)/24),leader[:,k],s[:,k],abs(a[:,k]-b[:,k])/2][live]
    return out


def check():
    s=np.array([[1,1]]);a=np.array([[1,-1]]);b=-a
    z=pack(s,a,b)
    assert z[0,1]==2/24 and z[0,2]==-1
    assert pack(s,a,b,True)[0,1]==1/24
    np.testing.assert_array_equal(z,pack(np.c_[s,[1]],np.c_[a,[1]],np.c_[b,[-1]]))
    assert not pack(np.array([[1,0,1]]),np.array([[1,1,-1]]),np.array([[-1,-1,1]]))[0,0]


def daily_fields(ht,hx,mt,mx,end):
    w=end[:,None]-tr.H1*np.arange(24,-1,-1)
    j=np.minimum(np.searchsorted(ht,w),len(ht)-1)
    i=np.minimum(np.searchsorted(mt,w),len(mt)-1)
    h=np.log(hx[j,3]);m=np.log(mx[i,3])
    sign=lambda a:np.sign(np.round(a,12))
    hsign=sign(np.diff(h,axis=1));msign=sign(np.diff(m,axis=1))
    nv=np.r_[0,np.cumsum(mx[:,4]>0,dtype=np.int32)]
    d=np.r_[0,sign(np.diff(np.log(mx[:,3])))]
    parity=(mt//60)%2==0
    pref=np.r_[0,np.cumsum(d)]
    pe=np.r_[0,np.cumsum(d*parity)]
    po=np.r_[0,np.cumsum(d*~parity)]
    mids=np.minimum(i[:,:-1]+30,len(mt)-1)
    ok=(ht[j]==w).all(1)&(mt[i]==w).all(1)&(np.diff(i,axis=1)==60).all(1)&(np.diff(nv[i[:,::6]+1],axis=1)>0).all(1)
    agree=(hsign==msign).all(1)
    return hsign,np.diff(pe[i+1],axis=1)/30,np.diff(po[i+1],axis=1)/30, (pref[mids+1]-pref[i[:,:-1]+1])/30, (pref[i[:,1:]+1]-pref[mids+1])/30,ok&agree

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
    s,a,b,lo,hi,ok=daily_fields(ht,hx,mt,mx,end)
    _s,_a,prev,_lo,_hi,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    good=oo&ok&op
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=dict(full=pack(s,a,b),halves=pack(s,lo,hi),shifted=pack(s,a,prev),first=pack(s,a,b,True))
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
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
