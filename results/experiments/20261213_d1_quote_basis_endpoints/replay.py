from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.dualvenueday_d1 import closes
from research.s3r_exotic.binance_full import MONTHS,load_month
def run():
    base=Path('daily39/private_predictions.npz')
    assert sha256(base.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(base,allow_pickle=False) as g:t,y=g['t'],g['y']
    assert len(t)==1826 and t.max()<tr.END
    pins=json.loads(Path("exotic629/a/metrics.json").read_text())["binance_sources"]
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1);bh=closes(dict(zip(ht,hx[:,3])));bb={}
    for month in MONTHS:
        info,v=load_month(Path("crossvenue02"),month,False);assert info==pins[month]
        assert not bb.keys()&v.keys();bb.update(v)
    bb=closes(bb);o=t-tr.DAY
    k=np.array([i in bh and j in bh and i in bb and j in bb for i,j in zip(t,o)])
    c,o=t[k],o[k];target=y[k]
    def ep(pool):return np.array([pool[i] for i in c]),np.array([pool[i] for i in o])
    f,g=ep(bh);x,z=ep(bb)
    np.testing.assert_array_equal(f>g,target)
    S=np.log(f/g);N=np.log(x/z);A=np.log(z/g);B=np.log(x/f)
    np.testing.assert_allclose(S-A+B,N,rtol=0,atol=2e-15)
    Z=z*1.01;X=x*1.01
    np.testing.assert_allclose(S-np.log(Z/g)+np.log(X/f),N,rtol=0,atol=2e-15)
    both=S>0;np.testing.assert_equal(both,target)
    other=N>0;diff=target!=other;small=abs(f/g-1)<.0005
    assert len(c)==1533 and sum(diff)==36 and sum(small&diff)==10
    def cells(x0,z0):
        a=(S-np.log(z0/g)>0)!=target;b=(S+np.log(x0/f)>0)!=target
        def row(m):return {'n':int(m.sum()),'depart_only':int((m&a&~b).sum()),'arrival_only':int((m&~a&b).sum()),'both':int((m&a&b).sum()),'neither':int((m&~a&~b).sum())}
        return {'diff_small':row(diff&small),'diff_other':row(diff&~small),'diff_all':row(diff),'agree_small':row(~diff&small),'agree_other':row(~diff&~small),'agree_all':row(~diff)}
    print(json.dumps({'n':len(c),'diff':int(diff.sum()),'bitstamp_hourly_sha':tr.SOURCE,'n_monthly_archives':len(MONTHS),'archive_native':cells(x,z),'rescale_1_01':cells(X,Z),'scope':'counterfactual_only'},indent=2))
if __name__=="__main__":run()