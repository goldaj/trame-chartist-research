"""Chronology of extrema, separate from the coarse summary or CUT suffix."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.anchormark import marks

PROTOCOL="a092f4373823d4409b21f30af38adbf2afd7faea"
N=58

def indices(z):
    hi,lo=z[:,:,1],z[:,:,2]
    h,l=hi.max(1),lo.min(1)
    unique=((hi==h[:,None]).sum(1)==1)&((lo==l[:,None]).sum(1)==1)
    rank=np.divide(2*z[:,-1,3]-h-l,h-l,out=np.zeros_like(h,dtype=float),where=h>l)
    return hi.argmax(1),lo.argmin(1),unique,rank

def chronology(h,l,unique,pos=None):
    if pos is not None:
        ix=np.arange(len(h))
        h,l=pos[ix,h],pos[ix,l]
    return np.where(unique,np.sign(h-l),0)

def test():
    tr.check()
    q=np.array([[100,101,99,100,10],[100,104,99,100,20],[100,101,96,100,30],
                [100,101,99,100,40],[100,102,99,101,50]])[None,:]
    j=q[:,[0,2,1,3,4],:]
    np.testing.assert_array_equal(q[:,-2:],j[:,-2:])
    for a in (q,j):
        assert [a[0,0,0],a[:,:,1].max(),a[:,:,2].min(),a[0,-1,3],a[:,:,4].sum()]==[100,104,96,101,150]
    h,l,u,r=indices(q); a,b,v,s=indices(j)
    assert r[0]==s[0] and chronology(h,l,u)[0]==-chronology(a,b,v)[0]!=0
    q[:,2,1]=104
    assert chronology(*indices(q)[:3])[0]==0

def run(folder,manifest,out):
    test()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,manifest)
    dat,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dat[k] for k in ("t","y","prior","cut"))
    o=t-3600
    assert len(t)==43800 and t.max()<tr.END
    mt,mx=read("M1",folder,60)
    want=o[:,None]-60*np.arange(N+1,1,-1)
    i=np.minimum(np.searchsorted(mt,want),len(mt)-1)
    ok=(mt[i]==want).all(1)
    chunks=np.array_split(i,24)
    h,l,valid,r=(np.concatenate(x) for x in zip(*(indices(mx[j]) for j in chunks)))
    rng=np.random.default_rng(336)
    z=np.broadcast_to(np.arange(N),(len(o),N)).copy()
    z[:,1:-5]=rng.permuted(z[:,1:-5],axis=1)
    assert np.all(z[:,0]==0) and np.all(z[:,-5:]==np.arange(N-5,N))
    now=chronology(h,l,valid)
    fake=chronology(h,l,valid,z)
    features=dict(blind=r[:,None],cross=np.c_[r,now],shift=np.c_[r,fake])
    pred={k:q.copy() for k in ("base",*features)}
    months=tr.month(t)
    adjusted=np.zeros(len(t),bool)
    for m in np.unique(months):
        start=int(m.astype("datetime64[s]").astype(int))
        a=ok&(t<start-20*3600)
        b=ok&(months==m)
        if a.sum()<720 or not b.any(): continue
        adjusted|=b
        for k,v in features.items(): pred[k][b]=tr.fit(v,q,y,a,b)
    assert adjusted.any() and all(np.array_equal(v[~adjusted],q[~adjusted]) for v in pred.values())
    ht,hc,_=tr.read("H1",folder)
    h0,m0,g0=marks(o,ht,hc,mt-60,mx[:,3])
    h1,_,g1=marks(t,ht,hc,mt-60,mx[:,3])
    np.testing.assert_array_equal(h1>h0,y)
    g=g0&g1
    pp={k:v[g] for k,v in pred.items()}
    ysm=h1>m0
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      m1_pins=pins,reference_sha256=ref,h1_sha256=tr.SOURCE,adjustable=int(adjusted.sum()),covered=int(ok.sum()),
      resolved=int((ok&(now!=0)).sum()),different_from_permutation=int((ok&(fake!=now)).sum()),
      pooled=summary(t,y,p,pred),same_diagnostic_cohort_original=summary(t[g],y[g],p[g],pp),
      diagnostic_smoothed_start=summary(t[g],ysm[g],p[g],pp),smoothed_changes=int((g&(ysm!=y)).sum()))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adjusted,**pred)
    print(json.dumps(r["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--manifest",type=Path,default=Path("input-manifest.json"))
    a=p.parse_args()
    run(a.data,a.manifest,a.out)
