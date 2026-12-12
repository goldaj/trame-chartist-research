import numpy as np
from source_input import parts,Logical,H,NUMBER
def run():
    pp=list(parts('quote-cache'));available=sum(x.stat().st_size for x in pp)
    r=Logical(pp);read=r.read
    assert read(2)==b'X\n';assert int.from_bytes(read(4),'big')==2;read(8)
    f,n=H.unpack(read(8));assert f&255==19 and n==4
    f,n=H.unpack(read(8));assert f&255==16 and n==NUMBER
    loc=[]
    for i in range(n):
        f,k=H.unpack(read(8));assert f&255==9 and -1<=k<=64
        if k>=0 and read(k).lower()==b'bitstamp':loc.append(i)
    assert r.off==197738503 and len(loc)==938483
    f,n=H.unpack(read(8));assert f&255==14 and n==NUMBER and f&512
    print('require prefix bytes',r.off+8*(loc[-1]+1),'available',available)
    if r.off+8*(loc[-1]+1)>available:
        print('cache not sufficient');return
    p=np.asarray(loc);k=0;vals=[]
    while k<=p[-1]:
        count=min(262144,p[-1]+1-k)
        data=np.frombuffer(read(count*8),dtype='>f8')
        j1,j2=np.searchsorted(p,[k,k+count])
        vals.append(data[p[j1:j2]-k]);k+=count
    a=np.concatenate(vals);assert len(a)==len(p)
    finite=np.isfinite(a); print('finite',int(finite.sum()))
    if not finite.all():return
    eligible=(a>=np.datetime64('2017','s').astype(int))&(a<np.datetime64('2022','s').astype(int))
    if not eligible.all():print('outside candidate epoch range',int((~eligible).sum()));return
    print('first and last day candidate UTC',np.datetime64(int(a.min()),'s').astype('datetime64[D]'),np.datetime64(int(a.max()),'s').astype('datetime64[D]'))
    from pathlib import Path
    from hashlib import sha256
    p=Path('trame-btc/exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as n:t=n['t']-3600
    mo=t.astype('datetime64[s]').astype('datetime64[M]')
    def support(lag):
        w=t[:,None]-lag-60*np.arange(32,1,-1)
        ix=np.minimum(np.searchsorted(a,w),len(a)-1)
        return (a[ix]==w).all(1)
    fresh,lag=support(0),support(7*86400)
    for yr in [2018,2019]:
        m=(mo>=np.datetime64(str(yr),'M'))&(mo<np.datetime64(f'{yr}-'+('11' if yr==2019 else '12'),'M'))
        if yr==2018:m=(mo>=np.datetime64('2018-01'))&(mo<np.datetime64('2019-01'))
        z=fresh&lag
        print(yr,sum(m),sum(fresh&m),sum(lag&m),sum(z&m))
        print([(str(mm),int(sum(mo==mm)),int(sum(fresh&(mo==mm))),int(sum(lag&(mo==mm))),int(sum(z&(mo==mm)))) for mm in np.unique(mo[m])])
if __name__=='__main__':run()
