from parent import read,H,START,END,parse,Path,sha256,np,json,Counter
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import sys
SEED=20261212
PIN='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
def score(t,y,prior,pred):
    _,g=np.unique((t-H).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    stats=[]
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=(pred[0]>prior)==y
    out=[]
    for q in pred:
        hit=(q>prior)==y
        stats.append(np.stack([np.bincount(g,weights=hit&~y),np.bincount(g,weights=hit&y)],1))
        out.append(dict(BA=float(w@hit),Brier=float(np.mean((q-y)**2)),fixes=int((hit&~base).sum()),harms=int((base&~hit).sum())))
    ix=np.random.default_rng(SEED).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1)
    ok=(count>0).all(1)
    b=(np.asarray(stats)[:,ix[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['CUT','letter','age_only','random_letter'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(1,2),(1,3)]])



def qtr(t):return (t//(6*H))%4
def stats(e):
    total=Counter(qtr(t) for t in e)
    up=Counter(qtr(t) for t,v in e.items() if v==1)
    return {i:(up[i]+1)/(total[i]+2) for i in range(4)}
def table(t,w,p):
    events=parse(t,w)
    out={}
    last=None
    for i,tm in enumerate(map(int,t)):
        if i==0 or tm-int(t[i-1])!=H:last=None
        if tm in events:
            u=int.from_bytes(sha256(f"peaksymbol-v1:{tm}".encode()).digest()[:8],"big")
            last=tm,1 if events[tm]==1 else -1,1 if u<p[qtr(tm)]*2**64 else -1
        if last is None:out[tm]=(24,0,0,0)
        else:out[tm]=(min((tm-last[0])//H,24),1,last[1],last[2])
    return out,events
if __name__=="__main__":
    file=Path(sys.argv[1]);assert sha256(file.read_bytes()).hexdigest()==PIN
    rr=np.load(file,allow_pickle=False)
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    o,hi,lo,cl=a[:,:4].T
    w=np.column_stack(((hi-np.maximum(o,cl)), (np.minimum(o,cl)-lo)))
    w=np.divide(w,(hi-lo)[:,None],out=np.zeros_like(w),where=(hi>lo)[:,None])
    embargo=START-20*H
    f=t<embargo
    tr=parse(t[f],w[f]);p=stats(tr)
    train,_=table(t[f],w[f],p)
    mon,ev=table(t[t>=START-H],w[t>=START-H],p)
    ts=t[t>=START-H];ws=w[t>=START-H]
    sub,_=table(ts[:2000],ws[:2000],p)
    assert sub=={v:u for v,u in mon.items() if v<ts[2000]}
    i=np.array([v for v in train if v+H<embargo and v+H in train])
    clmap=dict(zip(t,cl))
    ytr=np.array([clmap[s+H]>clmap[s] for s in i])
    et,y,prior,q=(rr[k] for k in ('t','y','prior','cut'))
    assert et.max()<END and len(et)==43800 and y.dtype==bool
    np.testing.assert_array_equal(y,[clmap[s]>clmap[s-H] for s in et])
    F=np.array([train[s] for s in i]);G=np.array([mon[s-H] for s in et])
    out=[q]
    for k in (2,-1,3):
        a,b=(z[:,[0,1,k]] if k!=-1 else np.c_[z[:,:2],np.zeros(len(z))] for z in (F,G))
        sc=StandardScaler().fit(a)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(a),ytr)
        out.append(expit(logit(q)+np.clip(lr.decision_function(sc.transform(b))-lr.intercept_[0],-1,1)*.25))
    print(json.dumps(dict(metrics=score(et,y,prior,out),train=len(i),source=pin,
        ref=PIN,closures=len(ev),up_fraction=float((G[:,2]==1).mean()),random_up_fraction=float((G[:,3]==1).mean())),sort_keys=True))
