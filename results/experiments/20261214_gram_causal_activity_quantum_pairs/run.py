from itertools import combinations,product
from statistics import median
import json
def s(x):return (x>0)-(x<0)
def direct(a,b,n):
 out=[]
 for x,y in zip(a,b):
    if max(x,y)<=n:out.append((max(x,y),min(x,y),s(y-x)))
 state=0
 for t,early,q in out:
    if state*q<0:return t,early
    if q:state=q
 return None
def causal(a,b,n):
 A=[];B=[];i=0;state=0
 for t in range(n+1):
    if t in a:A.append(t)
    if t in b:B.append(t)
    while i<min(len(A),len(B)):
     q=s(B[i]-A[i])
     if state*q<0:return t,min(A[i],B[i])
     if q:state=q
     i+=1
 return None
def run():
 W=list(combinations(range(7),3));out={'panels':len(W)**2,'certified':0,'premature':0,'prefix_checks':0}
 buckets={};example=None;delay=[]
 for a,b in product(W,repeat=2):
    z=direct(a,b,6)
    for n in range(7):
     assert direct(a,b,n)==causal(a,b,n) and direct(a,b,n)==(z if z and z[0]<=n else None)
     out['prefix_checks']+=1
    if z:
     t,e=z;out['certified']+=1;out['premature']+=e<t;delay.append(t-e)
    sig=(sum(y-x for x,y in zip(a,b)),s(b[-1]-a[-1]))
    prior=buckets.setdefault(sig,(a,b,z))
    if z and prior[2] and prior[2][0]!=z[0] and example is None:
     example={'key':sig,'A':prior,'B':(a,b,z)}
 assert example
 start=(0,2,4);other=(1,3,5);ext1=start+(7,8,9);ext2=other+(7,8,9)
 # The final-mass center index (0-based) changes in both streams.
 assert (len(start)-1)//2==1 and (len(ext1)-1)//2==2
 assert max(start[1],other[1])!=max(ext1[2],ext2[2])
 out.update(collision=example,median_advance=median(delay),max_advance=max(delay))
 return out
if __name__=="__main__":
 print(json.dumps(run(),indent=2))
