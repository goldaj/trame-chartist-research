import sys,hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609'
exec(compile(src.decode().split('\ndef load_bn(',1)[0],sys.argv[3],'exec'))
sa=Path(sys.argv[4]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(sa).hexdigest()=='34035c01904db62ecafeefca5053d5325ecf4360fb55c61e3bba0aab4c2cc6d0'
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
D=24*H
PINS.update({2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'})
B={}
for yr in range(2017,2022):B.update(load_bs(yr))
pins=PINS
def play(x,mode):
    last=0;n=0;s=0;z=2;cuts=[]
    for i,k in enumerate(x,1):
        n+=1;s+=int(k)
        if abs(s)>=z or n==8:
            v=(s>0)-(s<0);cuts.append((i,v,z))
            if mode=='memory':z=3 if v and v==last else 2
            elif mode=='alternate':z=2+len(cuts)%2
            else:z=2
            last=v;n=s=0
    return [len(cuts),last,n,z],cuts
assert len(play([1,1,1,1,1,1],'memory')[1])==2
assert len(play([-1,-1,1,1,1,1],'memory')[1])==3
assert play([1,1,1,1,1,1,1],'memory')[1][:2]==play([1,1,1,1,1,1],'memory')[1]
def token(t,b):
    keys=list(range(t-24*H,t,H))
    assert keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([np.log(b[j][1]/b[j][0]) for j in keys]);x=np.where(r>0,1,-1)
    a=r.reshape(4,6);m,mc=play(x,'memory');n,nc=play(x,'fixed');z,zc=play(x,'alternate')
    return np.r_[a.sum(1),abs(a).sum(1),m,n,z,int([v[0] for v in mc]!=[v[0] for v in nc])]
fx={k*H:(1,1+k/100,2,.5) for k in range(1,25)};t0=25*H
np.testing.assert_equal(token(t0,fx),token(t0,{**fx,t0:(1,9,9,.5)}))
assert token(t0,{k:v for k,v in fx.items() if k!=24*H}) is None
a=sa.decode().split("b,pins=read()",1)[1]
a=a.replace('token(k,b)','token(k,B)').replace('if z>=2019 else None', 'if z>=2017 else None').replace('tr=ok&(years==2019)', 'tr=ok&(years>=2017)').replace('np.zeros(11)','np.zeros(21)').replace("('size',[8]),('volume',[9]),('mirrored',[10])","('memory',range(8,12)),('fixed',range(12,16)),('alternate',range(16,20))")
a=a.replace("qualified=int(sum(m&ok)),scores=R","qualified=int(sum(m&ok)),changed_cuts=int(sum(m&(X[:,20]>0))),scores=R")
a=a.replace('X=np.asarray(', 'assert sum(tr)>1000\nX=np.asarray(')
assert "('memory'," in a and "changed_cuts" in a
exec(compile(a,sys.argv[4],'exec'))
