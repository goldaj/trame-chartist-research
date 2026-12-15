from pathlib import Path
from math import comb
import sys
# Reuse the frozen D1 and H1 readers/rule. Arguments 3 and 4 are the two experiment files.
early=Path(sys.argv[4]).read_text()
assert '\nassert hashlib.sha256(pred.read_bytes())' in early
exec(compile(early.split('\nassert hashlib.sha256(pred.read_bytes())',1)[0],sys.argv[4],'exec'))
cal=Path(sys.argv[5]).read_text()
assert 'def exact(' in cal and 'def pmf(' in cal
exec(compile('def pmf('+cal.split('def pmf(',1)[1].split('assert hashlib.sha256(pred.read_bytes())',1)[0],sys.argv[5],'exec'))
exec(compile('def exact('+cal.split('def exact(',1)[1].split('\nO={}',1)[0],sys.argv[5],'exec'))
pins={2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',
      2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',
      2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'}
PINS.update(pins)
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];o=t-D
assert len(t)==1826 and max(t)<END and np.all(o%D==0)
book={}
for yr in pins:book.update(load_bs(yr))
def input_(o):
    tt=[o-H-k*H for k in range(23,-1,-1)]
    if not all(j in book for j in tt):return False,0,0,0,0
    assert tt[-1]==o-H
    r=np.asarray([np.log(book[j][1])-np.log(book[j][0]) for j in tt])
    u,v,w=encode(r)
    assert (u,v,w)==arm(o,book)
    return True,int(np.sign(np.sum(r))),u,v,w
ages=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
O={}
for yr in (2017,2018,2019,'2017–19'):
    m=np.isin(ages,list(pins)) if not isinstance(yr,int) else ages==yr
    obs=o[m]; y=j['y'][m].astype(bool); p=j['prior'][m];q=j['additive'][m]
    src=np.asarray([input_(k) for k in obs])
    valid,net,aa,rr,nn=src.T
    z={'TWIN':np.zeros(len(obs)),'vote':aa,'rotation':rr,'net_contrast':nn}
    pred_class=q>p;eligible=(net!=0)&((net>0)==pred_class)&(q!=p)
    R=measure(obs,y,p,q,z)
    R['qualified']=int(sum(valid));R['activations']={k:int(sum(v!=0)) for k,v in z.items()}
    for name in ('vote','rotation'):
        a=z[name]; f=eligible&(a!=0)
        assert np.all(a[f]==-net[f])
        R[name+'_null']={k:exact(obs,y,pred_class,eligible,f,v) for k,v in [('month_sign',False),('month_sign_weekend',True)]}
        ez=R[name+'_null']['month_sign'];assert (ez['repairs'],ez['harms'])==(R['arms'][name]['fix'],R['arms'][name]['harm'])
    O[yr]=R
print(json.dumps(O,indent=2))
