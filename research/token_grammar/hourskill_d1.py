"""Transfer past UTC-block accuracy from hourly CUT to daily TWIN."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.hourvoices_d1 import windows,check as check_source
P="97ac92dd65e6612a9b315c67f4f0d87b9af62d92"

def weight(t,g,y,pick,cutoff):
    w=np.ones(4)
    for k in range(4):
        row=(t<cutoff)&(g==k)
        if row.sum()<96 or not (row&y).any() or not (row&~y).any():continue
        ba=.5*(pick[row&y].mean()+(~pick[row&~y]).mean())
        w[k]=np.clip(1+4*(ba-.5),.5,1.5)
    return w

def fluid(v,g,w):
    x=w[g]
    return (v*x).sum(1)/x.sum(1)

def check():
    check_source()
    t=np.arange(1000)*tr.H1;g=(t//(6*tr.H1))%4;y=np.arange(1000)%3>0
    p=y.copy();p[g==1]=~p[g==1]
    c=600*tr.H1;w=weight(t,g,y,p,c)
    assert w[1]==.5 and w[0]==1.5
    y[t>=c]=~y[t>=c]
    np.testing.assert_equal(weight(t,g,y,p,c),w)
    a=np.arange(24)[None,:];b=a//6
    np.testing.assert_equal(fluid(a,b,np.ones(4)),a.mean(1))

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    hd,href=tr.hourly(Path("."),54)
    ht,hy,hp,hq=(hd[x] for x in ("t","y","prior","cut"))
    assert ht.max()<tr.END
    i,ok=windows(ht,t-tr.DAY)
    pick=hq>hp;g=ht//(6*tr.H1)%4; gg=g[i];vv=2*pick[i].astype(int)-1
    pred={k:q.copy() for k in ("base","cross","uniform","rotated")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);allw=[];differences=[]
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int));cutoff=start-20*tr.DAY
        train=ok&(t<cutoff);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        w=weight(ht,g,hy,pick,cutoff)
        x=fluid(vv,gg,w); u=vv.mean(1);rot=fluid(vv,gg,np.roll(w,1))
        allw.append(w);differences.extend(abs(x[ev]-u[ev]))
        adj|=ev
        for kn,v in dict(cross=x,uniform=u,rotated=rot).items():
            pred[kn][ev]=tr.fit(v[:,None],q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    w=np.array(allw)
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,hourly_reference_sha256=href,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),weight_span=np.c_[w.min(0),w.max(0)].tolist(),
      mean_absolute_vote_difference=float(np.mean(differences)),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
