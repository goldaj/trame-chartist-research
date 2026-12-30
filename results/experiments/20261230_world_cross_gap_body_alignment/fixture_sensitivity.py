from run import cross_gap_body
from itertools import product
n=0;d=[0,0,0];db=[0,0,0]
def bin(x):return 0 if x<=-3 else 1 if x<0 else 2 if x==0 else 3 if x<3 else 4
for v in product((-1,0,1),repeat=8):
 a,b,p,q=[list(v[i:i+2])*4 for i in (0,2,4,6)]
 r=cross_gap_body(a,b,p,q);z=cross_gap_body(a,b,p[1:]+p[:1],q[1:]+q[:1])
 assert r[2]==r[0]-r[1]
 assert cross_gap_body(p,q,a,b)==[r[1],r[0],-r[2]]
 for j in range(3):d[j]+=r[j]!=z[j];db[j]+=bin(r[j])!=bin(z[j])
 n+=1
assert (n,d,db)==(6561,[2916,2916,4272],[2916,2916,3760])
print(n,d,db)
