from itertools import product
from collections import Counter,defaultdict
def fixed(k):
    return tuple((12*j+k-1)//k for j in range(1,k+1) if (12*j+k-1)//k<=6)
def online(x):
    return tuple(j for j in range(1,6) if x[j]!=x[j-1])
def main():
    alltab={k:defaultdict(Counter) for k in ('fixed','retrospective','online')}
    boundary={k:defaultdict(set) for k in alltab}
    for x in product((-1,1),repeat=12):
        pre=x[:6];label=x[6]
        count=1+sum(a!=b for a,b in zip(x,x[1:]))
        m={'fixed':fixed(6),'retrospective':fixed(count),'online':online(x)}
        for key,z in m.items():
            alltab[key][pre,z][label]+=1; boundary[key][pre].add(z)
        assert online(x)==tuple(j for j in range(1,len(pre)) if pre[j]!=pre[j-1])
    for key in alltab:
        t=alltab[key]
        wins=sum(max(a.values()) for a in t.values())
        print(key,'different_prefixes',sum(len(a)>1 for a in boundary[key].values()),
              'groups',len(t),'upper_accuracy',wins,len(range(2**12)),wins/2**12)
    p=(1,)*6
    x=p+(1,)*6;y=p+(-1,1,-1,1,-1,1)
    ka=1+sum(a!=b for a,b in zip(x,x[1:]));kb=1+sum(a!=b for a,b in zip(y,y[1:]))
    print('counterexample',ka,kb,fixed(ka),fixed(kb),online(x),online(y))
if __name__=='__main__':main()
