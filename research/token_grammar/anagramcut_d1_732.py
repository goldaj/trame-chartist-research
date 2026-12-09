"""D1-732: first observed adjacent anagram."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="bef5ec610783cdbadbe39ae0deee0cb8f06eb470"
def pack(symbol, mode="strict"):
    n,w=symbol.shape
    out=np.zeros((n,5))
    for k in range(6,w+1):
        for width in range(3,min(6,k//2)+1):
            if mode=="fixed" and (k!=12 or width!=3): continue
            l=symbol[:,k-2*width:k-width]; r=symbol[:,k-width:k]
            bag=np.all(np.sort(l,axis=1)==np.sort(r,axis=1),axis=1)
            varied=np.any(l!=l[:,[0]],axis=1)
            other=np.any(l!=r,axis=1)
            valid=np.ones(n,bool) if mode=="fixed" else bag&varied&(other if mode=="strict" else True)
            use=(out[:,0]==0)&valid
            out[use]=np.c_[np.ones(n),np.full(n,k/24),np.full(n,width/6),
                (l[:,1:]!=l[:,:-1]).mean(1)-(r[:,1:]!=r[:,:-1]).mean(1),r[:,-1]][use]
    return out


def check():
    a=np.array([[1,1,-1,1,-1,1]])
    b=np.array([[1,1,-1,1,1,-1]])
    assert pack(a)[0,1]==.25 and not pack(b)[0,0] and pack(b,"any")[0,0]
    np.testing.assert_array_equal(pack(a),pack(np.c_[a,np.zeros((1,18))]))


def daily_fields(ht,hx,mt,mx,end):
    w=end[:,None]-tr.H1*np.arange(24,-1,-1)
    j=np.minimum(np.searchsorted(ht,w),len(ht)-1)
    i=np.minimum(np.searchsorted(mt,w),len(mt)-1)
    h=np.log(hx[j,3]);m=np.log(mx[i,3])
    sign=lambda a:np.sign(np.round(a,12))
    hsign=sign(np.diff(h,axis=1));msign=sign(np.diff(m,axis=1))
    nv=np.r_[0,np.cumsum(mx[:,4]>0,dtype=np.int32)]
    pref=np.r_[0,np.cumsum(sign(np.diff(np.log(mx[:,3]))),dtype=float)]
    vote=np.sign(np.diff(pref[i],axis=1))
    ok=(ht[j]==w).all(1)&(mt[i]==w).all(1)&(np.diff(i,axis=1)==60).all(1)&(np.diff(nv[i[:,::6]+1],axis=1)>0).all(1)
    agree=(hsign==msign).all(1)
    return hsign,abs(np.diff(h,axis=1)),vote,ok&agree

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
    s,a,b,ok=daily_fields(ht,hx,mt,mx,end)
    _s,_a,prev,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    good=oo&ok&op
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=dict(full=pack(b),one=pack(s),shifted=pack(prev),fixed=pack(b,"fixed"),bag=pack(b,"any"))
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(24*np.mean(qx[sel,1][closed]))
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            pp[k]=q.copy();pp[k][adj]=np.clip(q[adj]+.5*fit(qx,yy,train,sel),0,1)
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
