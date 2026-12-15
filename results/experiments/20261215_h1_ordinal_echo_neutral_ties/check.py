from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
def read_word(x,arm):
    left,right=np.triu_indices(4,1)
    def sig(a):return np.sign(a[...,left]-a[...,right])
    query=x[:,6,::-1] if arm=="mirror" else x[:,6]
    ds=np.sum(sig(x[:,[0,2,4]])!=sig(query)[:,None,:],axis=-1)
    pick=2-np.argmin(ds[:,::-1],axis=1)
    md=ds[np.arange(len(x)),pick]
    used=(pick+1)%3 if arm=="wrong" else pick
    r=x[:,[1,3,5]].sum(2)
    return np.c_[x[:,6].sum(1),r.mean(1),r[np.arange(len(x)),used],md/6],pick
def refinement(x,mode):
    left,right=np.triu_indices(4,1)
    def sig(a):return np.sign(a[...,left]-a[...,right])
    mismatch=(sig(x[:,[0,2,4]])!=sig(x[:,6])[:,None,:])
    ds=mismatch.sum(-1);md=ds.min(1); current=ds==md[:,None]
    recent=2-np.argmin(ds[:,::-1],axis=1)
    r=x[:,[1,3,5]].sum(2)
    if mode=='neutral':
        selected_value=(r*current).sum(1)/current.sum(1)
        changes=(current.sum(1)>1)
    else:
        mask=(right-left==1) if mode=='adjacents' else (right-left!=1)
        secondary=mismatch[:,:,mask].sum(-1)
        rank=4*ds+secondary
        chosen=2-np.argmin(rank[:,::-1],axis=1)
        assert np.array_equal(ds[np.arange(len(x)),chosen],md)
        selected_value=r[np.arange(len(x)),chosen]
        changes=chosen!=recent
        current=rank==rank.min(1)[:,None]
    return np.c_[x[:,6].sum(1),r.mean(1),selected_value,md/6],current,changes
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def ci(y,d,t):
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    a=np.array([[((m==j)&y).sum(),((m==j)&~y).sum(),d[(m==j)&y].sum(),d[(m==j)&~y].sum()] for j in np.unique(m)])
    s=a[np.random.default_rng(20261212).integers(len(a),size=(2000,len(a)))].sum(1)
    return list(np.quantile(50*(s[:,2]/s[:,0]+s[:,3]/s[:,1]),[.025,.975]))
def go():
    x=np.array([[[1,2,3,4],[1,1,1,1],[4,3,2,1],[2,2,2,2],
                 [1,3,2,4],[3,3,3,3],[1,2,3,4]]],float)
    assert read_word(x,"real")[1][0]==0 and read_word(x,"mirror")[1][0]==1
    assert read_word(x,"wrong")[0][0,2]==8 and read_word(x,"real")[0][0,2]==4
    x[:,2]=x[:,0]
    # Two equal donor words; their historical follow-ups sum to 4 and 8.
    assert refinement(x,"neutral")[0][0,2]==6
    assert refinement(x,"adjacents")[0][0,2]==8
    c,a=read('H1',Path('input'),H)
    mask=c<stamp(2022); c,a=c[mask],a[mask]
    assert c.max()<stamp(2022)
    s=sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert s=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    f=Path('exotic54/private_predictions.npz'); h=sha256(f.read_bytes()).hexdigest()
    assert h=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f) as p:t,y,q,pr=[p[k] for k in ('t','y','cut','prior')]
    y=y.astype(bool); sel=t>=stamp(2017);t,y,q,pr=t[sel],y[sel],q[sel],pr[sel]
    assert len(t)==43800 and t.max()<stamp(2022)
    w=t[:,None]-H*np.arange(29,1,-1);assert np.all(w<t[:,None]-H)
    j=np.clip(np.searchsorted(c,w),0,len(c)-1)
    r=np.log(a[j,3]/a[j,0]).reshape(-1,7,4)
    ok=(c[j]==w).all(1)&np.isfinite(r).all((1,2))
    z,k=read_word(r,"real")
    for n in np.flatnonzero(ok)[:16]:
        row=np.searchsorted(c,t[n]-H)
        if row<len(c):
            old=a[row,3]; a[row,3]*=10
            updated=np.log(a[j[n:n+1],3]/a[j[n:n+1],0]).reshape(1,7,4)
            np.testing.assert_array_equal(read_word(updated,"real")[0],z[n:n+1])
            a[row,3]=old
    mon=t>=stamp(2020);tr=ok&(t<stamp(2020)-H);base=q>pr
    modes=('neutral','adjacents','nonadjacents')
    res={m:refinement(r,m) for m in modes}
    out=dict(semantic_sha256=s,cut_sha256=h,train=int(tr.sum()),monitor=int(mon.sum()),monitor_complete=int((mon&ok).sum()),
             global_cut=float(ba(y,base==y)),donors=np.bincount(k[mon&ok],minlength=3).tolist(),ties={m:int((mon&ok&(v[1].sum(1)>1)).sum()) for m,v in res.items()}, choice_changes={m:int((mon&ok&v[2]).sum()) for m,v in res.items()},scores={})
    for k,v in [('CUT',None),('echo',z),*((m,v[0]) for m,v in res.items())]:
        p=q.copy();led=0
        if v is not None:
            u=v[tr].mean(0);sd=np.maximum(v[tr].std(0),1e-10)
            A=(v[tr]-u)/sd
            b=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[tr]-q[tr])/len(A))
            p[mon&ok]=np.clip(q[mon&ok]+.5*((v[mon&ok]-u)/sd)@b,0,1)
            led=int(((v[:,3]==0)&ok&mon).sum())
        h1=(p>pr)==y; d=h1.astype(int)-(base==y)
        if k=='echo': echo=h1.copy()
        out['scores'][k]=dict(ba=ba(y[mon],h1[mon]),brier=float(np.mean((p[mon]-y[mon])**2)),exact_match=led,changes_vs_echo=int(((h1!=echo)&mon).sum()) if k!='CUT' else None,
                    repaired=int((d[mon]==1).sum()),harmed=int((d[mon]==-1).sum()),ci=ci(y[mon],d[mon],t[mon]))
    assert abs(out['scores']['echo']['ba']-55.1650566434613)<1e-10
    assert out['scores']['echo']['repaired']==106 and out['scores']['echo']['harmed']==131
    print(json.dumps(out,indent=2))
if __name__=='__main__':go()
