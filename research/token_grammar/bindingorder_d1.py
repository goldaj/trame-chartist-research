"""D1-695: non-associative adjacent phrase binding."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.rotationshelter_d1 import gather
from research.token_grammar.wickchoir import read,summary
PROTOCOL="93bdff586ceccf6e9255e6db61487ce88fe9cf48"
def parse(sign,amp,balanced):
    nodes=[(int(u),float(v),1) for u,v in zip(sign,amp)]
    spans=[]
    while len(nodes)>1:
        if balanced:
            j=min(range(len(nodes)-1),key=lambda j:(nodes[j][2]+nodes[j+1][2],j))
        else:
            j=min(range(len(nodes)-1),key=lambda j:(round(abs(nodes[j][1]/nodes[j][2]-nodes[j+1][1]/nodes[j+1][2]),12),j))
        a,x,b=nodes[j];c,y,d=nodes[j+1]
        if a*c<0:spans.append(b+d)
        nodes[j:j+2]=[(int(np.sign(a+c)),x+y,b+d)]
    n=len(sign)
    return [nodes[0][0],len(spans)/(n-1),sum(spans)/(max(1,len(spans))*n),max(spans,default=0)/n]
def fields(x):
    r=np.diff(np.log(x),axis=1);s=np.sign(r).astype(int);mag=abs(r);d=mag.sum(1)
    amp=np.divide(mag,d[:,None],where=d[:,None]>0,out=np.zeros_like(mag))
    h=s.reshape(-1,2,8)
    base=np.c_[h.mean(2),abs(h).mean(2),(amp*s).sum(1),(s[:,:-1]!=s[:,1:]).mean(1)]
    def f(a,balanced):return np.array([parse(w,u,balanced) for w,u in zip(s,a)])
    return dict(cross=np.c_[base,f(amp,False)],rotated=np.c_[base,f(np.roll(amp,5,1),False)],
                balanced=np.c_[base,f(amp,True)],margins=base)
def check():
    assert parse([1,1,-1],[.4,.4,.1],False)[0]==0
    assert parse([1,1,-1],[.4,.1,.1],False)[0]==1
    assert parse([0,0,0],[0.,0.,0.],False)==[0,0,0,0]
    t=np.arange(80)*tr.H1;x=np.arange(80)+10;o=t[[55]]-2*tr.H1
    f,a=gather(t,x,o,17);g,b=gather(t,x,o,17)
    assert a.all() and b.all();np.testing.assert_equal(f,g);x[54:]*=10
    q,_=gather(t,x,o,17)
    for k,v in fields(f).items():np.testing.assert_equal(v,fields(q)[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=gather(ht,hx[:,3],end,17);fs=fields(x)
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
      root_difference={k:float(np.mean(v[adj,6]!=fs['cross'][adj,6])) for k,v in fs.items() if k!='margins'},
      changed_vs_cross={k:int(np.sum((w>p)!=(pred['cross']>p))) for k,w in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


