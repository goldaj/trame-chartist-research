from collections import Counter
from itertools import product

ALPHABET=(-2,-1,1,2)

def cut(w, mode="main"):
    residue=debt=events=peak=0
    for i,x in enumerate(w,1):
        a=(residue+x+1)//3
        residue+=x-3*a
        delta=a-(x+1)//3
        events+=(delta!=0)
        debt+=delta
        peak=max(peak,abs(debt))
        if i>=4 and residue==0 and debt==0 and (events>=2 or mode=="no_events"):
            return i,events,peak
    return (0,0,0)

def run():
    assert cut((2,2,1,1,-1,-1,-2,-2))[0]==4
    assert cut((2,1,2,1,-1,-2,-1,-2))[0]==0
    base=(-1,-1,-1,-2,-2,-2)
    assert cut(base)==cut(base+(2,1))==cut(base+(-2,-1))==(6,2,1)
    h=Counter();u=Counter()
    for w in product(ALPHABET,repeat=8):
        h[cut(w)[0]]+=1
        u[cut(w,"no_events")[0]]+=1
    assert h=={0:42496,4:8192,6:8192,8:6656}
    return dict(front=dict(h),without_event_guard=dict(u))

if __name__=="__main__":
    print(run())
