"""Audit mechanical equivalence of two single-visit intrabar paths."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PROTOCOL="96476bc410c5acbad435bf2537c234b8eca6be60"

def desc(z):
    o,h,l,c,v=np.moveaxis(z,-1,0)
    rng=h-l
    f=lambda n:np.divide(n,rng,out=np.zeros_like(n),where=rng>0)
    up=f(abs(h-o)+abs(l-h)+abs(c-l))
    down=f(abs(l-o)+abs(h-l)+abs(c-h))
    body=f(c-o)
    arm=np.c_[up.mean(1),up.max(1),down.mean(1),down.max(1)]
    a=np.where(rng>0,2+body,0)
    b=np.where(rng>0,2-body,0)
    return arm,np.c_[a.mean(1),a.max(1),b.mean(1),b.max(1)]

def check():
    a=np.array([[[100.,103.,97.,101.,10.],[20.,20.,20.,20.,0.]]])
    x,y=desc(a)
    np.testing.assert_array_equal(x,y)
    p=np.array([100.,103.,97.,103.,97.,101.])
    assert np.abs(np.diff(p)).sum()>max(2*6+1,2*6-1)
    np.testing.assert_array_equal(*desc(np.ones((1,1,5))))

def run(root,out):
    check()
    assert sha256(tr.files(root,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    t,a=read("H1",root,3600)
    origins=np.arange(1483315200,1640995200,86400)
    want=origins[:,None]-np.arange(23,-1,-1)*3600
    j=np.minimum(np.searchsorted(t,want),len(t)-1)
    ok=(t[j]==want).all(1)&(want[:,-1]<tr.END)
    x,y=desc(a[j[ok]])
    err=np.max(abs(x-y))
    assert err<1e-12
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           origin_count=int(ok.sum()),bars=int(24*ok.sum()),source_sha256=tr.SOURCE,
           max_aggregation_error=float(err),new_information=False,trained=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(json.dumps(r,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    a=p.parse_args()
    run(a.data,a.out)
