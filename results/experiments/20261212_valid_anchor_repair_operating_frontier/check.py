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
def examine(d,a,b,size):
    start=np.datetime64('2017','s').astype(int)
    t=d['t'];sel=(t>=start)&(t<END);t=t[sel]
    assert len(t)==size
    y=d['y'][sel].astype(bool)
    full=a[sel]>d['prior'][sel]; short=b[sel]>d['prior'][sel]
    c=full==y;s=short==y
    q=ba(y,c)
    plus=ba(y,s&~c)
    minus=ba(y,c&~s)
    np.testing.assert_allclose(q+plus-minus,ba(y,s))
    gap=60-q
    print(size,'baseline',q,'P M',plus,minus,'recalls %',[100*(gap+minus*f)/plus for f in (0,.05,.10,.25,.50)],
          'harm_max %',100*(plus-gap)/minus,'random_half BA',q+.5*(plus-minus))
def main():
    a,b=fetch('exotic54'),fetch('exotic115')
    for k in ('t','y','prior','cut'):np.testing.assert_array_equal(a[k],b[k])
    assert not (a['cut']==a['prior']).any() and not (b['min5']==b['prior']).any()
    examine(a,a['cut'],b['min5'],43800)
    d=fetch('daily39');examine(d,d['additive'],d['hours3'],1826)
if __name__=='__main__':main()