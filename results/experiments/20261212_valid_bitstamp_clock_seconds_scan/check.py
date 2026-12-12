from pathlib import Path
from collections import Counter
from research.s3r_exotic.bookstate_h1_286 import unpack,replay,slices,MINUTE,ns,check
def run():
    check()
    p=Path('booktick_sources/bitstamp-2019-07-01-m0.gz');rows=list(unpack(p.read_bytes()))
    assert rows
    totals=Counter()
    for sec in range(5,60,5):
        cut=ns(MINUTE+f'{sec:02d}Z')-1
        a,b=slices(rows,cut);aa={id(msg) for _,msg in a};bb={id(msg) for _,msg in b}
        _,top1,d1=replay(a);_,top2,d2=replay(b)
        tails=(len(bb-aa),len(aa-bb))
        totals['cutoffs']+=1
        totals['native_anticipates']+=tails[0]>0
        totals['received_not_native']+=tails[1]>0
        if top1 is None or top2 is None:
            totals['invalid_either']+=1
            continue
        totals['both_valid']+=1
        totals['sides_change']+=top1[:2]!=top2[:2]
        totals['midpoint_changes']+=sum(top1[:2])!=sum(top2[:2])
        totals['spread_changes']+=(top1[1]-top1[0])!=(top2[1]-top2[0])
        totals['size_changes']+=top1[2:]!=top2[2:]
        totals['depth_changes']+=d1!=d2
        print('cutoff-second',sec,'additional native time rows',tails[0],'different prices/sizes/depth',top1[:2]!=top2[:2],top1[2:]!=top2[2:],d1!=d2)
    print(dict(totals))
if __name__=='__main__':run()
