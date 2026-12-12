from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci,END
PINS={'exotic54':'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','exotic115':'a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'}
def get(v):
    f=Path(v)/'private_predictions.npz';assert sha256(f.read_bytes()).hexdigest()==PINS[v]
    with np.load(f) as n:return dict(n)
def run():
    a,b=get('exotic54'),get('exotic115')
    for k in ('t','y','cut','prior'):np.testing.assert_array_equal(a[k],b[k])
    m=(a['t']>=np.datetime64('2017','s').astype(int))&(a['t']<END)
    t,y=a['t'][m],a['y'][m].astype(bool)
    u,v=(a['cut']-a['prior'])[m],(b['min5']-b['prior'])[m]
    assert len(t)==43800 and np.all(u!=0) and np.all(v!=0)
    full=u>0; corto=v>0; h=full==y
    witness=np.sign(u)+np.sign(v)
    np.testing.assert_array_equal(np.where(witness==0,full,witness>0),full)
    yr=t.astype('datetime64[s]').astype('datetime64[Y]')
    print('full',ba(y,h),'censor',ba(y,corto==y))
    for w in [.25,.5,.75]:
        p=(1-w)*u+w*v>0
        d=(p==y).astype(int)-h
        print(w,ba(y,p==y),ba(y,d),ci(y,d,t),
              [[int((d[y==k]==z).sum()) for z in (1,-1)] for k in (0,1)],
              [round(ba(y[yr==k],d[yr==k]),5) for k in np.unique(yr)])
if __name__=='__main__':run()
