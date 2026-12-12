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
def main():
    ht,h=read('H1',Path('input'),H);n=np.searchsorted(ht,END);ht,h=ht[:n],h[:n]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()==PIN
    t,p=daily(ht-H,h[:,3]);tv,v=daily(ht-H,h[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1];ret=p[i+1,-1]/p[i,-1]-1
    y=p[i+1,-1]>p[i,-1]; x=encode(t,p,i,v)['additive']
    q={key:np.full(len(y),np.nan) for key in ('twin','large','small','rotated')}
    pp=np.full(len(y),np.nan)
    for yr in range(2017,2022):
        te=(target>=stamp(yr))&(target<stamp(yr+1))
        tr=target<stamp(yr)-20*DAY
        a,b=x[tr],x[te];c=y[tr]
        model=fit(a,c)
        h=np.c_[np.ones(len(a)),(a-model['mean'])/model['norm']]
        g=np.c_[np.ones(len(b)),(b-model['mean'])/model['norm']]
        high=np.abs(ret[tr])>=.01
        shifted=high.copy()
        for flag in (False,True):shifted[c==flag]=np.roll(high[c==flag],20)
        q['twin'][te]=predict(b,model)
        np.testing.assert_allclose(q['twin'][te],ridge(h,c,np.ones(len(c)),g),atol=1e-14,rtol=0)
        for key,w in [('large',1+high),('small',2-high),('rotated',1+shifted)]:
            weights=normweights(c,w)
            for flag in (False,True):assert abs(weights[c==flag].mean()-1)<1e-14
            q[key][te]=ridge(h,c,weights,g)
        pp[te]=model['prior']
    m=np.isfinite(pp)
    assert m.sum()==1826 and target[m].max()<stamp(2022)
    y,t,p=y[m],target[m],pp[m]
    mon=t.astype('datetime64[s]').astype('datetime64[M]')
    hits={k:(v[m]>p)==y for k,v in q.items()}
    assert round(ba(y,hits['twin']),3)==54.521
    for k,h in hits.items():
        d=h.astype(int)-hits['twin']
        print(k,float(ba(y,h)),float(np.mean((q[k][m]-y)**2)),ci(y,d,mon),
              int((d==1).sum()),int((d==-1).sum()),[float(h[y==j].mean()*100) for j in (0,1)],
              [round(float(ba(y[z],h[z])),3) for yr in range(2017,2022) if (z:=(t>=stamp(yr))&(t<stamp(yr+1))).any()])
    print('large-minus-rotated',float(ba(y,hits['large'])-ba(y,hits['rotated'])),
          ci(y,hits['large'].astype(int)-hits['rotated'],mon))

    margin=np.abs(q['twin'][m]-p)
    for k in ('large','small','rotated'):
        d=hits[k].astype(int)-hits['twin']
        totals=0
        for low,high in ((0,.01),(.01,.025),(.025,.05),(.05,np.inf)):
            g=(margin>=low)&(margin<high); z=np.where(g,d,0)
            up=lambda x:int(x.sum())
            contribution=50*(z[y].mean()+z[~y].mean());totals+=contribution
            print(k,low,'n by class',[up(g&(y==j)) for j in (0,1)],
                  'repairs',[up((z==1)&(y==j)) for j in (0,1)],
                  'harms',[up((z==-1)&(y==j)) for j in (0,1)],
                  'delta',float(contribution),'CI',ci(y,z,mon) if k=='large' else None)
        assert abs(totals-(ba(y,hits[k])-ba(y,hits['twin'])))<1e-12
    assert [round(ba(y,hits[k]),3) for k in ('large','small','rotated')]==[52.698,53.571,53.300]
if __name__=='__main__':main()
