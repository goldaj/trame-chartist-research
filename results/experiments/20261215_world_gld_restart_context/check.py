from pathlib import Path
import sys
import hashlib
src,archive=map(Path,sys.argv[1:3])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"
assert hashlib.sha256(archive.read_bytes()).hexdigest()=="54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32"
sys.argv=[str(src),str(archive)]
s=src.read_text()
a=s.index('def model(tr):')
s=s[:a]+'''def ct(d,idx):
    return np.c_[np.diff(d).astype(int)[idx-1]>=3, (d[idx].astype(int)+3)%7==4].astype(float)
f=ct(dates,origin);last=ct(dates,origin-1)
g=np.array(['2021-08-12','2021-08-13','2021-08-16','2021-08-17'],dtype='datetime64[D]')
np.testing.assert_equal(ct(g,np.array([1,2,3])),[[0,1],[1,0],[0,0]])
for i in range(0,len(origin),57):
    k=origin[i]
    np.testing.assert_equal(ct(dates[:k+1],np.array([k]))[0],f[i])
def vars(v):
    return (U[:,:2,None]*v[:,None,:]).reshape(len(U),4)
F=dict(base=U,calendar=np.c_[U,f],context=np.c_[U,f,vars(f)],delay=np.c_[U,f,vars(last)])
out={}
for tr_name,mtrain in zip(('old','second','pool'),(*train,train[0]|train[1])):
 out[tr_name]={}
 pred={k:fit(v,mtrain) for k,v in F.items()}
 for lbl,lo,hi in [('2014-18','2014','2019'),('2019-21','2019','2022')]:
    m=(o>=np.datetime64(lo))&(t<np.datetime64(hi))
    def diff(a,b):
        x=(pred[a]>.5)==y;z=(pred[b]>.5)==y
        D=x.astype(int)-z.astype(int)
        C=[np.flatnonzero(m&(M==j)) for j in np.unique(M[m])]
        idx=np.random.default_rng(42).integers(len(C),size=(4096,len(C)))
        N=np.stack([np.bincount(y[t].astype(int),minlength=2) for t in C])
        W=np.stack([np.bincount(y[t].astype(int),weights=D[t],minlength=2) for t in C])
        v=50*(W[idx].sum(1)/N[idx].sum(1)).sum(1)
        return np.quantile(v,[.025,.975]).tolist()
    out[tr_name][lbl]=dict(n=int(sum(m)),n_train=int(sum(mtrain)),reopened=int(sum(f[m,0])),friday=int(sum(f[m,1])),results={k:score(m,v,pred['base']>.5) for k,v in pred.items()},
                   diff_context={k:diff('context',k) for k in ('base','calendar','delay')})
assert abs(out['old']['2019-21']['results']['base']['ba']-.5167020803478777)<1e-12
print(json.dumps(dict(pre2022_sha=hashlib.sha256(source.read_bytes()).hexdigest(),results=out),indent=2))
'''
exec(compile(s,str(src),'exec'))
