from itertools import product
import json

def sign(x):
    return int(x>0)-int(x<0)

def parse(xs,mode):
    if mode=="pair":
        return tuple((j,sign(sum(xs[j-2:j]))) for j in range(2,len(xs)+1,2))
    k=2 if mode=="fixed" else 1
    if mode=="recomputed": k=max(1,(sum(map(abs,xs))+4)//5)
    b=[];a=0
    for j,x in enumerate(xs,1):
        a+=x
        if abs(a)<k:continue
        b.append((j,sign(a)))
        a=0
        if mode=="frozen":
            k=max(1,(3+sum(map(abs,xs[max(0,j-3):j])))//3)
    return tuple(b)

modes=("recomputed","fixed","frozen","pair")
r=(1,0,2,2,2,2)
assert (1,1) in parse(r[:2],"recomputed") and (1,1) not in parse(r,"recomputed")
assert (1,1) in parse(r[:2],"frozen") and (1,1) in parse(r,"frozen")
C={m:dict(retractions=0,comparisons_with_retraction=0,paths_with_retraction=0,
          tokens_at_six=0,open_at_six=0,any_emission=0) for m in modes}
different=0
for r in product(range(-2,3),repeat=6):
    different+=int(parse(r,"frozen")!=parse(r,"recomputed"))
    for m in modes:
        windows=[parse(r[:j],m) for j in range(2,7)]
        c=C[m];bad=[len(set(a)-set(b)) for a,b in zip(windows,windows[1:])]
        c["retractions"]+=sum(bad)
        c["comparisons_with_retraction"]+=sum(x>0 for x in bad)
        c["paths_with_retraction"]+=int(any(bad))
        c["tokens_at_six"]+=len(windows[-1])
        c["any_emission"]+=int(bool(windows[-1]))
        c["open_at_six"]+=int(not windows[-1] or windows[-1][-1][0]<6)
assert all(C[m]["retractions"]==0 for m in modes[1:])
assert C["recomputed"]["retractions"]>0
print(json.dumps(dict(paths=5**6,extensions=4*5**6,
    closed_token_difference_mode_1_vs_3=different,measures=C),indent=2))
