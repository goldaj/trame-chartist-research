import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
from twin_input import fit,predict

H=3600
TRAIN_END=1483228800
def letter(x):
    l,u=np.quantile(x[:12],[.25,.75])
    return np.where(x[12:]>u,1,np.where(x[12:]<l,-1,0))
def order(w):
    w=w[w!=0]
    return (0,0.) if not len(w) else (int(w[0]),np.count_nonzero(w[1:]!=w[:-1])/11)
def reverse_interior(w):
    return np.r_[w[0],w[-2:0:-1],w[-1]]
def features(paths,i):
    F=[]
    for j in i:
        w=letter(paths[j])
        wr=reverse_interior(w)
        assert np.array_equal(np.sort(w),np.sort(wr))
        m=np.log(paths[j,-1]/paths[j-1,-1])
        F.append((m,np.mean(w==-1),np.mean(w==1),*order(w),*order(wr)))
    return np.array(F)
def bootstrap(target,y,hit):
    _,g=np.unique((target-DAY).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    stats=np.asarray([np.stack([np.bincount(g,weights=h&~y),np.bincount(g,weights=h&y)],1) for h in hit])
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    b=(stats[:,ix,:].sum(2)/den[ix].sum(1)[None,:,:]).mean(-1)
    return {f'{i}-{j}':np.quantile(b[i]-b[j],[.025,.975]).tolist() for i,j in [(1,0),(2,0),(3,0),(4,0),(3,2),(3,4)]}
if __name__=='__main__':
    check_midnight(1577836800)
    sample=np.r_[np.arange(12.)+10,[15,30,1,1,1,15,15,15,15,15,15,15]]
    w=letter(sample)
    assert order(w)[0]!=order(reverse_interior(w))[0]
    np.testing.assert_array_equal(w,letter(sample*5))
    end,a=read('H1',Path('input'),H)
    k=np.searchsorted(end,END)
    end,a=end[:k],a[:k]
    pin=sha256(end.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,a[:,3])
    tv,v=daily(end-H,a[:,4])
    np.testing.assert_array_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1]
    np.testing.assert_array_equal(t[i]+DAY,target)
    f=features(p,i)
    mid=len(i)//2
    np.testing.assert_array_equal(f[:mid],features(p[:i[mid-1]+1],i[:mid]))
    full=encode(t,p,i,v)['additive']
    mon=target>=TRAIN_END
    assert target.max()<END
    quote=[];prior=[]
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),'s').astype(int));e=int(np.datetime64(str(yr+1),'s').astype(int))
        tr=target<s-20*DAY;va=(s<=target)&(target<e)
        model=fit(full[tr],y[tr])
        quote.extend(predict(full[va],model))
        prior.extend([model['prior']]*int(va.sum()))
    ymon=y[mon];q=np.asarray(quote);prior=np.asarray(prior)
    weight=np.where(ymon,.5/ymon.sum(),.5/(~ymon).sum())
    assert len(ymon)==1826 and abs(weight@((q>prior)==ymon)-.54521)<1e-5
    outputs=[q]
    tr=target<TRAIN_END
    for cols in ([0],[0,1,2],[0,1,2,3,4],[0,1,2,5,6]):
        train=f[tr][:,cols]; val=f[mon][:,cols]
        scl=StandardScaler().fit(train)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(scl.transform(train),y[tr])
        bump=np.clip(lr.decision_function(scl.transform(val))-lr.intercept_[0],-1,1)*.25
        outputs.append(expit(logit(q)+bump))
    h=(np.asarray(outputs)>prior)==ymon
    out={n:{'BA':float(weight@g),'Brier':float(np.mean((prob-ymon)**2)),
            'fixes':int((~h[0]&g).sum()),'harms':int((h[0]&~g).sum())}
          for n,prob,g in zip(('TWIN','momentum','hist','order','reversed'),outputs,h)}
    print(json.dumps(dict(metrics=out,CI=bootstrap(target[mon],ymon,h),
       n=len(ymon),ntrain=int(tr.sum()),sha=pin,
       first_changed=int((f[mon,3]!=f[mon,5]).sum()),
       alternatives_changed=int((f[mon,4]!=f[mon,6]).sum()),
       decisions_order_vs_reverse=int(np.count_nonzero(h[3]!=h[4]))),sort_keys=True))
