"""D1-436: route actual binary disagreements at matched causal coverage."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.frontier400_d1 import IDS
from research.token_grammar.switchbudget_h1 import minimal
PROTOCOL="1fbae76d03e2ebdd0397359ffe32ec90fcec65c4"
def contrast(a):
    s=abs(a[:,:,3]-a[:,:,0]);x=s[:,:8].sum(1);y=s[:,8:].sum(1)
    return (y-x)/np.maximum(x+y,1e-14)
def predict(a,y,b):
    mu=a.mean(0);sd=np.maximum(1.,a.std(0));u=(a-mu)/sd
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y-y.mean())/len(u))
    return y.mean()+u@f,y.mean()+(b-mu)/sd@f
def quota(x,h,b):
    left=4;take=b;out=np.zeros(len(x),bool)
    for i,(z,w) in enumerate(zip(x,h)):
        out[i]=take>0 and (take==left or z>=w)
        take-=out[i];left-=1
        if not left:
            assert take==0
            left=4;take=b
    return out
def check():
    x=np.arange(20);y=np.full(20,99)
    for b in (1,2,3):
        q=quota(x,y,b)
        assert np.all(q.reshape(-1,4).sum(1)==b)
        np.testing.assert_equal(q[:12],quota(np.r_[x[:12],np.full(8,999)],y,b)[:12])
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1));o=t[[75]]
    a,good=source(t,x,o-2*tr.H1-tr.DAY);x[55:,3]=8;b,k=source(t,x,o-2*tr.H1-tr.DAY)
    assert (good&k).all();np.testing.assert_equal(contrast(a),contrast(b))
def run(out):
    check();dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"));assert len(t)==1826 and t.max()<tr.END
    cls=np.bincount(y.astype(int),minlength=2);wt=.5/cls[y.astype(int)]
    base=q>p;canfix=base!=y;ba=float(wt[~canfix].sum())
    pins={}
    def archive(i):
        f=Path(f"daily{i}/a/private_predictions.npz");pins[str(i)]=sha256(f.read_bytes()).hexdigest()
        with np.load(f) as a:
            for k,v in (("t",t),("y",y),("prior",p),("base",q)):np.testing.assert_equal(a[k],v)
            return a["cross"]
    def counts(mask):
        r=mask&canfix;h=mask&~canfix
        return dict(flips=int(mask.sum()),repairs=np.bincount(y[r].astype(int),minlength=2).tolist(),
             harms=np.bincount(y[h].astype(int),minlength=2).tolist(),perfect_veto=float(ba+wt[r].sum()))
    history={}
    for i in (335,401):
        a=archive(i);history[str(i)]=dict(probability_changes=int((a!=q).sum()),**counts((a>p)!=base))
    a=[];seen=set()
    for i in IDS:
        s=archive(i);key=np.packbits(s>p).tobytes()
        if key in seen:continue
        seen.add(key);a.append(s)
    a=np.column_stack(a);dis=(a>p[:,None])!=base[:,None];n=dis.sum(1)
    alt=np.where(n>0,(a*dis).sum(1)/np.maximum(1,n),q)
    np.testing.assert_equal((alt>p)!=base,n>0)
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1);o=t-tr.DAY-2*tr.H1
    s,ok=source(ht,hx,o);l,g=source(ht,hx,o-tr.DAY);ok&=g
    c=contrast(s);old=contrast(l);m=abs(q-p);v=n/a.shape[1]
    obs=dict(cross=np.c_[m,v,c],lag=np.c_[m,v,old],vote=np.c_[m,v],margin=m[:,None])
    scores={k:np.zeros(len(t)) for k in obs}
    thresholds={k:np.zeros((3,len(t))) for k in obs}
    direct=q.copy();eligible=ok&(n>0);adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        past=t<start-20*tr.DAY;trn=eligible&past;ev=eligible&(mo==d)
        if trn.sum()<90 or not ev.any():continue
        adj |= ev
        for kn,x in obs.items():
            train_score,scores[kn][ev]=predict(x[trn],canfix[trn].astype(float),x[ev])
            thresholds[kn][:,ev]=np.quantile(train_score,[.75,.50,.25])[:,None]
        alltest=ok&(mo==d)
        direct[alltest]=tr.fit(c[:,None],q,y,ok&past,alltest)
    assert adj.any()
    pred={"base":q,"direct":direct};curves={}
    for name in obs:
        curves[name]={}
        for b in (1,2,3):
            use=np.zeros(len(t),bool);use[adj]=quota(scores[name][adj],thresholds[name][b-1,adj],b)
            assert not np.any(use&~eligible)
            q2=np.where(use,alt,q)
            if b==2:pred[name]=q2
            curves[name][b]=dict(**counts(use),ba=float(wt[(q2>p)==y].sum()),brier=float(np.mean((q2-y)**2)))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_sha256=pins,h1_sha256=tr.SOURCE,reference_sha256=ref,class_counts=cls.tolist(),
      archived_routers=history,unique_candidates=a.shape[1],all_disagreements=counts(n>0),
      matched_calibration_disagreements=counts(adj),minimum_repairs_anywhere=minimal(wt[canfix],.7-ba),
      minimum_repairs_on_matched_support=minimal(wt[adj&canfix],.7-ba),
      curves=curves,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
