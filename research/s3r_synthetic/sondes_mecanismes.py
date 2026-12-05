"""Trois qualifications de mécanisme S3-R. Bibliothèque standard, sans marché."""
from collections import Counter
import json
from math import log2
from random import Random

def avg(xs):
    return sum(xs)/len(xs)

def event_stream(path, k=3):
    """Signal à la confirmation : aucune inscription rétroactive au sommet/creux."""
    start=peak=trough=path[0]
    mode=0
    out=[]
    for t,p in enumerate(path[1:],1):
        if mode==0:
            if p>=start+k: mode,peak=1,p;out.append((t,mode))
            elif p<=start-k: mode,trough=-1,p;out.append((t,mode))
        elif mode==1:
            peak=max(peak,p)
            if p<=peak-k:
                mode,trough=-1,p
                out.append((t,mode))
        else:
            trough=min(trough,p)
            if p>=trough+k:
                mode,peak=1,p
                out.append((t,mode))
    return out

def brier(probs,ys):
    return avg([(p-y)**2 for p,y in zip(probs,ys)])

def rows_for_text(documents,t):
    """Le texte existe seulement à max(première observation, arrivée dans le flux)."""
    return tuple(doc[0] for doc in documents if max(doc[1],doc[2])<=t)

def motif_key(xs):
    return (sum(xs), min(0,xs[0],sum(xs)),max(0,xs[0],sum(xs)))

def main():
    directions=Counter()
    lengths=[]
    base_hits=[]
    moment_hits=[]
    p_ev=[]
    y_ev=[]
    tests=0
    rng=Random(1703)
    for i in range(64):
        n=4096
        inc=[rng.choice((-1,1)) for _ in range(n)]
        path=[0]
        for x in inc:path.append(path[-1]+x)
        events=event_stream(path)
        for t in (64,321,800,2300,3000):
            expected=[j for j in events if j[0]<=t]
            bad_suffix=[path[t]]+[-9999,9999,0]
            assert event_stream(path[:t+1])==expected
            assert event_stream(path[:t]+bad_suffix)==expected + [(a,b) for a,b in event_stream(path[:t]+bad_suffix) if a>t]
            tests+=2
        for (t,a),(u,b) in zip(events,events[1:]):
            directions['same' if a==b else 'flip']+=1
            lengths.append(u-t)
        ev_by_t=dict(events)
        last=None
        for t in range(1,n):
            last=ev_by_t.get(t,last)
            y=int(inc[t]>0)
            base_hits.append(y)
            moment_hits.append(int((inc[t-1]>0)==bool(y)))
            if last is not None:
                p_ev.append(1.0 if last==-1 else 0.0)
                y_ev.append(y)
    assert directions['same']==0
    lengths.sort()
    fixtures=[(2,-2),(0,0)]
    endpoint=[sum(a) for a in fixtures]
    assert endpoint[0]==endpoint[1] and motif_key(fixtures[0])!=motif_key(fixtures[1])
    # Deux chemins avec mêmes open, high, low, close : l'ordre intrabar est non identifiable à partir d'OHLC.
    p1=[0,2,-2,0];p2=[0,-2,2,0]
    ohlc=lambda p: (p[0],max(p),min(p),p[-1])
    assert ohlc(p1)==ohlc(p2) and p1[1]!=p2[1]
    fixtures_text=[('ponctuel',2,3),('en retard',1,5),('révision',6,7)]
    assert rows_for_text(fixtures_text,4)==('ponctuel',)
    assert rows_for_text(fixtures_text,5)==('ponctuel','en retard')
    assert rows_for_text(fixtures_text,6)==('ponctuel','en retard')
    leaky=[x[0] for x in fixtures_text if x[1]<=4]
    print(json.dumps({
        'seed':1703,'paths':64,'steps_per_path':4096,'threshold_ticks':3,
        'prefix_and_suffix_checks':tests,'event_transitions':sum(directions.values()),
        'event_next_direction_accuracy_percent':100*directions['flip']/sum(directions.values()),
        'event_median_bars':lengths[len(lengths)//2],
        'event_p90_bars':lengths[int(.9*(len(lengths)-1))],
        'clock_predictions':len(base_hits),'clock_always_up_percent':100*avg(base_hits),
        'clock_repeat_previous_sign_percent':100*avg(moment_hits),
        'clock_reusing_event_sign_rule_percent':100*avg([int(x==y) for x,y in zip(p_ev,y_ev)]),
        'clock_reusing_event_sign_rule_brier':brier(p_ev,y_ev),
        'clock_constant_50_percent_brier':brier([.5]*len(y_ev),y_ev),
        'endpoint_collision':endpoint, 'patch_descriptors':[motif_key(f) for f in fixtures],
        'ohlc_order_collision':ohlc(p1),'asof_visible_t4':rows_for_text(fixtures_text,4),
        'publication_only_leak_t4':leaky
    },ensure_ascii=False,indent=2))
if __name__=='__main__':main()
