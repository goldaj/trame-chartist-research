"""D1-617: anchored excursion and re-entry clauses."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="b0cbbd1565f38f87887c518e4ac31b324f1b75fa"
def parse(x,mode):
    start=0;direction=0;onset=0;out=[]
    for i,(_,hi,lo,cl) in enumerate(x):
        if mode=="fixed" and i-start==4:
            out.append((i,4,direction,(i-onset) if direction else 0))
            start=i;direction=0
        j=i-start
        if j==0:
            floor=lo;ceil=hi
        elif j==1:
            floor=min(floor,lo);ceil=max(ceil,hi)
        else:
            outside=int(cl>ceil)-int(cl<floor)
            if not direction and outside:
                direction=outside;onset=i
                if mode=="out":
                    out.append((i,j+1,direction,1));start=i+1;direction=0
            elif direction and not outside and mode=="return":
                out.append((i,j+1,direction,i-onset+1));start=i+1;direction=0
    return out,len(x)-start,direction
def fields(x,mode):
    a=[]
    for z in x:
        c,age,tail=parse(z,mode);n=max(1,len(c))
        a.append([len(c)/8,sum(d for _,d,_,_ in c)/(n*16),
             sum(s for _,_,s,_ in c)/n,c[-1][2] if c else 0,
             sum(t for _,_,_,t in c)/(n*16),age/16,tail])
    return np.array(a)
def check():
    x=np.array([[0,2,0,1],[1,2,0,1],[1,3,1,2],[2,4,0,3],
                [0,1,-2,-1],[-1,1,-1,0],[0,2,0,1]])
    assert parse(x,"return")[0]==[(5,6,1,3)]
    assert parse(x,"out")[0]==[(3,4,1,1)]
    for k in range(len(x)+1):
        for mode in ("return","out","fixed"):
            assert parse(x[:k],mode)[0]==[e for e in parse(x,mode)[0] if e[0]<k]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f,"return"),fields(g,"return"))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);i,ok=source(ht,hx,t-tr.DAY-2*tr.H1);b,z=word(i).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    a=fields(i,"return");r=fields(i,"out");f=fields(i,"fixed")
    fs=dict(cross=np.c_[m,a],fixed=np.c_[m,f],first_exit=np.c_[m,r],margins=m)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      width={k:v.shape[1] for k,v in fs.items()},
      changed_features_vs_exit=int(np.any(a!=r,axis=1).sum()),
      with_closed_return=int((a[adj,0]>0).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
