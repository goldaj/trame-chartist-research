from pathlib import Path
import hashlib,json,sys,numpy as np

REFS={'H':('exotic54','exotic','cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',3600),
      'D':('daily39','daily','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',86400)}
REG='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()

def route(t,step,b,y,V,wt,half,context=False,freeze=None):
    rows=2 if context else 1
    C=np.zeros((rows,len(V)));N=C.copy();out=np.full(len(t),-1)
    j=0; last=t[0]; frozen=None
    for i,origin in enumerate(t-step):
        while j<len(t) and t[j]<origin:
            dec=2**(-(t[j]-last)/(half*step))
            C*=dec;N*=dec
            row=int(b[j]) if context else 0
            d=V[:,j]!=b[j]
            C[row]+=d*(1. if y[j]!=b[j] else -1.)*wt[int(y[j])]
            N[row]+=d
            last=t[j];j+=1
        assert j==0 or t[j-1]<origin
        r=int(b[i]) if context else 0
        dec=2**(-max(0,origin-last)/(half*step))
        s=(C[r]*dec)/(N[r]*dec+8.)
        if freeze is not None and origin>=freeze:
            if frozen is None:frozen=s.copy()
            s=frozen
        q=np.where(V[:,i]!=b[i],s,-np.inf)
        k=int(np.argmax(q))
        if q[k]>0:out[i]=k
    return out

def fixture():
    t=np.arange(1,11)
    b=np.zeros(10,dtype=bool);V=np.ones((1,10),dtype=bool)
    y=b.copy();y[0]=True
    out=route(t,1,b,y,V,np.ones(2),8)
    assert out[:3].tolist()==[-1,-1,0]
    yy=y.copy();yy[5:]=True
    assert np.array_equal(out[:7],route(t,1,b,yy,V,np.ones(2),8)[:7])
    assert np.array_equal(out[:7],route(t[:7],1,b[:7],y[:7],V[:,:7],np.ones(2),8))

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
    wt=.5*len(y[warm]) / np.bincount(y[warm].astype(int),minlength=2)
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
    for title,half,ctx,frozen in [('G32',32,False,None),('G8',8,False,None),('BY32',32,True,None),('STATIC32',32,False,o[keep].min())]:
        j=route(t,step,b,y,V,wt,half,ctx,frozen)
        K=j[keep]
        q=assess(j>=0)
        q['switches']=int(np.sum(K[1:]!=K[:-1]))
        q['chosen_experts']={u:int(np.sum(K==k)) for k,u in enumerate(used)}
        out['fit'][title]=q
    return out

if __name__=='__main__':
    fixture()
    root,reg,maps=map(Path,sys.argv[1:])
    assert sha(reg)=='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
    M,D=(json.loads(p.read_bytes()) for p in (reg,maps))
    print(json.dumps({h:run(root,h,M[h],D[h]) for h in REFS},indent=2,allow_nan=False))
