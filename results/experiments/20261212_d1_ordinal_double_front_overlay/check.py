from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from parent import sig,check
from twin_input import daily,cohort,DAY,END,H,fit,predict,encode,read
from research.trame_parallel.valid_midnight_marker import check_midnight
S=1483228800
def aux(f):
    return np.c_[f/12,f!=0]
def sample(pool,t):
    return pool[[int.from_bytes(sha256(f"doublefront-v1:{v}".encode()).digest()[:8],"big")%len(pool) for v in t]]
def paired(t,y,prior,pred):
    _,g=np.unique((t-DAY).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    stats=[]
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=(pred[0]>prior)==y
    out=[]
    for q in pred:
        hit=(q>prior)==y
        stats.append(np.stack([np.bincount(g,weights=hit&~y),np.bincount(g,weights=hit&y)],1))
        out.append(dict(BA=float(w@hit),Brier=float(np.mean((q-y)**2)),fixes=int((hit&~base).sum()),harms=int((base&~hit).sum())))
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1)
    ok=(count>0).all(1)
    b=(np.asarray(stats)[:,ix[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    assert round(out[0]['BA']*100,3)==54.521 and round(out[0]['Brier'],6)==.247736
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['TWIN','disjoint','shared','permuted','age_draw'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(4,0),(1,2),(1,4)]])

if __name__=='__main__':
    check_midnight(1577836800);check()
    end,a=read('H1',Path('input'),H)
    k=np.searchsorted(end,END);end,a=end[:k],a[:k]
    pin=sha256(end.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4])
    np.testing.assert_array_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1]
    full=encode(t,p,i,v)['additive']
    mon=target>=S;tr=target<S-20*DAY
    assert mon.sum()==1826 and target.max()<END
    pred=[];pri=[]
    for year in range(2017,2022):
        s=int(np.datetime64(str(year),'s').astype(int))
        e=int(np.datetime64(str(year+1),'s').astype(int))
        tr0=target<s-20*DAY;ev=(target>=s)&(target<e)
        m=fit(full[tr0],y[tr0]);pred.extend(predict(full[ev],m));pri.extend([m['prior']]*int(ev.sum()))
    q=np.array(pred);pri=np.array(pri)
    real,shared,permuted=[np.array([sig(z,d,m) for z in p[i]],dtype=int) for d,m in ((True,False),(False,False),(True,True))]
    cidx=np.searchsorted(end,target[mon][20]-DAY,side="right")
    z,ap=daily(end[:cidx]-H,a[:cidx,3])
    pref=np.array([sig(ap[np.searchsorted(z,x)],True,False) for x in target[mon][:21]-DAY])
    np.testing.assert_array_equal(pref,real[mon][:21])
    draw=sample(real[tr],target);out=[q]
    for f in (real,shared,permuted,draw):
        f=aux(f);sc=StandardScaler().fit(f[tr])
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f[tr]),y[tr])
        bump=np.clip(lr.decision_function(sc.transform(f[mon]))-lr.intercept_[0],-1,1)*.25
        out.append(expit(logit(q)+bump))
    marg=[]
    for j in (0,1):
        a,b=(np.bincount(x[mon,j],minlength=13)/mon.sum() for x in (real,draw))
        marg.append(dict(presence_pp=100*(a[0]-b[0]),tv=np.abs(a-b).sum()/2))
    ans=paired(target[mon],y[mon],pri,out)
    print(json.dumps(dict(metrics=ans,control=marg,train=int(tr.sum()),source=pin),sort_keys=True))
