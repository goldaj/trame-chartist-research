from itertools import product
import json

W=[[""],["L"],["H"],["LH","HL"],["LH","LHLH"],["LHL","LHHL"],["","L","H"],["HLH","HLHLH"]]
def push(z,k,lo,hi):
    a,b=z.get(k,(lo,hi))
    z[k]=min(a,lo),max(b,hi)
def switches(w):return sum(a!=b for a,b in zip(w,w[1:]))
def signature(ws):
    z={}
    for w in ws:
        j=switches(w)
        push(z,(w[:1],w[-1:]),j,j)
    return z
def cat(x,y):
    z={}
    for (a,b),(m,M) in x.items():
        for (c,d),(n,N) in y.items():
            h=int(bool(b) and bool(c) and b!=c)
            push(z,(a or c,d or b),m+n+h,M+N+h)
    return z
def run():
    n=0
    for A,B,C in product(W,repeat=3):
        a,b,c=map(signature,(A,B,C))
        true=signature("".join(w) for w in product(A,B,C))
        assert cat(cat(a,b),c)==cat(a,cat(b,c))==true
        for (f,l),(lo,hi) in true.items():
            assert lo%2==hi%2==int(f!=l)
        n+=1
    a,b="LLHH","LHLH"
    assert sorted(a)==sorted(b) and a[0]==b[0] and a[-1]==b[-1] and switches(a)==1 and switches(b)==3
    gap=["LHHH","LHLHLH"]
    vals={switches(w) for w in gap}
    assert vals=={1,5} and 3 not in vals and signature(gap)=={("L","H"):(1,5)}
    print(json.dumps({"combinations":n,"same_counts_endpoints_switches":[switches(a),switches(b)],"gap":sorted(vals),"parity_redundant":True}))
if __name__=="__main__":run()
