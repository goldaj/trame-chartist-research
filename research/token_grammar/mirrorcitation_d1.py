"""D1-691: symmetry-aware citation with strictly closed context."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.rotationshelter_d1 import gather
from research.token_grammar.wickchoir import read,summary
PROTOCOL="1fe68edda326e97f7b4cd49b346f575ea1caa20f"
def pick(s):
    end=s[:,-3:]
    starts=np.arange(1,17)
    grams=np.lib.stride_tricks.sliding_window_view(s,3,axis=1)[:,starts]
    same=np.all(grams==end[:,None],2)
    flip=np.all(grams==-end[:,None],2)&np.any(end!=0,1)[:,None]
    last=lambda g:np.where(g,starts,0).max(1)
    a,b=last(same),last(flip)
    i=np.arange(len(s));j=np.maximum(a,b)
    orient=np.where(b>a,-1,1)
    next_one=np.where(j>0,s[i,j+3],0)
    before=np.where(j>0,s[i,np.maximum(j-1,0)],0)
    exact=np.where(a>0,s[i,a+3],0)
    return end,a,b,orient,next_one,before,exact
def fields(x):
    s=np.sign(np.diff(x,axis=1)).astype(int)
    end,a,b,orient,n,prev,exact=pick(s)
    m=np.c_[*( (s==k).mean(1) for k in (-1,0,1)),end,a>0,b>0,
            np.where(a>0,(20-a)/20,0),np.where(b>0,(20-b)/20,0),exact]
    return dict(cross=np.c_[m,orient*n],unoriented=np.c_[m,n],preceding=np.c_[m,orient*prev],margins=m),(a,b)
def check():
    s=np.zeros((1,23),int);s[0,10:14]=[-1,1,1,1];s[0,-3:]=[1,-1,-1]
    _,a,b,orient,n,prev,_=pick(s);assert a[0]==0 and b[0]==10 and orient[0]*n[0]==-1
    _,a,b,*_=pick(np.zeros_like(s));assert a[0]==16 and b[0]==0
    t=np.arange(80)*tr.H1;x=np.arange(80)+10;o=t[[55]]-2*tr.H1
    f,a=gather(t,x,o,24);x[54:]*=10;g,b=gather(t,x,o,24)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
    for k,v in fields(f)[0].items():np.testing.assert_equal(v,fields(g)[0][k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=gather(ht,hx[:,3],end,24);fs,(a,b)=fields(x)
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
      exact_matches=int(np.sum(adj&(a>0))), reflected_matches=int(np.sum(adj&(b>0))),
      reflect_selected=int(np.sum(adj&(b>a))),
      changed_vs_cross={k:int(np.sum((w>p)!=(pred['cross']>p))) for k,w in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


