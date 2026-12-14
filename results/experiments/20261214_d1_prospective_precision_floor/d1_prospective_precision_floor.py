import json
from scipy.special import betaincinv

def lower(k,n):
    return float(betaincinv(k,n-k+1,.025)) if k else 0.

def record(q,n0,n1,asym):
    k0=(q-asym)*n0//1000
    k1=(q+asym)*n1//1000
    return dict(correct=[k0,k1], observed=(k0/n0+k1/n1)/2,
                lower=(lower(k0,n0)+lower(k1,n1))/2)

def run():
    assert abs(lower(1,1)-.025)<1e-12
    assert abs(lower(10,10)-.025**.1)<1e-12
    ret=[]
    for n0,n1 in [(50,50),(100,100),(250,250),(500,500),(800,1000),(1000,1000)]:
        for a in [0,100]:
            lo,hi=a,1000-a
            while lo<hi:
                m=(lo+hi)//2
                if record(m,n0,n1,a)['lower']>=.60: hi=m
                else: lo=m+1
            r=record(lo,n0,n1,a)
            assert r['lower']>=.60>record(lo-1,n0,n1,a)['lower']
            ret.append(dict(n=[n0,n1],gap=a/500,**r))
    return ret
if __name__=='__main__':print(json.dumps(run(),indent=2))
