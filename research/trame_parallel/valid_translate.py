"""Audit support of the same price-volume translation at both horizons."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import json
from research.token_grammar.translate_h1_1015 import tr,check,make,read
from research.trame_parallel.valid_midnight_marker import check_midnight
def measure(t,h,end):
    m,u,_=make(t,h,end);a=m['front'][:,-4];b=m['alt'][:,-4];c=m['global_conflict'][:,-4]
    assert np.all((a==0)|((c>0)&(c<=a)))
    return dict(n=len(end),coverage=int(u.sum()),front=int((a>0).sum()),alternating=int((b>0).sum()),global_bad=int((c>0).sum()),first_delayed=int((a>c).sum()),front_diff_alternating=int((a!=b).sum()))
def run():
    check();check_midnight(1577836800)
    f=Path('input');assert sha256(tr.files(f,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    t,h=read('H1',f,tr.H1);a,_=tr.hourly(Path('.'),54);b,_=tr.daily_record(Path('.'),38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    return dict(h1=measure(t,h,a['t']-3*tr.H1),d1=measure(t,h,b['t']-2*tr.DAY),h1_sha256=tr.SOURCE)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
