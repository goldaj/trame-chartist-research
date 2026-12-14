from pathlib import Path
import hashlib,json,sys,numpy as np

REFS={'H':('exotic54','exotic','cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',3600),
      'D':('daily39','daily','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',86400)}
REG='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()

from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

START=int(np.datetime64('2019-01-01','s').astype(int))
def cluster(bits):
    groups=[];rep=[]
    for i,b in enumerate(bits):
        match=None; bi=0; bu=1
        for j,r in enumerate(rep):
            k=(r&b).bit_count(); u=(r|b).bit_count()
            if u and 5*k>=4*u and (match is None or k*bu>bi*u):
                match=j;bi=k;bu=u
        if match is None:groups.append([i]);rep.append(b)
        else:groups[match].append(i)
    return groups
def fixture():
    assert cluster([31,15,32,0])==[[0,1],[2],[3]]
    assert cluster([15,31,16])==[[0,1],[2]]
def run(root,h,data,admitted,manual,static):
    folder,prefix,key,digest,horizon=REFS[h]
    f=root/folder/'private_predictions.npz';assert sha(f)==digest
    with np.load(f,allow_pickle=False) as Z:
        t=Z['t'].astype('int64')
        assert t.ndim==1 and t.max()<1640995200 and np.all(np.diff(t)>0)
        B=Z[key]; p=Z['prior']
    b=B>p;o=t-horizon;keep=o>=START;warm=t<o[keep].min()
    assert np.all(t[warm]<o[keep].min()) and not np.any(warm&keep)
    def sig(v):return np.packbits(v[warm]).tobytes()
    seen={sig(b),sig(~b)}; votes=[];ids=[]
    for row in sorted(data['candidates'],key=lambda x:x['id']):
        j=row['id'];i=str(j)
        if j not in admitted:continue
        spec=manual.get(i) or static[i]
        k=root/f'{prefix}{j:02d}'/'a/private_predictions.npz'
        assert k.stat().st_size==row['bytes'] and sha(k)==row['sha256']
        with np.load(k,allow_pickle=False) as D:
            assert np.array_equal(D['t'],t) and np.array_equal(D['base'],B) and np.array_equal(D['prior'],p)
            q=D['cross'];adj=D['adjustable'];T=D[spec['key']]
        assert q.shape==adj.shape==T.shape==b.shape and adj.dtype==np.bool_
        assert np.isfinite(q).all() and np.isfinite(T).all()
        v=np.where(adj,q>T,b)
        if v[warm].min()==v[warm].max() or sig(v) in seen:continue
        seen.update((sig(v),sig(~v)));votes.append(v);ids.append(j)
    V=np.stack(votes); D=V!=b;n=D.sum(axis=0);eligible=n>0
    G=cluster([int.from_bytes(sig(x),'little') for x in D])
    M=np.stack([D[l].mean(axis=0) for l in G])
    FS=M.mean(axis=0);MS=D.mean(axis=0)
    family=np.argmax(M,axis=0)
    chosen=np.full(len(b),-1)
    for k,g in enumerate(G):
        ix=np.flatnonzero((family==k)&eligible)
        if not len(ix):continue
        assert np.all(D[g][:,ix].any(axis=0))
        chosen[ix]=np.asarray(g)[np.argmax(D[g][:,ix],axis=0)]
    with np.load(f,allow_pickle=False) as Z:y=Z['y'].astype(bool)
    Y=y[keep];truth=b[keep]==Y
    w=.5/np.bincount(Y.astype(int),minlength=2)[Y.astype(int)]
    fit=warm&eligible;ix=keep&eligible
    wt=.5*warm.sum()/np.bincount(y[warm].astype(int),minlength=2)[y[fit].astype(int)]
    g=np.unique(o[keep].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(flip):
        assert np.all(~flip|eligible)
        d=((b[keep]^flip[keep])==Y).astype(int)-truth.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        pick=np.where(flip[keep],chosen[keep],-1)
        return dict(ba=float(w@truth+w@d),changes=int((d!=0).sum()),repairs=int((d>0).sum()),harms=int((d<0).sum()),
            switches=int(np.sum(pick[1:]!=pick[:-1])),ci=np.quantile(.5*(sums[:,boot].sum(-1)/den[:,boot].sum(-1)).sum(axis=0),[.025,.975]).tolist())
    out=dict(n=len(Y),train=int(warm.sum()),train_dissent=int(fit.sum()),groups=len(G),arms=len(V),max_group=max(map(len,G)),
             oracle=float(w@(truth|eligible[keep])),ref=float(w@truth),majority_members=assess(MS>.5),majority_families=assess(FS>.5),
             majority_difference=int(((FS[keep]>.5)!=(MS[keep]>.5)).sum()),fit={})
    X=np.column_stack([b,np.abs(B-p)])
    computed={}
    for name,F in [('baseline_margin',X),('member_fraction',np.column_stack([X,MS])),('family_fraction',np.column_stack([X,FS]))]:
        mod=make_pipeline(StandardScaler(),LogisticRegression(C=1.,max_iter=1000))
        mod.fit(F[fit],(~(b==y))[fit],logisticregression__sample_weight=wt)
        flip=np.zeros(len(y),dtype=bool)
        flip[ix]=mod.predict_proba(F[ix])[:,1]>.5
        out['fit'][name]=assess(flip)
        computed[name]=flip
    out["fit_family_member_difference"]=int(np.sum((computed["family_fraction"]!=computed["member_fraction"]) & keep))
    return out

if __name__=='__main__':
    fixture()
    root,reg,cover,rawm,raws=map(Path,sys.argv[1:])
    assert sha(reg)==REG
    R,C,M,S=[json.loads(p.read_bytes()) for p in (reg,cover,rawm,raws)]
    print(json.dumps({h:run(root,h,R[h],set(C[h]['admitted_ids']),M[h],S[h]['mapping']) for h in ('H','D')},indent=2,allow_nan=False))
