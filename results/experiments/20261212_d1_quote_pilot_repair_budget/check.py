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
    p=Path('trame-btc/daily39/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    # Dates and votes only; never request y.
    with np.load(p) as n:
        t=n['t']-86400
        assert np.all(t%86400==0)
        y=n['y'].astype(bool);full=n['additive']>n['prior'];short=n['hours3']>n['prior']
        diff=full!=short
    mo=t.astype('datetime64[s]').astype('datetime64[M]')
    def support(lag):
        w=t[:,None]-lag-np.array([86400,10800,0])
        ix=np.searchsorted(a+60,w,side='left')
        c=np.diff(ix,axis=1)
        return (c>=np.array([945,135])).all(1)
    fresh,lag=support(0),support(7*86400);z=fresh&lag
    def ba(y,d):return 50*(d[y].mean()+d[~y].mean())
    for first,last in [('2018-01','2019-01'),('2019-01','2019-11')]:
        m=(mo>=np.datetime64(first))&(mo<np.datetime64(last))
        yy=y[m];f=(full==y)[m];c=(short==y)[m];ss=z[m]
        repair=c&~f&ss;harm=f&~c&ss
        weights=np.where(yy,50/yy.sum(),50/(~yy).sum())
        base=ba(yy,f); maxscore=ba(yy,f|repair)
        milestones=base+np.cumsum(np.sort(weights[repair])[::-1])
        k=np.flatnonzero(milestones>=60)
        print(first,len(yy),'classes',[int(sum(~yy)),int(sum(yy))],
              'TWIN',base,'oracle',maxscore,'gain',maxscore-base,
              'repairs',[int(sum(repair&~yy)),int(sum(repair&yy))],
              'harms',[int(sum(harm&~yy)),int(sum(harm&yy))],
              'min net perfect',int(k[0]+1) if len(k) else None)
if __name__=='__main__':run()
