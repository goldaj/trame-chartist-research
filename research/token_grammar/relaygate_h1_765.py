"""H1-765: choose innovation only in pre-2017 certified contexts."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.oofseed_h1 import estimate
from research.token_grammar.grammarinnovation_h1_752 import feature,recover
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="bb8ecfbf639886f78ab4b70981611ccc75d4cae3"
OOF="02e84367b6624d6ebbe1d2cf7cb6e5f8ce1caa49ee71d5cff91c75ea80b4764d"
LIMIT=int(np.datetime64("2017-01-01","s").astype("int64"))
def pack(t,x,upper):
    end=t-2*tr.H1;k=np.arange(42,len(t));k=k[t[k]<upper];close=x[:,3]
    b,ok=source(t,x,end[k]);o,ok2=source(t,x,end[k]-24*tr.H1)
    contiguous=(t[k]-t[k-41]==41*tr.H1)
    k=k[ok&ok2&contiguous];b=b[ok&ok2&contiguous];o=o[ok&ok2&contiguous]
    a,g=feature(b,o)
    ranks=np.column_stack([np.sign(close[k-2,None]-close[k[:,None]-np.arange(3,n+3)]).mean(1)/2 for n in (1,4,8,15)])
    amp=b[:,:,1].max(1)-b[:,:,2].min(1)
    return t[k],close[k]>close[k-1],a,g,ranks,amp

def groups(f,mid):
    return 4*(f[:,0]>0).astype(int)+2*(f[:,1]>mid[0]).astype(int)+(f[:,2]>mid[1]).astype(int)
def rule(f,p,r,i,y):
    d=(r>p)!=(i>p);mid=np.median(f[:,1:],axis=0);g=groups(f,mid)
    n=np.bincount(g[d],minlength=8);w=np.bincount(g[d&((i>p)==y)],minlength=8)
    prob=(w+16)/(n+32);gate=(n>=80)&(prob>.54)
    return mid,n,w,gate,float(gate[g[d]].mean())
def check():
    f=np.c_[np.ones(100),np.zeros((100,2))];d=np.full(100,.5)
    _,n,w,g,r=rule(f,d,d-.1,d+.1,np.ones(100,bool))
    assert n[4]==100 and w[4]==100 and g[4] and r==1
def run(out):
    check();out.mkdir(parents=True,exist_ok=True)
    file=Path("exotic764/a/private_predictions.npz");assert sha256(file.read_bytes()).hexdigest()==OOF
    with np.load(file,allow_pickle=False) as z:
        a=z["t_train"];assert len(a)==42408 and a.max()<LIMIT and np.all(np.diff(a)>0)
        mid,n,w,gate,r=rule(*(z[k] for k in ("factors","prior_train","ranks","innovation","y_train")))
    seal=out/"selection.json";seal.write_text(json.dumps(dict(medians=mid.tolist(),disagreements=n.tolist(),
        wins=w.tolist(),switch=gate.tolist(),train_switch=r),indent=2,sort_keys=True)+"\n")
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.min()>=LIMIT and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);tt,yy,a,g,ranks,amp=pack(ht,hx,tr.END)
    score={k:q.copy() for k in ("base","cross","ranks","innovation","equal","hash")};prior=p.copy()
    adj=np.zeros(len(t),bool);route=adj.copy();dis=adj.copy();ctrl=adj.copy()
    months=tr.month(tt)
    def hashprob(x):return int.from_bytes(sha256(("relay765:"+str(x)).encode()).digest()[:8],"big")/2**64
    for m in np.unique(months[tt>=LIMIT]):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(tt<start-20*tr.H1)[-1440:];ev=(months==m)&(tt>=LIMIT)
        ev&=np.isin(tt,t)
        k=np.searchsorted(t,tt[ev]);assert np.array_equal(t[k],tt[ev]) and np.array_equal(y[k],yy[ev])
        if len(hist)<720 or not ev.any():continue
        middle=len(hist)//2;lex=hist[:middle];train=np.zeros(len(tt),bool);train[hist[middle:]]=True
        assert tt[lex[-1]]<tt[train].min()<=tt[train].max()<start-20*tr.H1
        u,_=recover(a,g,lex);innov=np.clip(g-u,-.5,.5)
        v=estimate(np.c_[a,innov],yy,train,ev);s=estimate(ranks,yy,train,ev);p0=yy[train].mean()
        f=np.c_[ranks[ev,-1],abs(innov[ev]).mean(1),amp[ev]]
        d=(s>p0)!=(v>p0);h=d&(np.asarray([hashprob(x) for x in t[k]])<r)
        c=d&gate[groups(f,mid)]
        for key,z in dict(cross=np.where(c,v,s),ranks=s,innovation=v,equal=(s+v)/2,hash=np.where(h,v,s)).items():score[key][k]=z
        prior[k]=p0;adj[k]=True;route[k]=c;dis[k]=d;ctrl[k]=h
    dec={k:(v>(p if k=="base" else prior)) for k,v in score.items()}
    est=summary(t,y,np.full(len(t),.5),{k:v.astype(float) for k,v in dec.items()})
    for k,v in score.items():est["scores"][k]["brier"]=float(np.square(v-y).mean())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      oof_archive_sha256=OOF,selection_sha256=sha256(seal.read_bytes()).hexdigest(),h1_sha256=tr.SOURCE,reference_sha256=ref,
      train_switch_rate=r,train_active_cells=int(gate.sum()),adjustable=int(adj.sum()),disagreement=int(dis.sum()),switches=int(route.sum()),hash_switches=int(ctrl.sum()),
      repairs_harms_vs_ranks={k:[int(np.sum((v==y)&(dec["ranks"]!=y))),int(np.sum((v!=y)&(dec["ranks"]==y)))] for k,v in dec.items()},pooled=est)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,prior_relay=prior,adjustable=adj,**score)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
