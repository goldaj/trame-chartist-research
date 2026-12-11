"""Count distinct physical close timestamps reused by rolling square windows."""
import json,numpy as np
from research.trame_parallel.valid_d1_paired_asset_coverage import matrices,native,train_source,eth_source,tr
from research.trame_parallel.gram_paired_asset_causal_token import align
from research.trame_parallel.gram_bivariate_directed_square import first_square,fixture
def run():
    fixture()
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
            x=np.sign(np.diff(A[i,-n-1:])).astype(int)
            y=np.sign(np.diff(B[i,-n-1:])).astype(int)
            z=np.where((x==0)|(y==0),-1,2*(x>0)+(y>0))
            return np.array([first_square([None if s<0 else int(s) for s in row])[:2] for row in z],int)
        item={}
        for n in (7,12,24):
            p=scans(a,b,n);q=scans(a,c,n)
            def count(z):
                k=z[:,0]>0
                end=ts[i][k]-3*tr.DAY-(n-z[k,0])*tr.DAY
                assert (end<=ts[i][k]-3*tr.DAY).all()
                unique,uses=np.unique(end,return_counts=True)
                direction=np.unique(np.c_[end,z[k,1]],axis=0)
                return dict(origin_count=int(k.sum()),distinct_closes=int(len(unique)),distinct_close_and_direction=int(len(direction)),
                    max_origins_for_same_close=int(uses.max(initial=0)),dates_with_both_directions=int(len(direction)-len(unique)))
            item[n]={"actual":count(p),"delayed":count(q)}
        out[name]={"n":len(i),"counts":item}
    return dict(result=out,fit=False,reference_sha256=m["base"])
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
