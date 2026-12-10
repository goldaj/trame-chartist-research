"""Coarse relations between frozen cross-market token forecasts."""
import json
import sys
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.trame_parallel.world_fields import group
from research.trame_parallel.world_failure_budget import PINS,NAMES

R=np.array([[0,2,1],[2,2,2],[1,2,0]])
ONE=np.eye(3)


def measure(y,p,prev):
    z=p.argmax(1)
    return dict(correct=int((z==y).sum()),
                changed_correct=int(((z==y)&(y!=prev)).sum()),
                brier=float(np.square(p-ONE[y]).sum(1).mean()))


def audit(x,y):
    p=x[:,:,None]*y[:,None,:]
    return np.column_stack([p[:,R==i].sum(1) for i in range(3)]),ONE[R[x.argmax(1),y.argmax(1)]]


def main(paths):
    a,b=audit(ONE[[0,0,1]],ONE[[0,2,1]])
    np.testing.assert_array_equal(a,ONE[[0,1,2]])
    np.testing.assert_array_equal(a,b)
    out={}
    for (h,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d['t'].astype('datetime64[s]')
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64('2022-01-01')
            adjacent=np.diff(t)==np.timedelta64(3600 if h=='H1' else 86400,'s')
            out[h]={}
            for m in NAMES[1:3]:
                k=NAMES[0]; a=d[k+'_mask']==2; b=d[m+'_mask']==2
                keep=adjacent&a[1:]&a[:-1]&b[1:]&b[:-1]
                row={}
                for j,label in ((0,'last_return'),(2,'first_break')):
                    data=[]
                    for v in (k,m):
                        w=d[v+'_payload']; p=d[v+'_conditional_word']
                        q,y=group(p[1:][keep],w[1:][keep],(j,))
                        old=(w[:-1][keep]//3**j)%3
                        data.append((q,y,old))
                    (x,s,u),(y,r,v)=data
                    truth=R[s,r];prev=R[u,v]
                    q,z=audit(x,y)
                    np.testing.assert_allclose(q.sum(1),1)
                    row[label]=dict(n=len(truth),changed=int((truth!=prev).sum()),
                       state_count=np.bincount(truth,minlength=3).tolist(),
                       scores={name:measure(truth,probs,prev) for name,probs in
                                   (('joint_projection',q),('local_top1',z),('carry',ONE[prev]))})
                out[h][m]=row
        out[h]['archive_sha256']=pin
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    main(list(map(Path,sys.argv[1:])))
