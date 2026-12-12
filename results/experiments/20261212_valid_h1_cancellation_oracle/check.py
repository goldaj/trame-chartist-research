from pathlib import Path
import numpy as np
from h1_pilot import minutes, features, predict, sha, CUT_SHA, stamp, ba
def main():
    p=Path('exotic54/private_predictions.npz')
    assert sha(p)==CUT_SHA
    with np.load(p) as n:t,y,q,prior=[n[key] for key in ('t','y','cut','prior')]
    assert np.all(t<stamp(2022))
    x,ok,_=minutes('input',t)
    a,_=features(x,True); b,_=features(x,False); c,_=features(x[:,::-1],True)
    base=np.c_[abs(x).sum(1),x.sum(1),12-np.max(np.where(x!=0,np.arange(1,13),0),axis=1)]
    ms=t>=stamp(2018)
    ref=(q[ms]>=prior[ms])==y[ms]; yy=y[ms]
    assert len(yy)==35040 and ms.sum()==ok[ms].sum()
    assert round(ba(yy,ref),3)==56.282
    fixes={}; harms={}
    for key,extra in [('context',None),('variation',b),('opposition',a),('reversed',c)]:
        zz=base if extra is None else np.c_[base,extra]
        p=predict(y,q,t,zz,ok)
        hit=(p[ms]>=prior[ms])==yy
        if key=='opposition':assert round(ba(yy,hit),3)==55.712
        fixes[key]=hit & ~ref
        harms[key]=~hit & ref
    w=fixes['context']|fixes['variation']|fixes['reversed']; v=fixes['opposition']
    counts=lambda u: (int((u&~yy).sum()),int((u&yy).sum()))
    print('classes',counts(np.ones_like(yy)))
    for key,bad in harms.items(): print(key+'_harms',counts(bad))
    for k,j in [*fixes.items(),('witness_union',w),('overlap',v&w),('novel',v&~w),('all',v|w)]:
        print(k,counts(j),ba(yy,ref|j))
if __name__=='__main__':main()
