from pathlib import Path
from hashlib import sha256
import sys
import itertools
p0=Path(sys.argv[3])
assert sha256(p0.read_bytes()).hexdigest()=="fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609"
parent=p0.read_text()
exec(compile(parent.split('\ndef sign(',1)[0],str(p0),'exec'))
def pin(p,s):
    p=Path(p);assert sha256(p.read_bytes()).hexdigest()==s
    with np.load(p) as q:return dict(q)
a=pin(pred,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
b=pin(sys.argv[4],"a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01")
for k in ('t','y','prior','cut'):np.testing.assert_equal(a[k],b[k])
T=a['t'];O=T-H
assert len(T)==43800 and max(T)<END and np.all(O%H==0) and np.all(np.diff(T)>0)
def wt(y):return np.where(y,.5/sum(y),.5/sum(~y))
def joint(y,z,p0,can):
    wy,wz=wt(y)/2,wt(z)/2
    hit=lambda p0:wy*(p0==y)+wz*(p0==z)
    s0=hit(p0);s1=hit(~p0)
    return float(np.where(can,np.maximum(s0,s1),s0).sum())
rng=np.random.default_rng(20261215)
for _ in range(64):
    y,z,p0=[np.r_[False,True,rng.random(4)<.5] for _ in range(3)]
    d=rng.random(6)<.5
    R=[]
    for f in itertools.product((False,True),repeat=int(sum(d))):
        q=p0.copy()
        q[d]^=np.array(f,dtype=bool)
        R.append((wt(y)@(q==y)+wt(z)@(q==z))/2)
    assert abs(joint(y,z,p0,d)-max(R))<1e-14
BS={};BN={}
for yr in (2020,2021):
    BS.update(load_bs(yr));BN.update(load_bn(yr)[0])
out={}
years=O.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for yr in (2020,2021,'pool'):
    m=np.isin(years,[2020,2021]) if yr=='pool' else years==yr
    i=np.asarray([k for k in np.flatnonzero(m) if all(j in B for B in (BS,BN) for j in (O[k],T[k]))])
    bb=np.array([BS[T[k]][1]>BS[O[k]][1] for k in i])
    y0=a['y'][i].astype(bool)
    ok=bb==y0
    i=i[ok];y=y0[ok]
    z=np.array([BN[T[k]][1]>BN[O[k]][1] for k in i])
    p0=a['cut'][i]>a['prior'][i]
    V=np.stack([b[k][i]>a['prior'][i] for k in ('min15','min5','only_h1')])
    d=(V!=p0).any(0)
    vote=V.sum(0)>=2
    wy,wz=wt(y),wt(z)
    hy=p0==y; hz=p0==z
    repair_y=~hy&d; repair_z=~hz&d
    agree=y==z
    C0=float(wy@hy);C1=float(wz@hz)
    oy=float(wy@(hy|d));oz=float(wz@(hz|d))
    j0=joint(y,z,p0,d);j1=joint(y,z,p0,d&agree)
    assert j1<=j0+1e-12 and j0<=(oy+oz)/2+1e-12
    out[yr]=dict(n=len(i),excluded_recon=int(sum(~ok)),discordant=int(sum(~agree)),
                 btc_base=C0,binance_base=C1,btc_oracle=oy,binance_oracle=oz,
                 btc_agree_allowed_oracle=float(wy@(hy|(repair_y&agree))),
                 pct_btc_repair_mass_discordant=float((wy@(repair_y&~agree))/(wy@repair_y))*100.,
                 cnt_btc_repairs_discordant=int(sum(repair_y&~agree)),cnt_btc_repairs=int(sum(repair_y)),
                 joint_base=(C0+C1)/2,joint_oracle=j0,joint_oracle_agree_allowed=j1,
                 separate_oracle_average=(oy+oz)/2,vote_joint=float((wy@(vote==y)+wz@(vote==z))/2))
print(json.dumps(out,indent=2))
