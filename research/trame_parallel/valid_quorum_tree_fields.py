"""Audit which fields drive the frozen quorum trees, without selecting models."""
import json
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from sklearn.tree import DecisionTreeRegressor
from research.token_grammar import quorumtree_h1_1040 as h,quorumtree_d1_940 as d
PINS={"H1":"057fc5aea5cabe7729bc74ded5889b6c1b19bf9f8f9a91043ac71dad873de572",
      "D1":"7fa8c6c01266977aca84054ab8125a5e118ef4c435e27456f9ec1de8e550b5ac"}
NAMES=("front","fixed_a","fixed_b","soft","matched","duration","simple")
def run():
    output={}
    for hz,mod in (("H1",h),("D1",d)):
        records=[]
        class AuditTree(DecisionTreeRegressor):
            def fit(self,X,y,*args,**kwargs):
                r=super().fit(X,y,*args,**kwargs)
                s=self.tree_.feature;f=s[s>=0]
                records.append(dict(depth=self.max_depth,nonleaf=int(len(f)),boundary_nodes=int(np.sum(f>=6)),fields=sorted(set(f.tolist()))))
                return r
        before=mod.DecisionTreeRegressor
        mod.DecisionTreeRegressor=AuditTree
        try:
            with TemporaryDirectory() as b:
                mod.run(Path(b))
                assert sha256(Path(b,'private_predictions.npz').read_bytes()).hexdigest()==PINS[hz]
        finally:
            mod.DecisionTreeRegressor=before
        assert len(records)==len(NAMES)*4
        by={};total={}
        for i,k in enumerate(NAMES):
            for j,train in enumerate(("long","early")):
                for l,depth in enumerate((2,4)):
                    r=records[i*4+j*2+l]
                    assert r["depth"]==depth
                    by[f"{k}_{train}_{depth}"]=r
                    a=total.setdefault(f"{train}_{depth}",[0,0])
                    a[0]+=r['nonleaf'];a[1]+=r['boundary_nodes']
        output[hz]=dict(all_trees=total,main_front={k:v for k,v in by.items() if k.startswith('front')},main_soft=by['soft_long_2'])
    return output
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
