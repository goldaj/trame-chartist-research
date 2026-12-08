"""Route instead of voting when a dissenter's resolved past disagreements warrant it."""
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.frontier400_d1 import IDS
P="fc609ac8eca823d396a87820d2be8071312b3677"
def route(t,origin,changes,adv,lag):
    end=origin-lag*tr.DAY
    l=np.searchsorted(t,end-120*tr.DAY)
    r=np.searchsorted(t,end)
    def window(v):
        k=np.pad(np.cumsum(v,axis=0),((1,0),(0,0)))
        return k[r]-k[l]
    n=window(changes);w=window(adv)
    good=(n>=8)&changes
    score=np.where(good,w/(n+20),0.)
    col=np.argmax(score,axis=1)
    choose=score[np.arange(len(t)),col]>0
    return choose,col,good.any(1)
def check():
    t=np.arange(360)*tr.DAY
    x=np.ones((len(t),2),bool);s=np.ones_like(x,int)
    o=t-tr.DAY
    before=route(t,o,x,s,0)
    assert before[0][120] and before[1][120]==0
    s[119:]*=-999
    after=route(t,o,x,s,0)
    for a,b in zip(before,after):np.testing.assert_equal(a[:121],b[:121])
def run(out):
    check();d,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(d[k] for k in ("t","y","prior","additive"));assert len(t)==1826 and t.max()<tr.END
    x=[];pins={}
    for i in IDS:
        f=Path(f"daily{i}/a/private_predictions.npz")
        pins[str(i)]=sha256(f.read_bytes()).hexdigest()
        with np.load(f) as a:
            for k,v in (("t",t),("y",y),("prior",p),("base",q)):np.testing.assert_equal(a[k],v)
            x.append(a["cross"])
    x=np.column_stack(x);base=(q>p)==y
    dis=(x>p[:,None])!=(q>p)[:,None]
    adv=dis*np.where(base,-1,1)[:,None]
    maj=dis.sum(1)>5
    pred=dict(base=q,majority=np.where(maj,(x*dis).sum(1)/np.maximum(1,dis.sum(1)),q))
    support={}
    for k,lag in (("cross",0),("stale",120)):
        choose,col,good=route(t,t-tr.DAY,dis,adv,lag)
        pred[k]=np.where(choose,x[np.arange(len(t)),col],q)
        support[k]=dict(covered=int(good.sum()),chosen={str(i):int((choose&(col==j)).sum()) for j,i in enumerate(IDS)})
    effects={}
    for k,v in pred.items():
        correct=(v>p)==y
        effects[k]=dict(repaired=int((correct&~base).sum()),harmed=int((~correct&base).sum()))
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_sha256=pins,reference_sha256=ref,support=support,effects=effects,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
