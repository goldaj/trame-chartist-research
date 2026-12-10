"""Diagnostic projections of already frozen conditional word probabilities."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import sys,json
from research.trame_parallel.world_failure_budget import PINS,NAMES
K=np.arange(27)
def projection(ii):
    return sum(((K//(3**a))%3)*3**j for j,a in enumerate(ii))
def group(p,w,ii):
    a=projection(ii);L=3**len(ii)
    q=p@np.eye(L)[a]
    np.testing.assert_allclose(q.sum(1),p.sum(1),atol=1e-12)
    return q,a[w]
def run(paths):
    assert np.array_equal(projection((0,1,2)),K)
    f=np.ones((1,27))/27
    np.testing.assert_allclose(group(f,np.array([11]),(0,))[0],np.full((1,3),1/3))
    out={}
    for (h,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        fields={};hits={};meta=[]
        with np.load(p,allow_pickle=False) as d:
            t=d["t"].astype("datetime64[s]")
            assert len(t)==n and t.max()<np.datetime64("2022-01-01")
            for name in NAMES:
                s=d[name+"_mask"];w=d[name+"_payload"];valid=s==2
                avail=d[name+"_conditional_mask"].argmax(1)==s
                probs=d[name+"_conditional_word"]
                if name in NAMES[3:]:
                    meta.append(avail&(~valid|(probs.argmax(1)==w)));continue
                row={};fields[name]=row
                for ii in ((0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)):
                    k="".join(map(str,ii));q,y=group(probs,w,ii)
                    z=q.argmax(1)==y
                    hits.setdefault(k,[]).append(avail&(~valid|z))
                    row[k]={"new_count":int(valid.sum()),"exact_when_new":float(z[valid].mean()),
                            "bits_when_new":float(-np.log2(q[valid][np.arange(valid.sum()),y[valid]]).mean())}
                no_info=(np.bincount(w[valid],minlength=27)>0).sum()
                row["distinct_payloads_seen"]=int(no_info)
        joint={k:int(np.stack(z+meta).all(0).sum()) for k,z in hits.items()}
        assert joint["012"]==count
        out[h]=dict(n=n,joint_projected_counts=joint,fields=fields,archive_sha256=pin)
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":run(list(map(Path,sys.argv[1:])))
