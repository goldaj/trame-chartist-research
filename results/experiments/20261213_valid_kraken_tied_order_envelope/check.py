import collections as C
import sys,json
def envelope(before,signs):
    return before-signs.count(-1), before+signs.count(1), before+sum(signs)
assert envelope(1,[-1,1])==(0,2,1)
a=json.load(open(sys.argv[1]))['elements']
assert len({x['uid'] for x in a})==len(a)==153
out=C.Counter(); groups=C.defaultdict(list)
for e in a:
    ts=e['timestamp']
    assert 1625097600000<=ts<1625097601000
    for kind,body in e['event'].items():
        if kind not in ('OrderPlaced','OrderCancelled'):continue
        side=body.get('order',{}).get('direction')
        if side not in ('Buy','Sell'):
            out['unknown_side']+=1; continue
        sign=(1 if side=='Buy' else -1)*(1 if kind=='OrderPlaced' else -1)
        groups[ts].append(sign)
        out['buyward' if sign>0 else 'sellward']+=1
cum=0
for _,signs in sorted(groups.items()):
    low,high,after=envelope(cum,signs)
    out['signed_groups']+=1
    out['mixed']+= int(min(signs)<0<max(signs))
    out['unobserved_extreme']+=int(low<min(cum,after) or high>max(cum,after))
    out['zero_only_possible']+=int(cum*after>0 and low<=0<=high)
    cum=after
out['final_cumulative']=cum
print(json.dumps(out,sort_keys=True))

