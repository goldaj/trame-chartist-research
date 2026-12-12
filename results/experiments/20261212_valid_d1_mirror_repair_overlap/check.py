from pathlib import Path
from hashlib import sha256
import numpy as np
from twin_input import DAY,H,END,read,daily,cohort,encode,fit,predict

PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def normweights(y,w):
    out=w.astype(float).copy()
    for cl in (False,True):out[y==cl]/=out[y==cl].mean()
    return out
def ridge(h,y,w,g):
    lam=np.diag([0]+[.1]*(h.shape[1]-1))
    return np.clip(g@np.linalg.solve(h.T@(h*w[:,None])/len(y)+lam,
                                    h.T@(y*w)/len(y)),0,1)
def ci(y,d,mon):
    cells=[]
    for mo in np.unique(mon):
        j=mon==mo
        cells.append([j[y].sum(),j[~y].sum(),d[j&y].sum(),d[j&~y].sum()])
    cells=np.array(cells);rng=np.random.default_rng(20261212)
    z=cells[rng.integers(len(cells),size=(2000,len(cells)))].sum(1)
    return list(np.quantile(50*(z[:,2]/z[:,0]+z[:,3]/z[:,1]),[.025,.975]))
def encode_tokens(word,mode):
    st=0;ss=[]
    for end in range(4,len(word)+1):
        if end-st<4:continue
        a,b,c,d=word[end-4:end]
        yes=(bool(a) and d==-a and c==-b if mode==0 else
             bool(a and d) and a+b+c+d==0 if mode==1 else True)
        if yes:
            st=end;ss.append(a)
    return (len(ss)/6, sum(ss)/len(ss) if ss else 0,(len(word)-st)/24,sum(word[st:])/24)
def main():
    ht,h=read('H1',Path('input'),H);n=np.searchsorted(ht,END);ht,h=ht[:n],h[:n]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()==PIN
    t,p=daily(ht-H,h[:,3]);tv,v=daily(ht-H,h[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1];o=t[i];assert np.all(target-o==DAY)
    assert np.all(t[i]-t[i-1]==DAY)
    y=p[i+1,-1]>p[i,-1]; x=encode(t,p,i,v)['additive']
    rr=np.diff(np.log(np.c_[p[i-1,-1],p[i]]),axis=1);assert rr.shape[1]==24
    word=(rr>=.0005).astype(int)-(rr<=-.0005).astype(int)
    q={key:np.full(len(y),np.nan) for key in ('twin','mirror','return','fixed','rotated')}
    pp=np.full(len(y),np.nan)
    f={}
    for mode,key in enumerate(('mirror','return','fixed','rotated')):
        w=np.roll(word,6,axis=1) if mode==3 else word
        f[key]=np.array([encode_tokens(z,mode%3) for z in w])
    z1=(1,-1,-1,1);z2=(1,-1,1,-1)
    assert encode_tokens(z1,0)[0]==0 and encode_tokens(z2,0)[0]==1/6
    m=(target>=stamp(2017))&(target<stamp(2022))
    print('zero closures', {k:int((v[m,0]==0).sum()) for k,v in f.items()})
    for yr in range(2017,2022):
        te=(target>=stamp(yr))&(target<stamp(yr+1))
        tr=target<stamp(yr)-20*DAY
        mdl=fit(x[tr],y[tr]);q['twin'][te]=predict(x[te],mdl);pp[te]=mdl['prior']
        for k,b in f.items():
            xx=np.c_[x,b];mm=fit(xx[tr],y[tr]);assert pp[te][0]==mm['prior']
            q[k][te]=predict(xx[te],mm)
    assert m.sum()==1826 and target[m].max()<stamp(2022)
    y,t,p=y[m],target[m],pp[m]
    mon=t.astype('datetime64[s]').astype('datetime64[M]')
    hits={k:(v[m]>p)==y for k,v in q.items()}
    assert round(ba(y,hits['twin']),3)==54.521
    verify=[54.521,53.682,53.563,53.283,53.241]
    assert [round(ba(y,h),3) for h in hits.values()]==verify
    ref=hits['twin']
    good={k:h&~ref for k,h in hits.items()}
    a,b=good['mirror'],good['return']
    print('classes',int((~y).sum()),int(y.sum()))
    maxbound=ba(y,ref)+50*(a.sum()+b.sum())/min(y.sum(),(~y).sum())
    for k,v in [*good.items(),('overlap',a&b),('mirror_only',a&~b),('return_only',b&~a),('union',a|b),('all',(a|b|good['fixed']|good['rotated']))]:
        print(k,int((v&~y).sum()),int((v&y).sum()),ba(y,ref|v))
    print('loose_bound',maxbound,'minimum',int(np.ceil((60-ba(y,ref))*min(y.sum(),(~y).sum())/50)))
if __name__=='__main__':main()
