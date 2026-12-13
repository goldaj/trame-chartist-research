from collections import defaultdict
from fractions import Fraction as F
import math
J=[]
for y in (0,1):
    for w,a in ((F(1,5),F(95,100)),(F(4,5),F(51,100))):
        for ac,bc in [(i,j) for i in (0,1) for j in (0,1)]:
            b=F(65,100)
            mass=F(1,2)*w*(a if ac else 1-a)*(b if bc else 1-b)
            pa=a if ac==y else 1-a
            pb=b if bc==y else 1-b
            J.append((y,mass,pa,pb))
assert sum(r[1] for r in J)==1
for col in (2,3):
    calib=defaultdict(lambda:[F(0),F(0)])
    for row in J:
        y,w=row[:2]; p=row[col]
        assert p!=F(1,2)
        calib[p][0]+=w
        calib[p][1]+=w*y
    assert all(yes == p*n for p,(n,yes) in calib.items())
    recalls=[sum(w for row in J if (y:=row[0])==k and ((row[col]>F(1,2))==y) for w in [row[1]])*2 for k in (0,1)]
    bs=sum(row[1]*(row[col]-row[0])**2 for row in J)
    logloss=-sum(float(row[1])*math.log(float(row[col] if row[0] else 1-row[col])) for row in J)
    print(col, float(sum(recalls)/2), float(bs), logloss)
