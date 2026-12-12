from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import numpy as np
from twin_input import daily,cohort,DAY,END,H,encode,read,fit,predict

def assign(k,cap,w):
    if k<0 or k>sum(cap):return None
    a=min(k,cap[0])
    return a*w[0]+(k-a)*w[1]

def extrema(n,e,k,l):
    w=tuple(F(1,2*x) for x in n)
    g=tuple(x-z for x,z in zip(n,e))
    if k>sum(e) or l>sum(g):return None
    lo=assign(k,e[::-1],w[::-1])-assign(l,g,w)
    hi=assign(k,e,w)-assign(l,g[::-1],w[::-1])
    return lo,hi

def fixture():
    n=(3,5);e=(2,2)
    for k,l in product(range(5),range(5)):
        got=[F(a-c,6)+F(k-a-l+c,10) for a,c in product(range(3),range(2))
             if 0<=k-a<=2 and 0<=l-c<=3]
        assert extrema(n,e,k,l)==((min(got),max(got)) if got else None)

def run():
    fixture()
    end,a=read("H1",Path("input"),H)
    clip=np.searchsorted(end,END)
    end,a=end[:clip],a[:clip]
    assert sha256(end.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4])
    np.testing.assert_array_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1]
    full=encode(t,p,i,v)["additive"]
    z=[]
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),"s").astype(int))
        e=int(np.datetime64(str(yr+1),"s").astype(int))
        tr=target<s-20*DAY;va=(s<=target)&(target<e)
        model=fit(full[tr],y[tr])
        z.extend(zip(y[va],predict(full[va],model)>model["prior"]))
    assert len(z)==1826 and target.max()<END
    n,e,cls=map(tuple,zip(*sorted((sum(a==c for a,b in z),sum(a==c and a!=b for a,b in z),c) for c in (False,True))))
    base=1-sum(F(x,2*y) for x,y in zip(e,n))
    assert abs(float(base)-.5452056249238236)<1e-12
    gap=F(3,5)-base
    print(n,e,cls,float(base))
    for f in (38,100,183,365,595):
        best,worst=[],[]
        for k in range(f+1):
            v=extrema(n,e,k,f-k)
            if v is not None:
                if v[1]>=gap:best.append(k)
                if v[0]>=gap:worst.append(k)
        print(f,min(best,default=None),min(worst,default=None),float(base+extrema(n,e,f,0)[1]))
    print("flip all disagree pool BA interval",*[float(base+x) for x in extrema(n,e,264,331)])
if __name__=="__main__":
    run()
