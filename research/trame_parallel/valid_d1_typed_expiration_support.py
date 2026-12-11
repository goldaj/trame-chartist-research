"""Validate temporal support of typed expiry before any daily fitting."""
import json,numpy as np
from research.trame_parallel.valid_d1_paired_asset_coverage import matrices,native,train_source,eth_source,tr
from research.trame_parallel.gram_paired_asset_causal_token import align
from research.trame_parallel.gram_typed_freshness_assignment import compare
def run():
    m=matrices();u,v=train_source();t,x=native()
    bt=np.r_[u,t];bx=np.r_[v[:,3],x[:,3]]
    et,ev=eth_source("train");ft,fv=eth_source("monitor")
    et=np.r_[et,ft];ex=np.r_[ev,fv];k=et<tr.END;et=et[k];ex=ex[k]
    # Build exactly the origin vectors retained by the coverage audit.
    from research.trame_parallel.valid_d1_paired_asset_coverage import read,d
    from pathlib import Path
    ht,_=read("H1",Path("input"),tr.H1);ts=ht[(ht>=d("2012-01-01"))&(ht%tr.DAY==0)]
    a,aa=align(bt,bx,ts-3*tr.DAY,tr.DAY)
    b,bb=align(et,ex,ts-3*tr.DAY,tr.DAY)
    c,cc=align(et,ex,ts-4*tr.DAY,tr.DAY)
    out={}
    for name,i in [("train",np.flatnonzero(m["train"])),("monitor",m["ii"][m["mon"]])]:
        assert (aa[i]&bb[i]&cc[i]).all()
        def scans(A,B,n):
            x=np.diff(np.log(A[i,-n-1:]));y=np.diff(np.log(B[i,-n-1:]))
            sg=lambda z:np.where(abs(z)>.001,np.sign(z),0).astype(int)
            U,V=sg(x),sg(y)
            out=[]
            for row in zip(U,V,strict=True):
                k,l,r=compare(tuple(zip(*row,strict=True)))
                assert sum(l)==sum(r)
                out.append((k,l[0]-r[0]))
            return np.array(out,int)
        item={}
        for n in (5,8,12):
            p=scans(a,b,n);q=scans(a,c,n);twin=scans(a,a,n)
            assert not twin[:,0].any()
            def count(z):
                k=z[:,0]>0
                end=ts[i][k]-3*tr.DAY-(n-z[k,0])*tr.DAY
                e=z[k,1];dt,nrep=np.unique(end,return_counts=True)
                return dict(origin_count=int(k.sum()),unique_event=int(len(dt)),max_repeat=int(nrep.max(initial=0)),
                    distinct_pos=int(len(np.unique(end[e>0]))),distinct_neg=int(len(np.unique(end[e<0]))))
            item[n]={"actual":count(p),"delayed":count(q),"alias":count(twin),"different_outputs":int((p!=q).any(1).sum())}
        out[name]={"n":len(i),"counts":item}
    return dict(result=out,fit=False,reference_sha256=m["base"])
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
