from pathlib import Path
import hashlib,json,sys,numpy as np

REFS={'H':('exotic54','exotic','cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',3600),
      'D':('daily39','daily','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',86400)}
REG='872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e'
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()

def assess(seq,b,y,t,h):
    known={np.packbits(b).tobytes()}
    reverse={np.packbits(~b).tobytes()}
    votes=[b]
    omit={"duplicates":0,"constant":0,"exact_opposites":0}
    for v in seq:
        key=np.packbits(v).tobytes()
        if v.min()==v.max(): omit["constant"]+=1
        elif key in known: omit["duplicates"]+=1
        elif key in reverse: omit["exact_opposites"]+=1
        else:
            known.add(key)
            reverse.add(np.packbits(~v).tobytes())
            votes.append(v)
    V=np.stack(votes)
    target=V==y
    w=.5/np.bincount(y.astype(int),minlength=2)[y.astype(int)]
    correct=target.any(axis=0)
    repair=correct&(b!=y)
    flips=(V!=b).any(axis=0)
    assert np.array_equal(repair,flips&(b!=y))
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)
    now=(t//3600%24) if h=='H' else ((t//86400+3)%7)
    _,g=np.unique(np.column_stack([yr,now,b]),axis=0,return_inverse=True)
    locs=[np.flatnonzero(g==i) for i in np.unique(g)]
    rng=np.random.default_rng(20261214)
    v=V.sum(axis=0)*2-len(V)
    lead=np.where(v==0,b,v>0)
    hit_weights=w*(b!=y)
    blind=[]
    for _ in range(64):
        blind.append(float(w@(b==y)+sum(hit_weights[i]@rng.permutation(flips[i]) for i in locs)))
    return dict(committee=int(len(V)),excluded=omit,oracle=float(w@correct),majority=float(w@(lead==y)),
                repairs=int(repair.sum()),misses_common=int((~correct).sum()),opportunities=int(flips.sum()),
                placebo=np.quantile(blind,[.025,.5,.975]).tolist(),years={int(a+1970):float(np.mean(
                    [correct[(yr==a)&(y==k)].mean() for k in (False,True)]))
                    if len(np.unique(y[yr==a]))==2 else None for a in np.unique(yr)})

def run(root,h,data,admitted,manual,static):
    folder,prefix,key,digest,horizon=REFS[h]
    f=root/folder/'private_predictions.npz'
    assert sha(f)==digest
    with np.load(f,allow_pickle=False) as Z:
        t=Z['t'].astype('int64')
        assert t.ndim==1 and t.max()<1640995200 and np.all(np.diff(t)>0)
        B=Z[key]; p=Z['prior']; y=Z['y'].astype(bool)
    b=B>p
    pools=[[],[],[]]
    tally={'admitted':0,'raw_mask_disagreements':0,'raw_mask_branches':0,
           'threshold_disagreements':0,'threshold_branches':0,'raw_mask_nonnative_branches':[]}
    for row in data['candidates']:
        j=row['id'];i=str(j)
        if j not in admitted:continue
        spec=manual.get(i) or static[i]
        f=root/f'{prefix}{j:02d}'/'a/private_predictions.npz'
        assert f.stat().st_size==row['bytes'] and sha(f)==row['sha256']
        with np.load(f,allow_pickle=False) as D:
            assert np.array_equal(D['t'],t)
            assert np.array_equal(D['y'],y) and np.array_equal(D['base'],B) and np.array_equal(D['prior'],p)
            q=D['cross'];adj=D['adjustable'];T=D[spec['key']]
        assert q.shape==adj.shape==T.shape==b.shape and adj.dtype==np.bool_
        assert np.isfinite(q).all() and np.isfinite(T).all()
        raw=q>T
        n=np.where(adj,raw,b)
        c=np.where(adj,q>p,b)
        g=int((raw!=n).sum()); s=int((n!=c).sum())
        tally['admitted']+=1
        tally['raw_mask_disagreements']+=g; tally['raw_mask_branches']+=int(g>0)
        if g:tally['raw_mask_nonnative_branches'].append([j,g])
        tally['threshold_disagreements']+=s; tally['threshold_branches']+=int(s>0)
        for pool,v in zip(pools,(n,c,raw)):pool.append(v)
    assert len(pools[0])==len(admitted)
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    return dict(n=len(t),reference=float(w@(b==y)),tally=tally,
        **{k:assess(v,b,y,t-horizon,h) for k,v in zip(('native_mask','common_mask','native_raw'),pools)})

if __name__=='__main__':
    root,reg,cover,rawm,raws=map(Path,sys.argv[1:])
    assert sha(reg)==REG
    R,C,M,S=[json.loads(p.read_bytes()) for p in (reg,cover,rawm,raws)]
    print(json.dumps({h:run(root,h,R[h],set(C[h]['admitted_ids']),M[h],S[h]['mapping']) for h in ('H','D')},indent=2,allow_nan=False))
