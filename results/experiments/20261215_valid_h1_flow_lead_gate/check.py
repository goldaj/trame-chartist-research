import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='80d6ab5ec407c3b1b2e63a8262b54f72a4a41ab8e3fab146641569f8ab0d706b'
s=raw.decode().replace("exec(compile(a,str(src),'exec'))","exec(compile(a.split(\"out={'n_train'\",1)[0],str(src),'exec'))")
exec(compile(s,str(src),'exec'))
O={}
for yr in (2020,2021):
    m=years==yr;Y=y[m];B=base[m]>p[m];R=arms['sums'][m]>p[m];Q=arms['joint'][m]>p[m]
    X0=X[m,24:36].reshape(-1,4,3)
    ac=(X0[:,:,1]==1)&(X0[:,:,2]==1)
    div=Q!=R
    lead=(((X0[:,:,0]<0)&ac).sum(1)>=2)&div
    rev=(((X0[:,:,0]>0)&ac).sum(1)>=2)&div
    both=(ac.sum(1)>=2)&div
    assert np.all(~lead|both) and np.all(~rev|both)
    W=np.where(Y,.5/sum(Y),.5/sum(~Y))
    kinds={'sums':R,'joint':Q,'flow_before':np.where(lead,Q,R),'price_before':np.where(rev,Q,R),'agreement':np.where(both,Q,R)}
    _,block=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(block,weights=Y),np.bincount(block,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    v0=R==Y;H={}
    for k,D0 in kinds.items():
        v=D0==Y;d=v.astype(int)-v0.astype(int)
        num=np.stack([np.bincount(block,weights=d*Y),np.bincount(block,weights=d*~Y)],axis=1)
        H[k]=dict(ba=float(W@v),changes=int(sum(D0!=R)),fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    O[yr]=dict(n=len(Y),cut=float(W@(B==Y)),opportunities=int(sum(div)),oracle=float(W@((R==Y)|(Q==Y))),arms=H)
print(json.dumps(O,indent=2))
