"""Window shape of raw node arrival gaps, at matched reporting depths."""
from research.trame_parallel.world_tri_chain_offing_2021 import json,sys,np,sha1,sha256,Path,Counter,inputs,load,END,parse,H,BLOB
def run(folder,sp):
    raw=Path(folder).read_bytes()
    assert len(raw)==950649 and sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==BLOB
    book,amb=parse(raw)
    assert all(1_609_459_200_000<=v<END*1000 for v in book.values())
    hs=np.array(sorted(book));times=np.array([book[i] for i in hs])
    tol=np.diff(times);gaps=np.flatnonzero((np.diff(hs)!=1)|(tol<0))
    boundaries=np.r_[0,gaps+1,len(hs)];ds=(0,3,6,12);intervals=[];delay={d:[] for d in ds}
    for a,b in zip(boundaries,boundaries[1:]):
        z=times[a:b]
        if len(z)<=48:continue
        interval={d:z[d:]+H for d in ds}
        intervals.append((interval,np.r_[np.nan,np.diff(z)]))
        for d in ds:delay[d].extend((z[d:]-z[:len(z)-d]).tolist())
    g,_,_,_,_=load(Path("gold803/source"));g={t:x for t,x in g.items() if t<END}
    freq=Counter();cuts={d:Counter() for d in ds};values={d:[] for d in ds};changes={d:[] for d in ds}
    sg=lambda x:int(x>6.5)-int(x<5.5)
    for u,v,_,_ in inputs(sp):
        if not all(t in g for t in (u,v,u-3600,v-3600)):continue
        freq["all_tri"]+=1;a,b=u*1000,v*1000
        pair=next(((x,z) for x,z in intervals if all(y[0]+24*H<=a and b<=y[-1]-24*H for y in x.values())),None)
        if pair is None:continue
        e,gaps_ms=pair
        freq["matched"]+=1
        counts={d:int(np.diff(np.searchsorted(x,[a,b],side="right"))[0]) for d,x in e.items()}
        s={d:sg(n*H/(b-a)) for d,n in counts.items()}
        shape={}; mr={}
        for d,y in e.items():
            l,r=np.searchsorted(y,[a,b],side="right")
            raw_gap=gaps_ms[l:r]
            assert len(raw_gap)==counts[d] and np.isfinite(raw_gap).all() and (raw_gap>=0).all()
            q=np.quantile(raw_gap,[.25,.5,.75]);med=q[1]
            mr[d]=med/((b-a)/counts[d])
            x=(q[2]-q[0])/med if med>0 else None
            shape[d]=None if x is None else int(x>1.5)-int(x<1)
            values[d].append(mr[d])
        for d,n in counts.items():
            cuts[d]["count_differs"]+=n!=counts[6]
            cuts[d]["shape_unknown"]+=shape[d] is None
            cuts[d]["shape_differs"]+=shape[d]!=shape[6]
            cuts[d]["shape_reverses"]+=shape[d] is not None and shape[6] is not None and shape[d]*shape[6]<0
            changes[d].append(abs(mr[d]-mr[6]))
            cuts[d]["symbol_differs"]+=s[d]!=s[6]
            cuts[d]["opposite"]+=s[d]*s[6]<0
            cuts[d]["total_abs_count_diff"]+=abs(n-counts[6])
    assert freq["all_tri"]==328 and freq["matched"]<=48 and cuts[6]["count_differs"]==0
    return dict(counts=freq,depth=cuts,depth_minutes_quantiles={d:list(np.quantile(np.array(v)/60000,[.1,.5,.9])) for d,v in delay.items()},
        normalized_median={d:dict(median=float(np.median(values[d])),abs_change_median=float(np.median(changes[d])),
                abs_change_max=float(np.max(changes[d]))) for d in ds}, rows=len(hs),ambiguous=amb,clock_breaks=len(gaps),tape_sha256=sha256(raw).hexdigest(),source_blob=BLOB,fit=False)
if __name__=="__main__":print(json.dumps(run(sys.argv[1],sys.argv[2]),sort_keys=True,indent=2))
