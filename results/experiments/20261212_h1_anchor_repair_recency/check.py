from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci,END
PINS={
'exotic54':'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',
'exotic115':'a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01',
'daily39':'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',
}
def fetch(folder):
    p=Path(folder)/'private_predictions.npz'
    assert sha256(p.read_bytes()).hexdigest()==PINS[folder]
    with np.load(p) as n:return dict(n)
H=3600
DAY=24*H
def balance(t,z,targets,days,delay):
    end=targets-2*H-delay*DAY
    hi=np.searchsorted(t,end,side='right')
    lo=np.searchsorted(t,end-days*DAY,side='right')
    acc=np.r_[0,np.cumsum(z)]
    return acc[hi]-acc[lo]
def main():
    u=np.arange(100)*H
    z=np.ones(100); alt=np.where(u>18*H,-9,1)
    np.testing.assert_array_equal(balance(u,z,np.array([20*H]),1,0),balance(u,alt,np.array([20*H]),1,0))
    a,b=fetch('exotic54'),fetch('exotic115')
    for k in ('t','y','prior','cut'):np.testing.assert_array_equal(a[k],b[k])
    m=(a['t']>=np.datetime64('2017','s').astype(int))&(a['t']<END)
    t,y=a['t'][m],a['y'][m].astype(bool)
    assert len(t)==43800 and (np.diff(t)>0).all()
    full=a['cut'][m]>a['prior'][m];short=b['min5'][m]>a['prior'][m]
    cc=full==y
    z=(short==y).astype(int)-cc
    for yr in (2020,2021):
        m=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
        print(yr,'n',sum(m),'BA',ba(y[m],cc[m]))
        for days in (7,28):
            for delay in (0,7):
                seat=balance(t,z,t,days,delay)>0
                v=z*seat
                print(days,delay,'switch',sum(m&seat&(short!=full)),'repairs/harms',sum(m&(v==1)),sum(m&(v==-1)),
                'BA',ba(y[m],cc[m]+v[m]),'delta IC',ci(y[m],v[m],t[m]))
if __name__=='__main__':main()
