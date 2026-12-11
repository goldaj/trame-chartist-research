from itertools import product
from collections import Counter

def odds(c,x,undir=False):
    def m(i,j):return c[i*4+j]+(c[j*4+i] if undir else 0)
    z0=m(1,0)+m(1,3)+m(1,2)
    z1=m(2,0)+m(2,3)+m(2,1)
    det=z0*z1-m(1,2)*m(2,1)
    if det<=0:return 0
    q=m(1,3)*z1+m(1,2)*m(2,3) if x==1 else m(2,3)*z0+m(2,1)*m(1,3)
    return (2*q>det)-(2*q<det)

def cuts(w,guard=True):
    c=[0]*16
    for i,x in enumerate(w[1:],1):
        a,b=odds(c,x),odds(c,x,True)
        c[w[i-1]*4+x]+=1
        if i>=4 and x in (1,2) and (not guard or a*b>0):
            if odds(c,x)*odds(c,x,True)<0:return i+1,odds(c,x)
    return 0,0

def run():
    assert cuts((1,2,3,0,1))==(5,1)
    c=Counter(); gap=0
    for w in product(range(4),repeat=8):
        n,_=cuts(w)
        if n:c[n]+=1
        gap+=cuts(w,False)[0]>0
    assert dict(c)=={5:256,6:384,7:416,8:408} and gap==3272
    print(dict(c),gap)

if __name__=="__main__":
    run()
