from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np
import hashlib,sys,json
H=3600
def y0(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def check(f,h):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
def sig(x):return 1/(1+np.exp(-x))
import csv,zipfile,io
def features(s):
    v=np.asarray([u[2] for u in s[3:]])
    r=np.sign(s[-1][1]-s[3][0]); side=np.sign(v)
    arm=side[0] if np.all(side==side[0]) and side[0]==-r and r else 0
    return [arm*abs(v).mean(),arm,r,v.mean(),(sum(u[2] for u in s[:3])/3) if arm else 0.]
assert features([(1,1,-.2)]*3+[(2,1,.3)]*3)==[.3,1.,-1.,.3,-.20000000000000004]
assert features([(1,1,0.)]*3+[(2,1,-.3)]*3)[:2]==[0,0]
def measure(t,y,a,b,p,q):
    E=np.column_stack(((~a&b)&~y,(a&~b)&~y,(~a&b)&y,(a&~b)&y))
    # a and b are correctness indicators rather than direction.
    r=E.sum(axis=0);n=np.array([(~y).sum(),y.sum()])
    effect=lambda r,n:50*((r[...,0]-r[...,1])/n[...,0]+(r[...,2]-r[...,3])/n[...,1])
    _,g=np.unique((t-4*24*H)//(168*H),return_inverse=True)
    sums=np.stack([np.bincount(g,weights=x,minlength=g.max()+1) for x in [*E.T,~y,y]],axis=1)
    rng=np.random.default_rng(17);z=sums[rng.integers(0,len(sums),size=(999,len(sums)))].sum(axis=1)
    CI=np.quantile(effect(z[:,:4],z[:,4:]),[.025,.975])
    ba=lambda a:50*(a[y].mean()+a[~y].mean())
    return dict(n=len(t),cut=ba(a),arm=ba(b),delta=float(effect(r,n)),CI95=CI.tolist(),repair_harm_by_negative_positive_class=r.tolist(),relative_brier_delta=float(np.mean((q-y)**2-(p-y)**2)))
def main(directory,base,index):
    root=Path(directory);files=sorted(root.glob('ETHBTC-1h-202[01]-*.zip.CHECKSUM'))
    assert len(files)==24 and hashlib.sha256(b''.join(x.read_bytes() for x in files)).hexdigest()=='bfde2dc009fd0e9b4b305abb10094818c52aa548347160ee8a13bb14c870047f'
    check(base,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
    A={};dropped=0
    for f in files:
        p=root/f.stem;check(p,f.read_text().split()[0])
        with zipfile.ZipFile(p) as z, z.open(z.namelist()[0]) as b:
            for r in csv.reader(io.TextIOWrapper(b)):
                ms=int(r[0]); end=int(r[6]); V,B=(float(r[k]) for k in (5,9))
                if end-ms!=H*1000-1 or ms%(H*1000)!=0 or V<=0 or not 0<=B<=V:
                    dropped+=1;continue
                t=(end+1)//1000; assert y0(2020)<t<=y0(2022) and t not in A
                o,c,V,B=(float(r[k]) for k in (1,4,5,9));assert V>0 and 0<=B<=V
                A[t]=(o,c,V,B)
    check(index,'3b4d82d37097647047c15f90980872359fdfc4b4b933d82f728eb50cb2434d29')
    with np.load(base,allow_pickle=False) as f:t,y,prior,p=(f[k] for k in ('t','y','prior','additive'))
    log=lambda p:np.log(p/(1-p))
    margin=abs(log(p)-log(prior));cutoff=np.quantile(margin[t<y0(2020)],.2)
    assert t.max()<y0(2022)
    keep=t>=y0(2021)
    t,y,prior,p=t[keep],y[keep].astype(bool),prior[keep],p[keep]
    assert np.array_equal(t,np.arange(y0(2021),y0(2022),24*H))
    M=margin[keep]<cutoff; good=(p>prior)==y;w=np.where(y,50/y.sum(),50/(~y).sum())
    times=sorted(int(datetime.fromisoformat(x['nominal_utc']).timestamp()) for x in json.loads(Path(index).read_text())['rows'])
    def tic(o):
        j=np.searchsorted(times,o,side='left')-1
        return j>=0 and 0<o-times[j]<=168*H
    def eth(q):
        o=q-24*H;d=list(range(o-36*H,o,H))
        assert len(d)==36 and d[-1]==o-H
        if not all(x in A for x in d):return False
        V=[A[x] for x in d];s=[]
        for j in range(0,36,6):
            z=V[j:j+6]
            s.append((z[0][0],z[-1][1],2*sum(v[3] for v in z)/sum(v[2] for v in z)-1))
        return bool(features(s)[0])
    out={}
    for lag in (0,168*H):
        B=np.array([tic(q-24*H-lag) for q in t]);C=np.array([eth(q-lag) for q in t])
        I=M.astype(int)+2*B.astype(int)+4*C.astype(int)
        assert np.all((I>0)==(M|B|C))
        def one(m):
            n=int(m.sum());e=m&~good;mass=float(w@e);base=float(w@good)
            return dict(n=n,errors=[int((e&~y).sum()),int((e&y).sum())],mass=mass,ceiling=base+mass,
                        required_share=(60-base)/mass if mass>0 else None)
        out[lag]=dict(base=float(w@good),parts={i:one(I==i) for i in range(8)},
                candidates={n:one(x) for n,x in [('margin',M),('tic',B),('eth',C),('all',I>0),('tic_or_eth_outside_margin',~M&(B|C)),('tic_and_eth',B&C)]})
    print(json.dumps(out,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
