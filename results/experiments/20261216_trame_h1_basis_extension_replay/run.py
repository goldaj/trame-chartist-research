import contextlib, io, runpy, pathlib, json, hashlib, sys, datetime
import numpy as np
from fractions import Fraction
orig=pathlib.Path(sys.argv.pop(1)); inventory=pathlib.Path(sys.argv.pop(1)); cache=pathlib.Path(sys.argv.pop(1))
def sha(b):return hashlib.sha256(b).hexdigest()
assert sha(orig.read_bytes())=='2ed63be65147a1aad76c157d0e0532ee22daabb61010a99ca978fe24248326a8'
assert sha(inventory.read_bytes())=='659f22f1ad03f8916f66b2d33407ac64e47434c67d87018c3e4531c775a6a668'
records=json.loads(inventory.read_bytes())
with contextlib.redirect_stdout(io.StringIO()):
    D=runpy.run_path(str(orig))
old=D['ok'].copy();H=D['H']; C=D['C']; oldlen=len(C)
def stamp(d):return int(np.datetime64(d,'s').astype(int))
for mo,entry in records.items():
    first=stamp(mo+'-01');last=first+14*86400; data={}
    for f in entry['files']:
        b=(cache/(f['request']+'.json')).read_bytes();assert sha(b)==f['sha256']
        for row in json.loads(b):
            tm=row[0]
            if not first<=tm<last:continue
            assert type(tm) is int and tm%H==0 and 0<row[1]<=row[4]<=row[2]
            k=tm+H
            assert k not in C and (k not in data or data[k]==row[4])
            data[k]=row[4]
    assert len(data)==336
    C.update(data)
assert len(C)==oldlen+1344
fresh,b,v=D['inputs'](0); stale,_,v2=D['inputs'](2); ok=v&v2
train=ok&(D['t']<stamp('2020')); test=D['test']; y,t,q,p=D['y'],D['t'],D['q'],D['p']
np.testing.assert_array_equal(train,D['train'])
assert (ok[old]).all()
add=ok&~old
assert (add<=test).all()
def stable_fit(x):
    m=x[train].mean(0); sd=np.maximum(x[train].std(0),1e-8)
    A=(x[train]-m)/sd
    beta=np.linalg.solve(A.T@A/len(A)+.1*np.eye(A.shape[1]),A.T@(y[train]-q[train])/len(A))
    out=q.copy(); good=ok&test
    out[good]=np.clip(q[good]+.25*((x[good]-m)/sd)@beta,0,1)
    return out,sha(np.r_[m,sd,beta].astype('<f8').tobytes())
fits={'cut':(q,None),'bitstamp':stable_fit(b),'basis':stable_fit(np.c_[b,fresh]),'stale':stable_fit(np.c_[b,stale])}
base=((q>=p)==y);result={'new_count':int(add.sum()),'expected':1304,'old_count':int((old&test).sum()),'all_count':int(test.sum()),'arms':{}}
for k,(pred,h) in fits.items():
    act=D['fits'][k];assert h==act[1]
    np.testing.assert_array_equal(pred[old],act[0][old])
    pred_hit=(pred>=p)==y
    z={}
    for key,m in [('new',add),('new2020',add&(t<stamp('2021'))),('new2021',add&(t>=stamp('2021'))),
                  ('original',old&test),('all',test)]:
        Y=y[m]; R=pred_hit[m]
        z[key]={'n':int(m.sum()),'ba':float((R[Y].mean()+R[~Y].mean())/2),
                'repairs':int((m&pred_hit&~base).sum()),'harms':int((m&base&~pred_hit).sum())}
    result['arms'][k]={'fit_sha':h,'metrics':z}
w=np.where(y[test],.5/sum(y[test]),.5/sum(~y[test]))
result['oracle']={'original':float(w@(base|old)[test]),'extended':float(w@(base|ok)[test])}
print(json.dumps(result,indent=2,sort_keys=True))
