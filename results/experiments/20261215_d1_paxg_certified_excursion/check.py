import sys, hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
exec(compile(src.decode().split('\ndef token(',1)[0],sys.argv[3],'exec'))
D=24*H
pin={};rejected={}
def read_gold(root,s):
    out={}
    for y,m in [(2020,k) for k in range(9,13)]+[(2021,k) for k in range(1,13)]:
        f=root/f'{s}-1h-{y}-{m:02}.zip';b=f.read_bytes()
        ch=Path(str(f)+'.CHECKSUM').read_text().split()[0].lower()
        assert hashlib.sha256(b).hexdigest()==ch
        pin[f.name]=ch
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            names=[k for k in z.namelist() if k.endswith('.csv')];assert len(names)==1
            for q in csv.reader(io.StringIO(z.read(names[0]).decode())):
                if not q[0].isdigit():continue
                a,c=int(q[0]),int(q[6]);assert a<1000*END
                if a%(H*1000) or c!=a+1000*H-1:
                    rejected[s,y]=rejected.get((s,y),0)+1;continue
                t=(c+1)//1000
                if t>=END:continue
                o,cl,hi,lo=map(float,(q[1],q[4],q[2],q[3]))
                assert t not in out and 0<lo<=min(o,cl)<=max(o,cl)<=hi
                out[t]=(cl,np.log(cl/o),np.log(hi/lo))
    return out
G=read_gold(Path(sys.argv[4]),'PAXGUSDT')
def path_center(x):
    for v in x:
        d=v-x[0]
        if abs(d)>=2:return 1 if d>0 else -1
    return 0
def sense(x,w):
    a=set(range(x[0]-w,x[0]+w+1));e=set()
    for z in x[1:]:
        stay=set()
        for v in a:
            for j in range(z-w,z+w+1):
                d=j-v
                if abs(d)>=2:e.add(1 if d>0 else -1)
                else:stay.add(v)
        a=stay
    if a:e.add(0)
    return next(iter(e)) if len(e)==1 else 0
assert sense([0,3,3,3,3,3,6],1)==1 and sense([0,0,0,0,0,0,3],1)==0
def token(t,b,G):
    bk=list(range(t-24*H,t,H))
    e=list(range(t-49*H,t,H))
    assert e[-1]==t-H and len(e)==49
    if not all(j in b for j in bk) or not all(j in G for j in e):return None
    r=np.array([b[j][0] for j in bk]).reshape(4,6)
    p=np.array([int(G[j][0]+.5)*3 for j in e])
    blocks=[p[i:i+7] for i in range(0,43,6)]
    center=[path_center(x) for x in blocks[4:]]
    cert=[sense(x,1) for x in blocks[4:]]
    assert center==[sense(x,0) for x in blocks[4:]]
    return np.r_[r.sum(1),np.abs(r).sum(1),center,cert,[sense(x,1) for x in blocks[:4]],sum(a!=b for a,b in zip(center,cert))]

z={k*H:(1800+k%8+.4,.002,2) for k in range(1,50)}
t0=50*H
np.testing.assert_equal(token(t0,z,z),token(t0,z,{**z,t0:(9999.,1,1)}))
assert token(t0,z,{k:v for k,v in z.items() if k!=5*H}) is None

b,pins=read()
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t']; o=t-D; y=j['y'].astype(bool); p=j['prior'];base=j['additive']
assert len(t)==1826 and max(t)<END and np.all(o%D==0) and np.all(np.diff(o)>0)
years=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
F=[token(k,b,G) if z>=2020 else None for k,z in zip(o,years)]
ok=np.array([v is not None for v in F]);tr=ok&(years==2020)&(t<1609459200)
X=np.asarray([v if v is not None else np.zeros(21) for v in F]);arms={'TWIN':base}
for k,i in [('returns',[]),('central',range(8,12)),('certified',range(12,16)),('lag',range(16,20))]:
    Z=X[:,[*range(8),*i]]
    sc=StandardScaler().fit(Z[tr]);m=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(Z[tr]),y[tr])
    q=base.copy();a=m.predict_proba(sc.transform(Z[ok]))[:,1]
    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a,1e-9,1-1e-9))-logit(y[tr].mean())))
    arms[k]=q
out={'n_train':int(sum(tr)),'source_pins':pins|pin,'years':{}}
cut=int(np.datetime64('2021-08-26T06:00:00','s').astype(int))
for yr,m in [('year',years==2021),('pre',(years==2021)&(o-H<=cut)),('post',(years==2021)&(o-25*H>=cut))]:
    Y=y[m];th=p[m];hit0=(base[m]>th)==Y
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,W in arms.items():
        w=W[m];hit=(w>th)==Y;d=hit.astype(int)-hit0.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.mean((w-Y)**2)),fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),different_window=int(sum(m&(X[:,20]>0))),changed_blocks=int(X[m,20].sum()),scores=R)
print(json.dumps(out,indent=2))
