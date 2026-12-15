import sys,hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609'
exec(compile(src.decode().split('\ndef load_bn(',1)[0],sys.argv[3],'exec'))
sa=Path(sys.argv[4]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(sa).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
D=24*H
PINS.update({2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'})
pins={2018:'c9cf9040f9af965c71fe3ffae3dd4f002df0766105320b4e2fc03bed984aed3d',
2019:'03e330eda8b8dbf4062faac4474ba2d959df7a59f4cae62664ab00fbe146ff9d',
2020:'400ff6c4896af6a91b3e32e66a9a8754423d55ee62df29acd790f774388cdb2f',
2021:'1610dc2787d8859398e6e99e2f7f2f0c59f4f9ff1cd380d2c220079efb0070be'}
E={};b={}
for y,h in pins.items():
    f=root/'euroview_sources'/f'btceur-ohlc-{y}.json'
    assert hashlib.sha256(f.read_bytes()).hexdigest()==h
    rows=json.loads(f.read_bytes())['data']['ohlc']
    v={}
    for q in rows:
        t=int(q['timestamp']);c=float(q['close'])
        assert t%D==0 and t+D<=END and c>0 and t+D not in v
        v[t+D]=c
    assert len(v) in (365,366) and np.all(np.diff(list(v))==D)
    E.update(v);b.update(load_bs(y))
U={k:row[1] for k,row in b.items() if k%D==0 and all(k-j*H in b for j in range(24))}
def features(t,h,u,e):
    d=((t-6*H)//D)*D
    assert d<=t-6*H
    if not all(q in u and q in e for q in (d,d-D,d-2*D)) or not all(q in h for q in (t-H,t-2*H)):return None
    r=[np.log(h[k][1]/h[k][0]) for k in (t-H,t-2*H)]
    usd=np.log(u[d]/u[d-D])
    g=usd-np.log(e[d]/e[d-D])
    lag=np.log(u[d-D]/u[d-2*D])-np.log(e[d-D]/e[d-2*D])
    return np.r_[r,usd,(t-d)/H,g,g*r[0],lag,lag*r[0]]
u0={0:1.,D:2.,2*D:3.};e0={0:2.,D:3.,2*D:8.}
t0=2*D+6*H
h0={t0-H:(1,1.1,1.2,.9),t0-2*H:(1,1.1,1.2,.9)}
assert features(t0-1,{k-1:v for k,v in h0.items()},u0,e0) is None
np.testing.assert_equal(features(t0,h0,u0,e0),features(t0,h0,u0,{**e0,3*D:123.}))
np.testing.assert_equal(features(t0,h0,u0,e0),features(t0,h0,u0,{k:2*v for k,v in e0.items()}))
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
tail='j=np.load(pred);'+sa.decode().split('j=np.load(pred);',1)[1]
tail=tail.replace('token(k,b)','features(k,b,U,E)').replace('np.zeros(10)','np.zeros(8)').replace("('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('quote',[4,5]),('lag24',[6,7])").replace("'source_pins':pins","'source_pins':pins,'base_pins':PINS")
assert "('quote'" in tail
exec(compile(tail,sys.argv[4],'exec'))
