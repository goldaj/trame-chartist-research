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
    d=np.diff(a);u=np.unique(a)
    print('rows',len(a),'multiple of 60',int(sum(a%60==0)),'unique',len(u),'exact steps',int(sum(d==60)),
          'backwards',int(sum(d<0)),'zero',int(sum(d==0)),'longer',int(sum(d>60)),'gap_minutes_by_grid',
          int((u[-1]-u[0])/60)+1-len(u))
if __name__=='__main__':run()
