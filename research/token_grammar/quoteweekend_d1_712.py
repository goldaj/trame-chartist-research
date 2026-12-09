"""D1-712: same venue quote differential grouped by day class."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary,bars
from research.s3r_d1.euroview import native
PROTOCOL="d63a5c709cab416ab9813f62844c7f9297c27261"
PINS={
 2016:"f87675d721c5b414baaeed3682629013b4ece6931ebd16c2ae1972ccafd9b9f4",
 2017:"5f39142ed83b4f445678e1406fa3e6d995521ed5d3034e65fe8bbade8c3a640a",
 2018:"c9cf9040f9af965c71fe3ffae3dd4f002df0766105320b4e2fc03bed984aed3d",
 2019:"03e330eda8b8dbf4062faac4474ba2d959df7a59f4cae62664ab00fbe146ff9d",
 2020:"400ff6c4896af6a91b3e32e66a9a8754423d55ee62df29acd790f774388cdb2f",
 2021:"1610dc2787d8859398e6e99e2f7f2f0c59f4f9ff1cd380d2c220079efb0070be"}
def align(end,usd,eur):
    t=end[:,None]-np.arange(14,-1,-1)*tr.DAY
    x=np.array([[usd.get(h,np.nan) for h in row] for row in t])
    y=np.array([[eur.get(h,np.nan) for h in row] for row in t])
    ok=np.isfinite(x).all(1)&np.isfinite(y).all(1)
    w=(t[:,1:]//tr.DAY-1+3)%7
    a=np.round(np.diff(np.log(np.where(ok[:,None],x,1.)),axis=1),12)
    b=np.round(np.diff(np.log(np.where(ok[:,None],y,1.)),axis=1),12)
    return a,b,w,ok
def split(x,m):
    out=[]
    for q in (m,~m):
        n=q.sum(1)
        out.extend(((x*q).sum(1)/n,(abs(x)*q).sum(1)/n))
    return np.array(out).T
def build(a,b,w):
    den=(abs(a).mean(1)+abs(b).mean(1))*.5
    x=np.divide(a-b,den[:,None],out=np.zeros_like(a),where=den[:,None]>1e-14)
    v=w>=5
    ref=(w==1)|(w==2)
    assert np.all(v.sum(1)==4) and np.all(ref.sum(1)==4)
    h=np.broadcast_to(np.arange(14)<7,v.shape)
    m=np.c_[x.mean(1),abs(x).mean(1),np.sign(a).mean(1),np.sign(b).mean(1)]
    return dict(cross=np.c_[m,split(x,v)],shift=np.c_[m,split(x,ref)],halves=np.c_[m,split(x,h)],margins=m), x,v
def check():
    end=np.array([80*tr.DAY]);usd={j*tr.DAY:100+j for j in range(90)}
    eur={k:10*v for k,v in usd.items()}
    a,b,w,ok=align(end,usd,eur)
    assert ok.all();np.testing.assert_equal(a,b)
    usd[81*tr.DAY]*=20
    a2,b2,w2,valid=align(end,usd,eur)
    assert valid.all();np.testing.assert_equal((a,b,w),(a2,b2,w2))
    del eur[72*tr.DAY];assert not align(end,usd,eur)[-1].any()
def run(out):
    check();root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);day,z=bars(ht,hx,tr.DAY,tr.H1);usd=dict(zip(day,z[:,3]))
    eur={};sources={}
    for year,sha in PINS.items():
        m,v=native(root/"euroview_sources",year,False)
        assert m["sha256"]==sha and not eur.keys()&v.keys()
        eur.update(v);sources[year]=m
    a,b,w,ok=align(t-2*tr.DAY,usd,eur);mats,x,mask=build(a,b,w)
    pred={k:q.copy() for k in ("base",*mats)};mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==h)
        if train.sum()<90 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        for k,r in mats.items():pred[k][ev]=tr.fit(r,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    portions=split(x,mask)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,eur_sources=sources,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      median_weekend_absolute_normalized=float(np.median(portions[ok,1])),
      median_weekday_absolute_normalized=float(np.median(portions[ok,3])),
      fraction_weekend_larger=float((portions[ok,1]>portions[ok,3]).mean()),
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
