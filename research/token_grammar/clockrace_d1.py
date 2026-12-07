"""Price and volume clocks race to close intraday clauses."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="7a0a88601559049c967377031a83c0230055f760"

def grammar(r,v,fixed=False):
    age=0; absr=net=vol=0.;last=np.zeros(6);counts=np.zeros(4,int);lens=0
    for a,b in zip(r,v):
        net+=a; absr+=abs(a); vol+=b; age+=1
        finish=age==4 if fixed else (age>=2 and (absr>=4 or vol>=4 or age==6))
        if not finish: continue
        category=(1 if absr>=4 else 0)+(2 if vol>=4 else 0)
        counts[category]+=1; lens+=age
        last=np.r_[age/6,net/max(absr,1e-14),np.eye(4)[category]]
        age=0;absr=net=vol=0.
    assert age+lens==len(r)
    return np.r_[last,age/6,min(absr/4,2),min(vol/4,2)],counts,lens

def pack(r,v,fixed=False):
    x,c,l=zip(*(grammar(a,b,fixed) for a,b in zip(r,v)))
    return np.asarray(x),np.asarray(c),np.asarray(l)

def source(t,h,o):
    end=o-2*tr.H1; wanted=end[:,None]-np.arange(21,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    ok=(t[i]==wanted).all(1); x=h[i]
    rr=np.round(np.log(x[:,:,3]/x[:,:,0]),12); vv=x[:,:,4]
    rr/=np.maximum(np.median(abs(rr[:,:6]),axis=1,keepdims=True),1e-14)
    vv=vv/np.maximum(np.median(vv[:,:6],axis=1,keepdims=True),1e-14)
    return rr[:,6:],vv[:,6:],ok

def check():
    assert grammar([2,2],[0,0])[1].tolist()==[0,1,0,0]
    assert grammar([0,0],[2,2])[1].tolist()==[0,0,1,0]
    assert grammar([2,2],[2,2])[1].tolist()==[0,0,0,1]
    assert grammar([0]*7,[0]*7)[1].tolist()==[1,0,0,0]
    assert grammar([0]*7,[0]*7)[0][6]==1/6
    t=np.arange(80)*tr.H1
    x=np.ones((80,5)); x[:,3]=np.exp(np.resize([.001,-.002,.003],80)); x[:,4]=np.resize([2,3,7],80)
    o=t[[62]]
    r,v,a=source(t,x,o); x[61:]*=2
    rr,vv,b=source(t,x,o)
    assert a.all() and b.all();np.testing.assert_equal(r,rr);np.testing.assert_equal(v,vv)
    x[:,:4]*=10;x[:,4]*=30
    rr,vv,b=source(t,x,o);np.testing.assert_equal(r,rr);np.testing.assert_allclose(v,vv)

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    r,v,ok=source(ht,hx,t-tr.DAY)
    idx=np.random.default_rng(20261207).permutation(16)
    marg=np.c_[r.sum(1)/np.maximum(abs(r).sum(1),1e-14),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4,np.clip(r[:,-1],-4,4)/4]
    x,c,l=pack(r,v); f,fc,fl=pack(r,v,True); w,wc,wl=pack(r,v[:,idx])
    obs=dict(cross=np.c_[marg,x],placebo=np.c_[marg,w],fixed=np.c_[marg,f],margins=marg)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,s in obs.items(): pred[k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      closure_types_expired_price_volume_both={k:a[adj].sum(0).tolist() for k,a in zip(("cross","fixed","placebo"),(c,fc,wc))},
      mean_closed_hours={k:float(b[adj].sum()/a[adj].sum()) for k,a,b in zip(("cross","fixed","placebo"),(c,fc,wc),(l,fl,wl))},
      open_origins=int((adj&(x[:,6]>0)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
