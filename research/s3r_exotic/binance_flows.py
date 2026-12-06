"""Checked auxiliary columns in already qualified Binance Spot H1 archives."""
import csv
from io import TextIOWrapper
from pathlib import Path
import zipfile
import numpy as np
from research.s3r_exotic.binance_full import H1,MONTHS,load_month,name


def row_fields(row):
    volume,buy,n,op,close=map(float,(row[5],row[9],row[8],row[1],row[4]))
    if (not np.isfinite([volume,buy,n,op,close]).all() or not 0<=buy<=volume or
        n<0 or int(n)!=n or op<=0. or close<=0.):
        return None
    return volume,buy,n,np.sign(close-op)


def load_flows(folder):
    folder=Path(folder)
    sources={}
    bad={}
    tape={}
    for m in MONTHS:
        info,valid=load_month(folder,m,False)
        sources[m]=info["sha256"]
        bad[m]=0
        base=name(m)
        with zipfile.ZipFile(folder/base) as z, z.open(base.removesuffix(".zip")+".csv") as stream:
            for row in csv.reader(TextIOWrapper(stream,encoding="ascii")):
                k=int(row[0])//1000+H1
                e=int(row[6])
                if k not in valid or e!=k*1000-1 or int(row[0])%(H1*1000)!=0:
                    continue
                item=row_fields(row)
                if item is None:
                    bad[m]+=1
                    continue
                assert k not in tape
                tape[k]=item
    return tape,sources,bad


def window(t,tape,n):
    grid=t[:,None]-np.arange(n)*H1
    v=np.array([[tape.get(j,(np.nan,)*4) for j in row] for row in grid])
    ok=np.isfinite(v).all(axis=(1,2))
    return np.where(ok[:,None,None],v,0.),ok


def stats(v):
    vol=v[:,:,0].sum(1)
    net=(2.*v[:,:,1]-v[:,:,0]).sum(1)
    proxy=(v[:,:,0]*v[:,:,3]).sum(1)
    return tuple(np.divide(x,vol,out=np.zeros(len(v)),where=vol>0.) for x in (net,proxy))


def check():
    r=["0","100","101","99","101","20","3599999","0","12","15","0","0"]
    assert row_fields(r)==(20.,15.,12.,1.)
    r[9]="21"
    assert row_fields(r) is None
    q=np.array([[[4.,3.,1.,-1.],[2.,0.,1.,1.]],[[0.,0.,0.,0.],[0.,0.,0.,0.]]])
    a,b=stats(q)
    np.testing.assert_array_equal(a,[0.,0.])
    np.testing.assert_allclose(b,[-1/3,0.])
    tape={H1:(3,1,1,1),2*H1:(4,1,1,1),4*H1:(1,1,1,1)}
    x,mask=window(np.array([2,4])*H1,tape,2)
    np.testing.assert_array_equal(mask,[True,False])
    assert not x[1].any()
