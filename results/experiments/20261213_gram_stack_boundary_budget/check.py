from itertools import product
from collections import defaultdict, Counter
import json

alphabet=(1,2,-1,-2)
words=list(product(alphabet,repeat=4))
def summary(w):
    odds=[]; opens=[]
    for x in w:
        if x>0: opens.append(x)
        elif not opens: odds.append(-x)
        elif opens.pop()!=-x: return None
    return tuple(odds),tuple(opens)

def reference(w):
    stack=[]
    for x in w:
        if x>0: stack.append(x)
        elif not stack or stack.pop()!=-x: return 'conflict'
    return 'incomplete' if stack else 'complete'

def sig(state,k,aligned):
    if state is None: return None
    r,o=state
    if not k: return len(r),len(o),(),()
    return (len(r),len(o),r[:k],o[-k:]) if aligned else (len(r),len(o),r[-k:],o[:k])

z=[summary(w) for w in words]
truth=[(i,j,reference(a+b)) for i,a in enumerate(words) for j,b in enumerate(words)]
den=Counter(c for _,_,c in truth)
def run(k,aligned):
    codes=[sig(state,k,aligned) for state in z]
    groups=defaultdict(Counter)
    for i,j,c in truth: groups[(codes[i],codes[j])][c]+=1
    a=Counter()
    for c in groups.values():
        if len(c)==1: a.update(c)
    default_wrong=sum(den[c]-a[c] for c in den if c!='conflict')
    return dict(certain=sum(a.values()),by_class=a,default_conflict_wrong=default_wrong)
out={str(side):{k:run(k,side) for k in (0,1,2,4)} for side in (False,True)}
for d in out.values():
    assert d[4]['by_class']==den
    assert d[0]['certain']<=d[1]['certain']<=d[2]['certain']<=d[4]['certain']
assert out['False'][0]==out['True'][0]
print(json.dumps(dict(total=len(truth),den=den,results=out),sort_keys=True))
