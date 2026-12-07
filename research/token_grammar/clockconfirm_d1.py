"""Require both activity clocks before closing an intraday clause."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar import clockrace_d1 as original_grammar
PROTOCOL="f2d391279e2cd4d5f372b92a8f32aa17d33e34db"

def grammar(r,v,fixed=False):
    age=0; absr=net=vol=0.;last=np.zeros(6);counts=np.zeros(4,int);lens=0
    for a,b in zip(r,v):
        net+=a; absr+=abs(a); vol+=b; age+=1
        finish=age==4 if fixed else (age>=2 and ((absr>=4 and vol>=4) or age==6))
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
    original_grammar.check()
    # Price hits at 2; volume confirms at 3. No synthetic round trip before the second hit.
    x,c,l=grammar([2,2,1],[0,2,2])
    assert c.tolist()==[0,0,0,1] and l==3
    assert original_grammar.grammar([2,2,1],[0,2,2])[2]==2
    assert grammar([2]*8,[0]*8)[1].tolist()==[0,1,0,0]
    assert grammar([2]*5,[0]*5)[0][6]==5/6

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
    x,c,l=pack(r,v); f,fc,fl=pack(r,v,True); w,wc,wl=pack(r,v[:,idx]); z,zc,zl=original_grammar.pack(r,v)
    obs=dict(cross=np.c_[marg,x],placebo=np.c_[marg,w],fixed=np.c_[marg,f],race=np.c_[marg,z])
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,s in obs.items(): pred[k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    prior=np.load("daily344/a/private_predictions.npz")
    np.testing.assert_array_equal(pred["race"],prior["cross"])
    np.testing.assert_array_equal(pred["fixed"],prior["fixed"])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      closure_types_expired_price_volume_both={k:a[adj].sum(0).tolist() for k,a in zip(("cross","fixed","placebo","race"),(c,fc,wc,zc))},
      mean_closed_hours={k:float(b[adj].sum()/a[adj].sum()) for k,a,b in zip(("cross","fixed","placebo","race"),(c,fc,wc,zc),(l,fl,wl,zl))},
      open_origins=int((adj&(x[:,6]>0)).sum()),exact_race_fixed_replay=True,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
