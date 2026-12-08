"""D1-613: wick-delimited body clauses."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="86d8c58a7ecabe58d0a87bf343da60c4fdf54e05"
def parse(b,w,mode):
    start=0;last=0;total=0;out=[]
    for i,(x,z) in enumerate(zip(b,w)):
        if (i>0 and i%4==0 if mode=="fixed" else z!=0 and last!=0 and z!=last):
            out.append((i,i-start,int(np.sign(total))));start=i;total=0
        if z:last=z
        total+=x
    return out,len(b)-start,int(np.sign(total))
def rec(b,w,mode):
    c,age,tail=parse(b,w,mode)
    s=np.array([v for _,_,v in c])
    n=max(1,len(c))
    return [len(c)/16,sum(d for _,d,_ in c)/(n*16),s.sum()/n,
            np.sum(s[1:]*s[:-1]<0)/max(1,len(c)-1),s[-1] if len(c) else 0,
            age/16,tail]
def check():
    b=np.array([1,-1,1,1,-1,-1,1,-1]*2)
    a=np.array([1,1,-1,-1,0,0,0,0]*2)
    z=a.reshape(4,4)[:,[0,2,1,3]].ravel()
    assert a.sum()==z.sum() and abs(a).sum()==abs(z).sum()
    assert parse(b,a,"cross")[0]!=parse(b,z,"cross")[0]
    for k in range(len(b)+1):
        for mode in ("cross","fixed"):
            assert parse(b[:k],a[:k],mode)[0]==[v for v in parse(b,a,mode)[0] if v[0]<k]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);i,ok=source(ht,hx,t-tr.DAY-2*tr.H1);b,z=word(i).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    a=np.array([rec(u,v,"cross") for u,v in zip(b,z)])
    r=np.array([rec(u,np.roll(v,4),"cross") for u,v in zip(b,z)])
    f=np.array([rec(u,v,"fixed") for u,v in zip(b,z)])
    fs=dict(cross=np.c_[m,a],fixed=np.c_[m,f],rotated=np.c_[m,r],margins=m)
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
      changed_features_by_permutation=int(np.any(a!=r,axis=1).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
