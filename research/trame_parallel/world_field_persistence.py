"""Audit conditional field accuracy against exact previous-field carry."""
from pathlib import Path
from hashlib import sha256
import json
import sys
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_fields import group


def stats(y,prev,p):
    changed=y!=prev
    correct=p==y
    assert y.shape==prev.shape==p.shape
    return dict(n=len(y),changed=int(changed.sum()),
                stable_correct=int((correct&~changed).sum()),
                changed_correct=int((correct&changed).sum()),
                carry_correct=int((~changed).sum()))


def main(paths):
    assert stats(np.array([1,1]),np.array([0,1]),np.array([1,0]))==dict(
        n=2,changed=1,stable_correct=0,changed_correct=1,carry_correct=1)
    out={}
    for (h,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        out[h]={}
        with np.load(p,allow_pickle=False) as d:
            t=d['t'].astype('datetime64[s]')
            assert len(t)==n and np.all(t[:-1]<t[1:]) and t.max()<np.datetime64('2022-01-01')
            adjacent=np.diff(t)==np.timedelta64(3600 if h=='H1' else 86400,'s')
            for name in NAMES[:3]:
                s=d[name+'_mask']; w=d[name+'_payload']; p=d[name+'_conditional_word']
                eligible=adjacent&(s[1:]==2)&(s[:-1]==2)
                rows={}
                for k,label in enumerate(('last_return','path_efficiency','first_break')):
                    probs,curr=group(p[1:][eligible],w[1:][eligible],(k,))
                    prev=(w[:-1][eligible]//3**k)%3
                    rows[label]=stats(curr,prev,probs.argmax(1))
                out[h][name]=rows
        out[h]['sha256']=pin
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main(list(map(Path,sys.argv[1:])))
