from itertools import product, accumulate
import json

def sign(x):
    return int(x>0)-int(x<0)

def chord(path):
    n=len(path)-1
    return tuple(sign(n*(x-path[0])-j*(path[-1]-path[0]))
                 for j,x in enumerate(path[1:-1],1))

def fixed(path):
    return tuple(sign(x-path[0]-j*(path[1]-path[0]))
                 for j,x in enumerate(path[1:-1],1))

def causal(path):
    return tuple(0 if j==1 else sign((j-1)*(x-path[0])-j*(path[j-1]-path[0]))
                 for j,x in enumerate(path[1:-1],1))

assert chord((0,1,1)) == (1,)
assert chord((0,1,1,-2))[0]==1 and chord((0,1,1,4))[0]==-1

results={}
for name,fn in [("retrospective",chord),("first_step_fixed",fixed),("causal_extrapolation",causal)]:
    tested=changed=flipped=touched=final_times=final_dist=0
    for changes in product((-1,0,1), repeat=8):
        path=tuple(accumulate((0,)+changes))
        trail=fn(path[:3])
        flag=False
        for n in range(3,9):
            new=fn(path[:n+1])
            tested+=len(trail)
            nc=sum(a!=b for a,b in zip(trail,new))
            changed+=nc
            flipped+=sum(a*b==-1 for a,b in zip(trail,new))
            flag|=nc>0
            trail=new
        touched+=flag
        target=chord(path)
        final_times+=len(target)
        final_dist+=sum(a!=b for a,b in zip(trail,target))
    results[name]=dict(compared_symbols=tested,rewrites=changed,
        strict_sign_flips=flipped,paths_touched=touched,
        final_symbol_comparisons=final_times,final_mismatches=final_dist)
assert results["retrospective"]["strict_sign_flips"]>0
for name in ("first_step_fixed","causal_extrapolation"):
    assert results[name]["rewrites"]==0 and results[name]["final_mismatches"]>0
print(json.dumps(results,indent=2))
