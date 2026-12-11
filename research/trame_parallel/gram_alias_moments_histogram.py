from itertools import product
from collections import Counter
import json

def rule(w, n):
    a=Counter(w[:n])
    b=Counter(w[n:2*n])
    d=[sum((a[x]-b[x])*x**k for x in range(4)) for k in (1,2,3)]
    exact=d[0]==d[1]==0 and d[2]!=0
    near=d[0]==0 and abs(d[1])<=2 and d[2]!=0 and a!=b
    return exact, near

def run():
    assert rule((0,2,2,2,1,1,1,3),4)==(True,True)
    result=Counter()
    for w in product(range(4),repeat=10):
        ex8,n8=rule(w,4)
        ex10,n10=rule(w,5)
        for k,b in {'paths':True,'exact8':ex8,'exact10':ex10,'near8':n8,'near10':n10,'nearFirst8':n8,'nearFirst10':not n8 and n10}.items():
            result[k]+=int(b)
    expected={"paths":1048576,"exact8":512,"exact10":1200,"near8":44288,"near10":42480,"nearFirst8":44288,"nearFirst10":39352}
    assert dict(result)==expected
    return result

if __name__=="__main__":
    print(json.dumps(run(), sort_keys=True))
