from pathlib import Path
import numpy as np
import pilot_input as p
from nominal_input import rates

from grammar_check import token
NAMES={'base':'TWIN','level':'signe brut','change':'signe ±4pb','slope':'ordre seul',
       'all':'signe ±2pb','calendar':'âge/calendrier','lag':'±2pb retardé'}
def run():
    days,old,usable,fps,_=p.inputs(Path('../rate-treasury-pre2022'))
    assert fps=={
    2015:'64cf48685d41c5ebc8292862cb6b291f9da19bbe497ff13f878c61e4823194e1',
    2016:'88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29',
    2017:'a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d',
    2021:'ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004'}
    lookup={p.dt(k.isoformat()):v for k,v in rates(Path('../tmp-world-nominal-alias')).items()}
    assert set(lookup)==set(days) and len(lookup)==1002
    n=np.array([lookup[k] for k in days])
    r=old[:,0];c=(n-r).astype(int)
    valid=np.zeros(len(days),bool)
    arrays=np.zeros((3,len(days),3),int)
    for i in range(2,len(days)):
        d=days[i-2:i+1]
        valid[i]=bool(np.diff(d).max()<=4*p.DAY and not d[0]<p.CHANGE<=d[-1])
        for j,e in enumerate((0,4,2)):arrays[j,i]=token(*map(int,c[i-2:i+1]),e)
    old_align=p.align;rel=days+2*p.DAY+6*p.H
    def align(o,a,f,u):
        G,ok=old_align(o-p.DAY,a,f,u)
        ix=np.clip(np.searchsorted(rel,o,side='right')-1,0,len(days)-1)
        il=np.clip(ix-1,0,len(days)-1)
        ok&=valid[ix]&valid[il]
        assert np.all(rel[ix[ok]]<=o[ok]) and (il[ok]<ix[ok]).all()
        print('matched days and editions',int(sum(ok)),len(np.unique(days[ix[ok]])))
        return [arrays[0,ix],arrays[1,ix],arrays[2,ix,:2],arrays[2,ix],G[4],arrays[2,il]],ok
    p.align=align
    results=p.run('d1',days,old,usable)
    print('training',results['training'])
    for k in ('matched','complete'):
        z=results[k];print(k,z['n'],'primary vs lag',z['all_vs_lag'])
        for name,value in z['scores'].items():
            print(NAMES[name],value)
if __name__=='__main__':run()
