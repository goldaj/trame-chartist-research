from itertools import product,combinations
from collections import Counter
import json

def sg(x): return int(x>0)-int(x<0)
def main():
    out={}
    for m in (2,3):
        c=Counter();fixture=None
        for n in range(2*m,4*m+1):
            for ix0 in combinations(range(n-1),2*m-1):
                ix=(*ix0,n-1)
                j=sum(k<n//2 for k in ix)
                for S in product((-1,1),repeat=2*m):
                    a=sum(S[:m])-sum(S[m:]);b=sum(S[:j])-sum(S[j:])
                    c["n"]+=1
                    assert abs(a-b)<=2*abs(j-m) and a%2==b%2==0
                    op=sg(a)*sg(b)==-1
                    if abs(j-m)<=1:assert not op
                    if op:
                        c["opposite"]+=1
                        c["opposite_both_halves_active"]+=0<j<2*m
                        if m==2:assert j==0
                        if j>0 and fixture is None:
                            w=[0]*n
                            for z,i in zip(S,ix):w[i]=z
                            fixture=dict(word=w,moves_in_first_half=j,activity=a,time=b)
                    c["activity_neutral_only"]+=a==0 and b!=0
                    c["time_neutral_only"]+=b==0 and a!=0
        out[m]=dict(metrics=c,example=fixture)
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
