from itertools import product

def s(x): return (x>0)-(x<0)
def word(n,r):return s(n),s(r),s(n-r)
GLOBAL={word(n,r) for n,r in product(range(-3,4),repeat=2)}
def exact(n,r):
    return {word(x,y) for x in range(4*n-4,4*n+5) for y in range(4*r-4,4*r+5)}
def publish(events,cut):
    packets={}
    for t,edition,key,val in sorted(events):
        if t>cut:break
        p=packets.setdefault(edition,{})
        assert key not in p
        p[key]=(t,val)
    return {k:(max(x[0] for x in v.values()),exact(v['N'][1],v['R'][1]))
            for k,v in packets.items() if v.keys()=={'N','R'}}
def run():
    totals=[0]*5
    largest=(0,None)
    for n,r in product(range(-4,5),repeat=2):
        j=exact(n,r)
        assert exact(-n,-r)=={tuple(-x for x in w) for w in j}
        k={word(x,y) for x in range(12*n-12,12*n+13) for y in range(12*r-12,12*r+13)}
        assert j==k
        m=set(product(*(set(w[i] for w in j) for i in range(3))))
        stronger=m&GLOBAL
        assert j<=stronger<=m
        for i,v in enumerate((len(j),len(m-j),len(stronger-j),int(m!=j),int(stronger!=j))):
            totals[i]+=v
        if len(stronger-j)>largest[0]:largest=(len(stronger-j),(n,r,sorted(stronger-j)))
    assert (0,0,0) in exact(1,1) and (1,1,1) in exact(1,1) and (1,1,-1) in exact(1,1)
    events=[(2,'a','R',1),(3,'b','N',0),(4,'a','N',1),(6,'b','R',2)]
    assert not publish(events,3)
    assert publish(events,4)==publish(events[::-1],4)==publish(events[:-1]+[(6,'b','R',-4)],4)
    assert publish(events,4)['a'][0]==4 and len(publish(events,6))==2
    print('grid 81: feasible, marginal ghosts, constrained ghosts, impacted cells:',totals)
    print('global alphabet',len(GLOBAL),'max remaining ghosts under stronger control',largest)
if __name__=='__main__':run()
