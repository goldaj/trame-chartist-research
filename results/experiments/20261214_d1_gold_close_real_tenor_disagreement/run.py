from pathlib import Path
import xml.etree.ElementTree as ET
from datetime import datetime,timezone
from decimal import Decimal
import sys,hashlib,json
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
D=86400
NS='http://schemas.microsoft.com/ado/2007/08/dataservices'
def sha(p,x):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==x
def data(path,prefix):
    grid={}
    for q in ET.parse(path).getroot().iter():
        if not q.tag.endswith("}properties"):continue
        txt=q.findtext("{"+NS+"}NEW_DATE");assert txt
        day=int(datetime.fromisoformat(txt[:10]+'T00:00:00+00:00').timestamp())
        assert B(2021)<=day<B(2022)
        if day>=B(2021,12):continue
        vals=[q.findtext("{"+NS+"}"+prefix+f"_{m}YEAR") for m in (5,10,30)]
        if any(not x for x in vals):continue
        z=[100*Decimal(x) for x in vals];assert all(x==int(x) for x in z)
        assert day not in grid
        grid[day]=np.array(z,dtype=int)
    return grid
def forward(z):return 2*z[1]-z[0]
assert forward([-1,1,0])==3 and forward([1,-1,0])==-3
import csv,zipfile,io
PINS={"PAXGUSDT-1h-2021-01.zip":"9d9462fc31d39c3c37bfee5f2ab75ebca2c8df8b5fb606de41907e6e1a9ed6c9","PAXGUSDT-1h-2021-02.zip":"224ee3cc6e41918ed4dec3620f7b1ba6f09019f35fa5c35771493cffd5226aee","PAXGUSDT-1h-2021-03.zip":"f43b03b27efa870787a602c199ddd96f0acf79b8d95a22dfcd279a4beb593068","PAXGUSDT-1h-2021-04.zip":"edc247ee04c71a8fc882933f2e8fe893d1779ee13a4a942c4ffbde7df99fb74e","PAXGUSDT-1h-2021-05.zip":"4936aac26f2eef65362ff6869572e45eb68da5f473538f489bc8e639cf1b9d28","PAXGUSDT-1h-2021-06.zip":"89da355972c3e924c2b10d05fba974d526d2fdfcd3351f79847a64eb07ac5184","PAXGUSDT-1h-2021-07.zip":"ddfb07d32e78b23550c0937dcdc3f10555ef8aec75645d24f593d49fe2e74489","PAXGUSDT-1h-2021-08.zip":"6049f6e8020479b2f1937b60e6300ff60d0bb2f0faa9df32bf2fffb6d977b81e","PAXGUSDT-1h-2021-09.zip":"5da61a93e0714e4a459a0cd5c638a974ecb0c611f90cca27245820bb5ff6731a","PAXGUSDT-1h-2021-10.zip":"7fa3da87cf22e5d3d1d147a7a7707776c86a62d917cee054c9034f6d46495764","PAXGUSDT-1h-2021-11.zip":"709e004a831d36f67a624b11b99a9e2b63de9c31bb6797fa93fbaf08e05e011f","PAXGUSDT-1h-2021-12.zip":"ef793b66b2ec4b1571295d10842783db186714f3366b4d9b42595930bd288106"}
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def grid_zips(path,ticker):
    T={};bad=0;prev=0
    for name,h in sorted(PINS.items()):
        if not name.startswith(ticker+"-"):continue
        p=Path(path)/name;verify(p,h);m=int(name[-6:-4]);lo=B(2021,m);hi=B(2021,m+1) if m<12 else B(2022)
        with zipfile.ZipFile(p) as z, io.TextIOWrapper(z.open(name.removesuffix(".zip")+".csv")) as f:
            for r in csv.reader(f):
                t=int(r[0]);assert t%3600000==0 and lo<=t//1000<hi and t>prev;prev=t
                if int(r[6])!=t+3599999:bad+=1;continue
                T[t//1000+3600]=Decimal(r[4])
    return T,bad
def sgn(a,b):return int(a>b)-int(a<b)

def main(real,gold,ref):
    sha(real,"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004")
    sha(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    h=3600;target_gap=86400;block=7
    q=data(real,"TC");k=sorted(q);ev={}
    for a,b in zip(k,k[1:]):
        if b-a>4*D:continue
        L=b+D+6*3600
        assert L>b and L%3600==0
        x,y,z=map(int,q[b]-q[a]);outer=4*x+z
        if y*outer<0:ev[L]=(sgn(y,0),sgn(outer,0))
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022))
        t,y,prior,p=(g[z][use] for z in ("t","y","prior","additive"))
    assert len(t)==365 and (t%target_gap==0).all()
    orig=t-target_gap
    times=np.array(sorted(ev))
    idx=np.searchsorted(times,orig,side="right")-1
    j=np.maximum(idx,0);elapsed=orig-times[j]
    mask=(idx>=0)&(elapsed<D)
    assert np.all(elapsed[mask]>=0)
    G,bad=grid_zips(gold,"PAXGUSDT");F=np.zeros((len(t),4),int)
    for i,origin in enumerate(orig):
        e=int(origin)-3600
        mask[i] &= all(x in G for x in (e,e-D,e-2*D))
        if mask[i]:
            a,b=ev[times[j[i]]];assert a==-b
            F[i]=[sgn(G[e],G[e-D]),sgn(G[e-D],G[e-2*D]),-a,-b]
    M=t>=B(2021,7);A=~M
    y=y.astype(bool);base=p>prior
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    ym=y[M];bm=base[M];n=len(ym)
    train_cert=len(set(j[A&mask]))
    out=dict(n=n,train_n=int(A.sum()),events=len(ev),eligible_train=int(mask[A].sum()),eligible_monitor=int(mask[M].sum()),cert_train=train_cert,cert_monitor=len(set(j[M&mask])),baseline=score(ym,bm),noncanonical=bad,arms={})
    if train_cert<8:print(json.dumps(out,indent=2));return
    rng=np.random.default_rng(911);b=block
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    assert (w0>0).all() and (w1>0).all()
    for r,key in enumerate(("paxg","paxg_delayed","ten_only","outer_only")):
        x=F[:,r]
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*x>prior)[A]),abs(a),a))
        q=(p+coeff*x>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][key]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(x[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
