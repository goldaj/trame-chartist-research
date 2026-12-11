"""Use the independent 2021 Offing node tape without stitching it to 0xb10c."""
import json,sys,numpy as np
from hashlib import sha1,sha256
from pathlib import Path
from collections import Counter
from datetime import datetime,timezone
from research.trame_parallel.world_index_gold_joint_support import inputs,load,END
from research.token_grammar.arrivalspan_h1 import parse
H=3600000
BLOB="f0dfd3b829fc9710e008cb501139753f1695b4eb"
def run(folder,sp):
    raw=Path(folder).read_bytes()
    assert len(raw)==950649 and sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==BLOB
    book,amb=parse(raw)
    assert all(1_609_459_200_000<=v<END*1000 for v in book.values())
    hs=np.array(sorted(book));times=np.array([book[i] for i in hs])
    tol=np.diff(times);gaps=np.flatnonzero((np.diff(hs)!=1)|(tol<0))
    boundaries=np.r_[0,gaps+1,len(hs)]
    intervals=[]
    for a,b in zip(boundaries,boundaries[1:]):
        z=times[a:b];u=z[6:]+H
        if len(u)>48 and np.all(np.diff(u)>=0):intervals.append(u)
    g,_,_,_,_=load(Path("gold803/source"));g={t:x for t,x in g.items() if t<END}
    freq=Counter();cuts=Counter()
    for u,v,_,_ in inputs(sp):
        if not all(t in g for t in (u,v,u-3600,v-3600)):continue
        freq["all_tri"]+=1;a,b=u*1000,v*1000
        if a<times.min() or b>times.max():continue
        freq["in_nominal_clock"]+=1
        e=next((x for x in intervals if x[0]+24*H<=a and b<=x[-1]-24*H),None)
        if e is None:continue
        freq["exact_offing"]+=1
        i,j,k,l=np.searchsorted(e,[a-H,b-H,a,b],side="right")
        n=(l-k)*H/(b-a);lag=(j-i)*H/(b-a)
        sg=lambda x:int(x>6.5)-int(x<5.5)
        cuts["lag_changes_symbol"]+=sg(n)!=sg(lag)
        cuts["strict_opposite"]+=sg(n)*sg(lag)<0
    return dict(counts=freq,clock_compare=cuts,rows=len(hs),ambiguous=amb,clock_breaks=len(gaps),
        tape_sha256=sha256(raw).hexdigest(),source_blob=BLOB,fit=False)
if __name__=="__main__":print(json.dumps(run(sys.argv[1],sys.argv[2]),sort_keys=True,indent=2))
