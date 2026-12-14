from collections import Counter, defaultdict
from itertools import product
import json

def rotate(w,k):return w[k:]+w[:k]
def hist(w):return tuple(w.count(i) for i in range(3))
def edges(w):
    d=Counter(zip(w,w[1:]+w[:1]))
    return tuple(d[i,j] for i in range(3) for j in range(3))

def accepted(a,b):
    b=b[:len(a)]
    return b!=a and any(b==rotate(a,k) for k in range(1,len(a)))

def run():
    layers={}
    witness={}
    for n in range(3,8):
        grouped=defaultdict(list)
        for w in product(range(3),repeat=n):
            grouped[hist(w)].append(w)
        out=Counter()
        for H,W in sorted(grouped.items()):
            meta={b:((b[0],b[-1]),edges(b)) for b in W}
            for a in W:
                groups=[defaultdict(Counter) for _ in range(3)]
                without_identity=defaultdict(Counter)
                strict_witness={}
                t=set(rotate(a,k) for k in range(n))-{a}
                rev=set(rotate(a[::-1],k) for k in range(n))
                keep_example={}
                out["anchors"]+=1
                for b in W:
                    y=b in t
                    out["pairs"]+=1
                    out["accept"]+=int(y)
                    out["mirror_also"]+=int(y and b in rev)
                    out["identity"]+=int(a==b)
                    if y:
                        assert accepted(a,b+(0,1,2))
                        A,B=(tuple((v+1)%3 for v in x) for x in (a,b))
                        assert accepted(A,B)
                    end,e=meta[b]
                    if a!=b:
                        k=(H,end,e)
                        without_identity[k][y]+=1
                        if "nonidentity" not in witness:
                            if k in strict_witness and strict_witness[k][1]!=y:
                                p,yp=strict_witness[k]
                                witness["nonidentity"]=dict(n=n,anchor=a,candidate1=p,candidate2=b,flags=[yp,y],key=k)
                            else:strict_witness[k]=(b,y)
                    for i,k in enumerate((H,(H,end),(H,end,e))):
                        groups[i][k][y]+=1
                        if i==2 and i not in witness:
                            if k in keep_example and keep_example[k][1]!=y:
                                p,yp=keep_example[k]
                                witness[i]=dict(n=n,anchor=a,candidate1=p,candidate2=b,flags=[yp,y],key=k)
                            else:keep_example[k]=(b,y)
                out["secondary_mixed_no_identity"]+=sum(len(c)>1 for c in without_identity.values())
                out["secondary_min_error_no_identity"]+=sum(min(c[False],c[True]) for c in without_identity.values())
                for i,G in enumerate(groups):
                    out[f"cells_{i}"]+=len(G)
                    out[f"mixed_{i}"]+=sum(len(a)>1 for a in G.values())
                    out[f"minimum_error_{i}"]+=sum(min(a[False],a[True]) for a in G.values())
        assert out["mirror_also"]<=out["accept"]<out["pairs"]
        assert out["minimum_error_0"]>=out["minimum_error_1"]>=out["minimum_error_2"]
        layers[n]=dict(out)
    return dict(levels=layers,witness=witness)

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
