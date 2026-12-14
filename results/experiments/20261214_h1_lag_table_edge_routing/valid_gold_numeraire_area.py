from datetime import datetime,timezone
from pathlib import Path
import numpy as np,zipfile,io,csv,hashlib,sys,json
def dt(m):return int(datetime(2021+(m==13),1 if m==13 else m,1,tzinfo=timezone.utc).timestamp())
def load(ticker,dirs):
    Z={}
    for m in range(1,13):
        f=f'{ticker}-1h-2021-{m:02}.zip'
        p=next(x/f for x in dirs if (x/f).exists())
        sha=Path(str(p)+'.CHECKSUM').read_text().split()[0]
        assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
        with zipfile.ZipFile(p) as z,io.TextIOWrapper(z.open(f.replace('.zip','.csv'))) as r:
            for a in csv.reader(r):
                t=int(a[0]);assert dt(m)<=t//1000<dt(m+1) and t%3600000==0
                end=t//1000+3600
                if end>=dt(13) or int(a[6])!=t+3599999:continue
                assert end not in Z
                Z[end]=float(a[4])
    return Z
def area(A,B):
    a=np.cumsum(A,axis=1)-A;b=np.cumsum(B,axis=1)-B
    return np.cumsum(a*B-b*A,axis=1)
def emit(A,q):
    inside=np.abs(A)>=q
    m=inside.any(axis=1);i=np.argmax(inside,axis=1)
    return np.where(m,i+1,0),np.where(m,np.sign(A[np.arange(len(A)),i]),0)
def run(dirs):
    GS=[load(s,dirs) for s in ('BTCUSDT','ETHUSDT','PAXGUSDT')]
    T=sorted(set.intersection(*(set(g) for g in GS)))
    G=set(T);W=[t for t in T if all(t-i*3600 in G for i in range(8))]
    X=np.log(np.asarray([[[g[t-i*3600] for i in range(7,-1,-1)] for t in W] for g in GS]))*1e4
    R=np.diff(X,axis=2);A,B,C=R[:, :, 1:];D=R[2,:,:-1];assert np.isfinite(R).all()
    e=area(A,B);n=area(A-C,B-C);l=area(A-D,B-D);eC=area(B,C)-area(A,C)
    assert np.allclose(n,e+eC,atol=1e-8,rtol=0) and np.allclose(A-B,(A-C)-(B-C),atol=1e-10,rtol=0)
    out={}
    for q in (400,1600):
        i,s=emit(e,q);j,r=emit(n,q);k,o=emit(l,q);u,v=emit(eC,q)
        def cmp(i,s,j,r):
            same=(i>0)&(j>0)
            return dict(left=int((i>0).sum()),right=int((j>0).sum()),shared=int(same.sum()),mask_diff=int(np.count_nonzero((i>0)!=(j>0))),
                        sign_changes_share=int(np.count_nonzero(same&(s!=r))),timing_changes_share=int(np.count_nonzero(same&(i!=j))),
                        exact=int(np.count_nonzero(same&(i==j)&(s==r))))
        out[str(q)]=dict(base_vs_paxg=cmp(i,s,j,r),paxg_vs_delayed=cmp(j,r,k,o),paxg_vs_cross_term=cmp(j,r,u,v))
    return dict(n=len(W),name=['BTCUSDT','ETHUSDT','PAXGUSDT'],thresholds=out)
if __name__=='__main__':print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2))
