import sys, hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609'
exec(compile(src.decode().split('\ndef sign(',1)[0],sys.argv[3],'exec'))
sa=Path(sys.argv[4]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(sa).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
PINS[2019]='0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'
def norm(row):
    o,c,h,l=row
    assert 0<l<=min(o,c)<=max(o,c)<=h
    return np.log(np.array([c,h,l])/o)*[1,1,-1]
def geom(a,b):
    a0=a[:,1:].sum(1);b0=b[:,1:].sum(1)
    den=np.maximum(a0+b0,1e-12)
    dd=(b[:,1:]-a[:,1:])/den[:,None]
    return np.c_[abs(dd).sum(1),dd[:,0]-dd[:,1]]
def summary(w):return np.r_[w.mean(0),w[-1]]
x=np.stack([norm([1,1.05,1.11,.96])]*3);v=np.stack([norm([1,1.05,1.2,.96])]*3)
assert not np.array_equal(geom(x,x),geom(x,v))
np.testing.assert_equal(norm([1,1.05,1.2,.96]),norm([2,2.1,2.4,1.92]))
def token(t,a,b):
    recent=[t-k*H for k in (3,2,1)];last=[j-24*H for j in recent]
    assert max(recent)==t-H
    if not all(j in a and j in b for j in recent+last):return None
    get=lambda x,k:np.stack([norm(x[j]) for j in k])
    A,B=get(a,recent),get(b,recent)
    simple=np.c_[((A+B)/2)[:,0],((A+B)/2)[:,1:].sum(1)].ravel()
    e=(A[:,1]-A[:,2]); asym=e/np.maximum(A[:,1:].sum(1),1e-12)
    return np.r_[simple,summary(geom(A,B)),summary(np.c_[e,asym]),summary(geom(get(a,last),get(b,last)))]
fx={k*H:(1,1.01,1.02,.99) for k in range(1,28)}
np.testing.assert_equal(token(28*H,fx,fx),token(28*H,{**fx,28*H:(1,1,100,.9)},fx))
assert token(28*H,{k:v for k,v in fx.items() if k!=27*H},fx) is None
a={}; b={};pins={};rejected={}
for yr in (2019,2020,2021):
    a.update(load_bs(yr));c,p,n=load_bn(yr);b.update(c);pins.update(p);rejected[yr]=n
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
tail=sa.decode().split('j=np.load(pred);',1)[1]
tail='j=np.load(pred);'+tail
tail=tail.replace('token(k,b)','token(k,a,b)').replace('np.zeros(10)','np.zeros(18)').replace('[*range(4),*i]','[*range(6),*i]').replace("('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('pair',range(6,10)),('local',range(10,14)),('lag24',range(14,18))")
tail=tail.replace("'source_pins':pins","'source_pins':pins,'bitstamp_pins':PINS,'rejected':rejected")
assert "('pair'," in tail
exec(compile(tail,sys.argv[4],'exec'))
