from pathlib import Path
import hashlib,json,sys,numpy as np

REFS={'H':('exotic54','exotic','cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',3600),
      'D':('daily39','daily','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',86400)}
REG='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()

def tbl(code,train,err,weights,size):
    return (np.bincount(code[train],weights=(2*err[train].astype(int)-1)*weights[train],minlength=size),
            np.bincount(code[train],minlength=size))
def hamming(m):
    return np.array([[.25**((a^b).bit_count()) for b in range(m)] for a in range(m)])
def fixture():
    H=hamming(8)
    assert H[3,3]==1 and H[3,1]==.25 and H[0,7]==.25**3
    d,n=tbl(np.array([1,1,2,2]),np.array([True,True,True,False]),np.array([True,False,True,False]),np.ones(4),4)
    assert d.tolist()==[0,0,1,0] and n.tolist()==[0,2,1,0]
START=int(np.datetime64('2019-01-01','s').astype(int))
def run(root,h,M,D):
    folder,prefix,key,digest,step=REFS[h]
    f=root/folder/'private_predictions.npz'
    assert sha(f)==digest
    with np.load(f,allow_pickle=False) as g:
        t=g['t'].astype('int64')
        assert t.ndim==1 and t.max()<1640995200 and np.all(np.diff(t)>0)
        B=g[key]; p=g['prior']
    b=B>p; o=t-step; keep=o>=START; warm=t<o[keep].min()
    assert np.all(t[warm]<o[keep].min()) and not np.any(warm&keep)
    keys={np.packbits(b[warm]).tobytes()}
    negatives={np.packbits(~b[warm]).tobytes()}
    votes=[];active=[];used=[];rejected=[]
    for row in M['candidates']:
        j=row['id'];q=D.get(str(j))
        if q is None:continue
        z=root/f'{prefix}{j:02d}'/'a/private_predictions.npz'
        assert z.stat().st_size==row['bytes'] and sha(z)==row['sha256']
        with np.load(z,allow_pickle=False) as g:
            assert np.array_equal(g['t'],t) and np.array_equal(g['base'],B) and np.array_equal(g['prior'],p)
            delta=g['cross']-g[q["key"]]
            a=g['adjustable']; assert a.dtype==np.bool_ and np.isfinite(delta).all()
        v=np.where(a,delta>0,b)
        k=np.packbits(v[warm]).tobytes()
        if k in keys or k in negatives or v[warm].min()==v[warm].max():
            rejected.append(j);continue
        events=a&warm&(delta!=0)
        if not events.any():rejected.append(j);continue
        keys.add(k);negatives.add(np.packbits(~v[warm]).tobytes())
        votes.append(v);active.append(a);used.append(j)
    assert len(used)+len(rejected)==len(D)
    order=np.argsort(used)
    V=np.stack(votes)[order]; A=np.stack(active)[order]; used=np.asarray(used)[order].tolist()
    with np.load(f,allow_pickle=False) as g:y=g['y'].astype(bool)
    dissent=V!=b
    n=dissent.sum(axis=0)
    eligible=n>0
    assert (eligible==np.any(dissent,axis=0)).all() and np.all(~dissent|A)
    Y=y[keep]; base=b[keep]; truth=base==Y
    n0=n[eligible&warm].shape[0]
    wt=(.5*warm.sum()/np.bincount(y[warm].astype(int),minlength=2))[y.astype(int)]
    w=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    g=np.unique(o[keep].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(flip):
        assert np.all(~flip|eligible)
        d=((b[keep]^flip[keep])==Y).astype(int)-truth.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        return dict(ba=float(w@truth+w@d),changes=int((d!=0).sum()),repairs=int((d>0).sum()),
            harms=int((d<0).sum()),ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    out=dict(n=len(Y),train_eligible=n0,experts=used,excluded=rejected,ref=float(w@truth),
             oracle=float(w@(truth|eligible[keep])),fit={})
    out['majority']=assess(n*2>len(V)+1)
    enc=(1<<np.arange(len(V),dtype=int))@dissent.astype(int)
    m=1<<len(V);k=len(V)+1
    key=b.astype(int)*m+enc; countkey=b.astype(int)*k+n
    threshold=16 if h=='H' else 8
    fit=warm&eligible; ev=keep&eligible
    D,N=tbl(key,fit,b!=y,wt,m*2)
    D0,N0=tbl(countkey,fit,b!=y,wt,k*2)
    H=hamming(m); Ds=np.concatenate([H@D[:m],H@D[m:]]); Ns=np.concatenate([H@N[:m],H@N[m:]])
    win=np.argmax(dissent,axis=0)
    for title,K,Dj,Nj in [('exact',key,D,N),('count',countkey,D0,N0),('hamming',key,Ds,Ns)]:
        flip=eligible&(Dj[K]>0)&(Nj[K]>=threshold)
        q=assess(flip); picked=np.where(flip[keep],win[keep],-1)
        q['switches']=int(np.sum(picked[1:]!=picked[:-1]))
        q['n_eligible_with_mass']=int((ev&(Nj[K]>=threshold)).sum())
        out['fit'][title]=q
    W=np.zeros(len(y));W[keep]=w
    out['signature_counts']=dict(train=int(np.unique(key[fit]).size),monitor=int(np.unique(key[ev]).size),
         eligible=int(ev.sum()),seen=int((ev&(N[key]>0)).sum()),repeated=int((ev&(N[key]>=threshold)).sum()))
    for name,keyj,size in [('exact',key,2*m),('count',countkey,2*k)]:
        d0,_=tbl(keyj,ev,b!=y,W,size)
        out['oracle_'+name]=float(w@truth+np.maximum(d0,0).sum())
    return out

if __name__=='__main__':
    fixture()
    root,reg,maps=map(Path,sys.argv[1:])
    assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
    M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
    print(json.dumps({h:run(root,h,M[h],D[h]) for h in REFS},indent=2,allow_nan=False))
