from pathlib import Path
from hashlib import sha1,sha256
import sys,json
import numpy as np
PINS=['6de0ca52e290c9531e3d90f272d5b1e80b5d6ab7','882cd918a0cb50d1088cf32beb01b7cfd1499f29','2b96529312c4aa062fd8c0b8bc2b0768e3133cbf']
READ_KEYS=['forward','forward','aligned']
EXPECTED=[[49.615661782368484,47.68196012490992,47.28035671390824],[53.991805876227986,51.36568729533554,52.22320310260009]]
def load_file(p,pin):
    b=Path(p).read_bytes()
    if sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()!=pin:
        b=b.rstrip(b'\n')
        assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==pin
    return b
def evaluate(t, y, base, experts, trunks):
    w=lambda d:float(50*(d[y].mean()+d[~y].mean()))
    R=(experts==y)&(base!=y); T=(trunks==y)&(base!=y)
    r=R.any(0); p=T.any(0); B=base==y
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    A=np.asarray([m==j for j in np.unique(m)],int)
    J=np.random.default_rng(20261215).integers(len(A),size=(2000,len(A)))
    out=dict(n=len(y),TWIN=w(B),oracle_expert=w(B|r),oracle_trunk=w(B|p),oracle_union=w(B|r|p),
             repaired_by_expert=int(r.sum()),repaired_by_trunk=int(p.sum()),
             added_repairs=int(sum(r&~p)),added_points=w(r&~p),unique_expert=(R&(R.sum(0)==1)).sum(1).tolist(),common_all=int(R.all(0).sum()))
    for name,F in [('experts',experts),('trunks',trunks)]:
        v=(F.sum(0)>=2)==y
        d=v.astype(int)-B.astype(int)
        dd=50*((A@(d*y))[J].sum(1)/(A@y)[J].sum(1)+(A@(d*~y))[J].sum(1)/(A@~y)[J].sum(1))
        out['majority_'+name]=dict(BA=w(v),CI=np.quantile(dd,[.025,.975]).tolist(),repair=int(sum(d==1)),harm=int(sum(d==-1)))
    return out
def main():
    b=load_file(sys.argv[1],'10c6180e85ec6d893f128f902da9568d4825835b')
    mods=[]
    for i,(p,pin) in enumerate(zip(sys.argv[2:],PINS)):
        u=load_file(p,pin).decode()
        needle="    return dict(n_possible=" if i<2 else "    return dict(n=int(sum(test)),"
        assert u.count(needle)==1
        u=u.replace(needle,"    return t[test],yy,hit,res\n"+needle)
        ns={'__name__':'__replay__'};exec(u,ns);mods.append(ns)
    pan=mods[-1]['panel']()
    stamp=mods[0]['stamp']
    a={'__name__':'__replay__'};exec(b,a)
    c,d=a['read']('H1',Path('input'),3600);assert np.all(c<=stamp(2022))
    pick=c<stamp(2022);c,d=c[pick],d[pick]
    assert sha256(c.astype('<i8').tobytes()+d.astype('<f8').tobytes()).hexdigest()==a['PIN']
    out={}
    for l,start in enumerate((2018,2020)):
        a={'__name__':'__replay__'};exec(b,a);a.update(START=stamp(start),END=stamp(start+2))
        keep=c<a['END']
        V=[m['run'](a,c[keep],d[keep],start,*((pan,) if i==2 else ())) for i,m in enumerate(mods)]
        t,y,_,_=V[0]
        for j,(s,z,h,r) in enumerate(V):
            np.testing.assert_array_equal(s,t);np.testing.assert_array_equal(z,y)
            np.testing.assert_allclose(r[READ_KEYS[j]]['BA'],EXPECTED[l][j],rtol=0,atol=1e-10)
            np.testing.assert_array_equal(h['TWIN'],V[0][2]['TWIN'])
        def reveal(hit):return (hit==y)
        out[str(start)]=evaluate(t,y,reveal(V[0][2]['TWIN']),np.stack([reveal(v[2][k]) for v,k in zip(V,READ_KEYS)]),np.stack([reveal(v[2]['trunk']) for v in V]))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
