from pathlib import Path
import hashlib,json,sys,csv,zipfile,io
import numpy as np
from sklearn.linear_model import LogisticRegression

REFS={'H':('exotic54','exotic','cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',3600),
      'D':('daily39','daily','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',86400)}
START=1546300800
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def rank(arr,learn):
    s=np.sort(arr[learn])
    return np.searchsorted(s,arr,side='right')/len(s)
LOW=1483228800
HIGH=1640995200
def read_market(path):
    out={}; files=[];bad=0; raw=0
    for f in sorted(path.glob("BTCUSDT-1h-20??-??.zip")):
       year=int(f.name.split("-")[2])
       if year not in range(2017,2022):continue
       digest,name=Path(str(f)+".CHECKSUM").read_text().split()
       assert name==f.name and sha(f)==digest
       files.append((f.name,digest))
       with zipfile.ZipFile(f) as z:
          assert len(z.namelist())==1
          reader=csv.reader(io.TextIOWrapper(z.open(z.namelist()[0])))
          for row in reader:
             if row[0]=="open_time":continue
             raw+=1
             t=int(row[0]); end=int(row[6])
             if not (LOW*1000<=t<HIGH*1000 and t%3600000==0 and end==t+3599999):
                bad+=1;continue
             k=t//1000
             assert k not in out
             out[k]=(float(row[5]),int(row[8]))
    assert len(files)>=48
    return out,dict(files=files,rejected=bad,rows=raw)
def get_features(T,h,data):
    if h=='D':
       days={}
       for at in T:
          day=int(at)-86400
          for j in range(7):
             anchor=day-j*86400
             if anchor in days:continue
             g=[data.get(k) for k in range(anchor,anchor+23*3600,3600)]
             days[anchor]=None if any(x is None for x in g) else np.sum(g,axis=0)
       cuts=T-86400
    else:
       days=data;cuts=T-7200
    x=np.full((len(T),3),np.nan)
    for i,cut in enumerate(cuts):
       g=[days.get(int(cut)-j*86400) for j in range(7)]
       if any(z is None for z in g):continue
       v=np.asarray(g,dtype=float)
       if np.any(v<=0):continue
       q=np.column_stack([v[:,0],v[:,1],v[:,0]/v[:,1]])
       x[i]=np.log(q[0]/np.median(q[1:],axis=0))
    return x
def run(root,h,M,D,data):
    folder,stem,k,dig,step=REFS[h]
    f=root/folder/'private_predictions.npz';assert sha(f)==dig
    with np.load(f) as z:
       t=z['t'];assert (t<1640995200).all() and np.all(np.diff(t)>0)
       B,p=z[k],z['prior']
    b=B>p; warm=t<START; ev=t-step>=START
    assert not np.any(warm&ev)
    VXN=get_features(t-step,h,data)
    have=np.isfinite(VXN).all(axis=1)
    warm_full=warm.copy()
    ev_total=int(ev.sum()); warm&=have;ev&=have
    known={np.packbits(b[warm_full]).tobytes(),np.packbits(~b[warm_full]).tobytes()}
    masks=[];used=[]
    for row in sorted(M['candidates'],key=lambda x:x['id']):
       i=row['id']; spec=D.get(str(i))
       if not spec:continue
       f=root/f'{stem}{i:02d}'/'a/private_predictions.npz'
       assert sha(f)==row['sha256']
       with np.load(f) as z:
          assert np.array_equal(t,z['t']) and np.array_equal(B,z['base']) and np.array_equal(p,z['prior'])
          a=z['adjustable'];margin=z['cross']-z[spec['key']]
       v=np.where(a,margin>0,b);v0=v[warm_full]
       m=np.packbits(v0).tobytes()
       if m in known or v0.min()==v0.max() or not (a&warm_full&(margin!=0)).any():continue
       known.update((m,np.packbits(~v0).tobytes()))
       flip=v!=b; masks.append(flip)
       used.append(i)
    V=np.stack(masks)
    eligibility=V.any(axis=0)
    fit=warm&eligibility; test=ev&eligibility
    key=(1<<np.arange(len(V),dtype=int))@V.astype(int)+b.astype(int)*(1<<len(V))
    cats=np.unique(key[fit]); X=(key[:,None]==cats[None,:]).astype(float)
    with np.load(root/folder/'private_predictions.npz') as z:y=z['y'].astype(bool)
    e=b!=y; trainweight=(.5*warm.sum()/np.bincount(y[warm].astype(int),minlength=2))[y.astype(int)]
    Y=y[ev]; w=(.5/np.bincount(Y.astype(int),minlength=2))[Y.astype(int)]
    wg=np.zeros(len(t));wg[ev]=w
    ref=(~e[ev])@w
    g=np.unique((t[ev]-step).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    blocks=np.random.default_rng(20261214).integers(g.max()+1,size=(2048,g.max()+1))
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    out=dict(n=len(Y),monitor_missing=ev_total-len(Y),fit=int(fit.sum()),eligible=int(test.sum()),reference=float(ref),used=used,arms={})
    for name,extra in (("signature",[]),("volume",[VXN[:,0]]),("count",[VXN[:,1]]),("volume_count",[VXN[:,0],VXN[:,1]]),("size",[VXN[:,2]])):
       A=np.column_stack([X,*extra])
       model=LogisticRegression(C=1,max_iter=500,tol=1e-8).fit(A[fit],e[fit],sample_weight=trainweight[fit])
       assert model.n_iter_[0]<500
       pp=model.predict_proba(A[test])[:,1]
       flip=np.zeros(len(t),bool);flip[test]=pp>.5
       d=((b[ev]^flip[ev])==Y).astype(int)-(b[ev]==Y).astype(int)
       accum=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
       ci=np.quantile(.5*(accum[:,blocks].sum(axis=-1)/den[:,blocks].sum(axis=-1)).sum(axis=0),[.025,.975])
       out['arms'][name]=dict(ba=float(ref+w@d),rep=int(sum(d>0)),harm=int(sum(d<0)),ci=ci.tolist(),brier=float(np.average((pp-e[test])**2,weights=wg[test])))
    return out
assert np.array_equal(rank(np.array([-1,1,1,3]),np.array([False,True,True,False])),[0,1,1,1])
root,reg,maps,market=map(Path,sys.argv[1:])
assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
data,metadata=read_market(market)
print(json.dumps(dict(metrics={h:run(root,h,M[h],D[h],data) for h in REFS},sources=metadata),allow_nan=False))
