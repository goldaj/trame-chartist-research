from fractions import Fraction as F
import json

def solve(x,y,w):
    n=sum(w);H=sum(v*a*a for a,v in zip(x,w))/n+F(1,10)
    g=sum(v*a*b for a,b,v in zip(x,y,w))/n
    return H,g,g/H

x=(-2,-1,1,2);y=(1,0,1,0)
results={}
for key,d0 in [('unequal',(1,-1,-1,1)),('equal',(1,-1,1,-1))]:
    d=[F(i,2) for i in d0];n=len(x)
    w0=[F(1)]*n;a,b=[solve(x,y,[1+q*v for v in d]) for q in (1,-1)]
    H,g,f=solve(x,y,w0)
    assert sum(d)==0 and (a[0]+b[0])/2==H and (a[1]+b[1])/2==g
    D=(a[0]-b[0])/2
    mean=(a[2]+b[2])/2
    error=-(D*(a[2]-b[2])/(2*H))
    assert mean-f==error
    assert (error==0)==(key=='equal')
    results[key]=dict(uniform=str(f),favoured=str(a[2]),reversed=str(b[2]),mean=str(mean),difference=str(error),H=str(H),D=str(D),at_x2=str(2*error))
print(json.dumps(results,indent=2))
