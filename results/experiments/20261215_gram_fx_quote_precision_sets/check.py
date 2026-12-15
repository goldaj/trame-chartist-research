from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal
from collections import Counter
import hashlib,json,sys
def dec(s):
    d=Decimal(s);p=F(10)**d.as_tuple().exponent
    return F(d),p
def point(v,n):
    x,p=v;r=p*n/2
    assert x>r
    return (x-r,x+r)
def ratio(A,B):
    return A[0]/B[1],A[1]/B[0]
def rev(A):return 1/A[1],1/A[0]
def sign(x):return int(x>0)-int(x<0)
def cert(a,b):
    if b[0]>a[1]:return 1
    if b[1]<a[0]:return -1
    return 0
assert cert(point(dec("1.234"),1),point(dec("1.235"),1))==0
assert cert(point(dec("1.234"),1),point(dec("1.236"),1))==1
def rounding_inv(v):
    x,p=v;return round(1/x/p)*p
p=Path(sys.argv[1]);blob=p.read_bytes()
pin="78524a74e8a92c48a1512a563596fd4878dadbbc4ea36fb712d7cd3212ddfbcd"
assert hashlib.sha256(blob).hexdigest()==pin
rows=json.loads(blob)["observations"];assert len(rows)==1167 and rows[-1]["d"]<"2022"
assert all(a["d"]<b["d"] for a,b in zip(rows,rows[1:]))
raw={k:[dec(r[k]["v"]) for r in rows] for k in ("FXUSDCAD","FXCHFCAD","FXJPYCAD")}
M={}
for k in (1,5):
    out={}
    for name,lhs,rhs in [("cad_usd","FXUSDCAD",None),("cad_chf","FXCHFCAD",None),("cad_jpy","FXJPYCAD",None),
      ("chf_usd","FXUSDCAD","FXCHFCAD"),("jpy_usd","FXUSDCAD","FXJPYCAD")]:
        C=Counter()
        for i in range(len(rows)-k):
            j=i+k; u,v=raw[lhs][i],raw[lhs][j]
            a,b=(u[0],v[0]) if not rhs else (u[0]/raw[rhs][i][0],v[0]/raw[rhs][j][0])
            sg=sign(b-a);C["n"]+=1; C["central_exact_zero"]+=sg==0
            if rhs is None:
                C["flips_or_loss_if_inverted_and_rounded"]+=sign(rounding_inv(v)-rounding_inv(u))!=-sg
            for n in (1,2):
                U,V=point(u,n),point(v,n)
                if rhs:
                    W,Z=point(raw[rhs][i],n),point(raw[rhs][j],n)
                    A,B=ratio(U,W),ratio(V,Z)
                else:A,B=U,V
                side=cert(A,B)
                assert cert(rev(A),rev(B))==-side
                assert not side or side==sg
                C[f"not_certified_x{n}"]+=not side
                C[f"central_nonzero_not_certified_x{n}"]+=bool(sg and not side)
                if rhs:
                    C[f"unknown_despite_certified_legs_x{n}"]+=bool(sg and not side and cert(U,V) and cert(W,Z))
        out[name]=dict(C)
    M[str(k)]=out
print(json.dumps(dict(input=pin,windows=M),indent=2))
