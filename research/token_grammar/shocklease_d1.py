"""Non-disjoint causal pairs over a fixed observed intraday prefix."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="64b6ad05957b478ca8318efa62b9d885cfabd813"

def parse(events,same=False):
    live={}
    counts=np.zeros((2,4),int) # opened, closed, expired, total closed duration
    for j,value in enumerate(events):
        for k,opened in list(live.items()):
            if j-opened>4:
                counts[k,2]+=1
                del live[k]
        if value==0:
            continue
        k=int(value>0)
        partner=k if same else 1-k
        if partner in live:
            counts[partner,1]+=1
            counts[partner,3]+=j-live.pop(partner)
        if k not in live:
            live[k]=j
            counts[k,0]+=1
    ages=np.array([len(events)-live[k] if k in live else 0 for k in range(2)])
    assert np.array_equal(counts[:,0],counts[:,1]+counts[:,2]+(ages>0))
    return counts,ages

def pack(events,same):
    all_counts=[]; desc=[]
    for row in events:
        c,a=parse(row,same)
        all_counts.append(c)
        desc.append(np.r_[c[:,:3].ravel()/16, c[:,3]/np.maximum(c[:,1],1)/4,a/5])
    return np.array(desc),np.array(all_counts)

def features(a):
    s=np.maximum(np.median(abs(a[:,:6]),axis=1),1e-14)
    v=a[:,6:]
    return np.where(abs(v)>2*s[:,None],np.sign(v),0).astype(int)

def check():
    q=np.array([1,0,-1])
    c,a=parse(q)
    assert c[1,1]==1 and c[1,3]==2 and a[1]==0 and a[0]==1
    assert parse(q,True)[0][:,1].sum()==0
    assert parse([1,0,0,0,0,-1])[0][1,2]==1
    t=np.arange(80)*tr.H1; v=100*np.exp(np.cumsum(np.resize([.001,-.003,.005],len(t))))
    end=t[[60]]
    a,aa=tr.take(t,v,end,tr.H1,22)
    v[61:]*=2
    b,bb=tr.take(t,v,end,tr.H1,22)
    assert aa.all() and bb.all()
    np.testing.assert_array_equal(features(a),features(b))
    np.testing.assert_array_equal(features(a),features(a*3))

def run(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=tr.take(ht,hx[:,3],t-tr.DAY-2*tr.H1,tr.H1,22)
    z=features(a)
    idx=np.arange(16)
    marg=np.c_[(z<0).mean(1),(z>0).mean(1),z.sum(1)/16,np.mean(z*idx,axis=1)/15,
               a.sum(1)/np.maximum(abs(a).sum(1),1e-14)]
    x,c=pack(z,False); w,cc=pack(z,True)
    obs=dict(cross=np.c_[marg,x],same=np.c_[marg,w],margins=marg)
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
                cross_open_close_expire_len=c[adj].sum((0,1)).tolist(),same_open_close_expire_len=cc[adj].sum((0,1)).tolist(),
                cross_origins_nonempty=int((c[adj,:,1].sum(1)>0).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
