from packet_input import Path,np,json,assets,read,H,END,FIRST,sha256
from parent import online
import sys
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
SPLIT=1609459200
SEED=20261212
REFPIN='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'

def score(t,y,prior,pred):
    _,g=np.unique(((t-H)//86400+3)//7,return_inverse=True)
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
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['CUT','fixed','age_only','lag24','swap'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(4,0),(1,2)]])


def feature(a,b):
    ev=dict(online(a,b))
    out={};last=None
    for i,(p,q) in enumerate(zip(a,b)):
        if p is None or q is None:
            last=None;continue
        if i in ev:last=(i,ev[i])
        if last is None:out[i]=(24,0,0,0)
        else:out[i]=(min(i-last[0],24),1,*map(int,last[1]))
    return out
def panel(x,y,d):
    f=feature(x,y);g=feature(x,d);v=feature(y,x)
    assert f.keys()==g.keys()==v.keys()
    return {i:(f[i],(*f[i][:2],0,0),g[i],v[i]) for i in f}
if __name__=="__main__":
    ref=Path(sys.argv[1])
    assert sha256(ref.read_bytes()).hexdigest()==REFPIN
    rr=np.load(ref,allow_pickle=False)
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    B={int(tm):int(close>op) for tm,op,close in zip(t,a[:,0],a[:,3]) if FIRST<=tm<END}
    G,pins=assets(Path(sys.argv[2]),'PAXGUSDT')
    G={tm:int(close>op) for tm,(op,close,_) in G.items() if np.isfinite((op,close)).all() and min(op,close)>0}
    assert len(pins)==16
    grid=list(range(FIRST,END,H))
    packet=[]
    for tm in grid:
        s=tm-H
        r=(B.get(s),G.get(s),G.get(s-24*H))
        packet.append(r if None not in r else (None,)*3)
    c=(SPLIT-FIRST)//H
    old=panel(*zip(*packet[:c]));new=panel(*zip(*packet[c:]))
    sub=panel(*zip(*packet[c:c+2000]))
    assert sub=={i:p for i,p in new.items() if i<2000}
    close=dict(zip(t,a[:,3]))
    train=sorted(i for i in old if grid[i]+H<SPLIT-20*H and grid[i] in close and grid[i]+H in close)
    ytr=np.array([close[grid[i]+H]>close[grid[i]] for i in train])
    et,y,pri,q=(rr[k] for k in ('t','y','prior','cut'))
    assert et.max()<END and len(et)==43800
    mask=(et-H>=SPLIT)
    et,y,pri,q=(x[mask] for x in (et,y,pri,q))
    assert y.dtype==bool and np.all(et%H==0)
    np.testing.assert_array_equal(y,[close[e]>close[e-H] for e in et])
    pos=[(e-H-SPLIT)//H for e in et]
    ok=np.array([i in new for i in pos])
    pred=[q]
    for k in range(4):
        F=np.array([old[i][k] for i in train])
        M=np.array([new[i][k] for i,h in zip(pos,ok) if h])
        sc=StandardScaler().fit(F)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(F),ytr)
        v=q.copy()
        v[ok]=expit(logit(q[ok])+np.clip(lr.decision_function(sc.transform(M))-lr.intercept_[0],-1,1)*.25)
        assert np.array_equal(v[~ok],q[~ok])
        pred.append(v)
    print(json.dumps(dict(train=len(train),coverage=int(ok.sum()),src=pin,pin_paxg=pins,ref=REFPIN,
        all=score(et,y,pri,pred),matched=score(et[ok],y[ok],pri[ok],[p[ok] for p in pred])),sort_keys=True))
