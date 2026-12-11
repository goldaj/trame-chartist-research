from collections import Counter
from itertools import product

def parse(w):
    seen=set()
    buf=()
    out=[]
    for x in w:
        buf+=(x,)
        if buf in seen:
            out.append(0)
        else:
            seen.add(buf)
            out.append(len(buf))
            buf=()
    return out

def readings(w):
    return parse([x//2 for x in w]),parse([int(x in (0,3)) for x in w]),parse(w)

def cut(w, mode="main"):
    s,a,j=readings(w)
    for i in range(3,len(w)):
        if s[i] and a[i] and (not j[i] or mode=="no_joint") and (s[i]!=a[i] or mode=="same_ok"):
            return i+1,s[i],a[i],j[i]
    return 0,0,0,0

def run():
    assert readings((1,2,0,0))[:2]==readings((2,1,1,0))[:2]
    assert cut((1,2,0,0))==cut((1,2,0,0,2,1))==(4,2,1,0)
    assert cut((2,1,1,0))[0]==0
    a=Counter();b=Counter();c=Counter()
    for w in product(range(4),repeat=8):
        a[cut(w)[0]]+=1
        b[cut(w,"no_joint")[0]]+=1
        c[cut(w,"same_ok")[0]]+=1
    assert a=={0:54168,4:4096,6:5376,7:352,8:1544}
    assert b=={0:29952,4:16384,6:14848,7:1536,8:2816}
    assert c=={0:41976,4:10240,6:9984,7:992,8:2344}
    return dict(front=dict(a),no_joint=dict(b),same_ok=dict(c))

if __name__=="__main__":
    print(run())
