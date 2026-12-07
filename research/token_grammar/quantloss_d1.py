"""Measure label log-loss and direction after fixed-precision reconstruction."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.factortoken_h1 import scan, bits
from research.token_grammar.factorphrase_d1 import join, check as check_prefix
from research.token_grammar.tokenbudget_d1 import ratios, pack, unpack, WIDTH

PROTOCOL="437800cc0bd17a29200870810ee72a9378a5070d"

def decode(c):
    s=c.copy()
    cols=[]
    for b in WIDTH[::-1]:
        cols.append((s&((1<<b)-1)).astype(float))
        s=s>>b
    z=np.stack(cols[::-1],axis=2)
    z[...,0]-=1
    z[...,1]=(z[...,1]+2)/4
    z[...,2:]/=7
    z[...,2]=2*z[...,2]-1
    return z

def check():
    check_prefix()
    x=np.tile([1,.75,-.29,.34,.45,.90],(1,8,1))
    c,e=ratios(x)
    a=np.array([1]);k=np.array([True])
    words,_,_,_=unpack(pack(c,a,k,0))
    y=decode(words)
    np.testing.assert_array_equal(c,ratios(y)[0])
    np.testing.assert_allclose(np.abs(y-x),e)
    assert np.abs(y-x).max()<1/7

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    raw=np.round(np.log(hx[:,3]/hx[:,0]),12)
    w,age,ok=join(ht,scan(ht,raw,hx[:,4],False),t-tr.DAY)
    z=w.copy()
    codes,err=ratios(w[ok])
    z[ok]=decode(codes)
    residual=w.copy();residual[...,2:]-=z[...,2:]
    minimal=w.copy();minimal[...,2:]=0
    modes={key:np.c_[v.reshape(len(t),-1),age/4] for key,v in
           dict(exact=w,cross=z,residual=residual,minimal=minimal).items()}
    pred={k:q.copy() for k in ("base",*modes)}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for key,z in modes.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                mean_absolute_quantization_error=err.mean((0,1)).tolist(),
                disagreements_vs_exact={key:int(((v>p)!=(pred["exact"]>p)).sum()) for key,v in pred.items()},
                repairs_damages=repair,
                logscore_bits={key:bits(y,v) for key,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
