"""Compare two frozen grammar predictions and bound hard switching."""
from pathlib import Path
from hashlib import sha256
import json,sys,numpy as np
from research.token_grammar.wickchoir import summary

def run(dataset,expected,rep):
    first,second=map(lambda x:Path(f"experiments-local/{x}/{rep}/private_predictions.npz"),dataset)
    with np.load(first,allow_pickle=False) as a,np.load(second,allow_pickle=False) as b:
        for key in ("t","y","prior","base"):assert np.array_equal(a[key],b[key])
        t,y,p,q=[a[key] for key in ("t","y","prior","base")]
        assert len(t)==expected and int(t.min())>=1483228800 and int(t.max())<1640995200
        base=q>p;pass_a=a["cross"]>p;pass_b=b["cross"]>p
        ca=pass_a!=base;cb=pass_b!=base
        pp=dict(base=q,A=a["cross"],B=b["cross"])
        pp["cross"]=(a["cross"]+b["cross"])/2
        pp["agreement"]=np.where(ca&cb,pp["cross"],q)
        pp["mean_masked"]=(a["masked_long"]+b["masked_long"])/2
        pp["mean_route"]=(a["route_front"]+b["route_front"])/2
        outcomes={}
        def ba(good):return float((good[y].mean()+good[~y].mean())/2)
        for label,mask in {"neither":~ca&~cb,"a_only":ca&~cb,"b_only":~ca&cb,"both":ca&cb}.items():
            outcomes[label]=dict(n=int(mask.sum()),baseline_wrong=int((mask&(base!=y)).sum()))
        wrong=base!=y
        union=(ca|cb)&wrong
        return dict(upper_bound_hard_router=ba(~wrong|union),upper_bound_a=ba(~wrong|(ca&wrong)),upper_bound_b=ba(~wrong|(cb&wrong)),a_b_agreement=float((pass_a==pass_b).mean()),
            digest=[sha256(f.read_bytes()).hexdigest() for f in (first,second)],outcomes=outcomes,n=expected,metrics=summary(t,y,p,pp))
if __name__=="__main__":
    rep=sys.argv[1]
    result=dict(H1=run(("norm_split_conflict_h1_1150","silent_one_core_h1_1151"),43800,rep),
                D1=run(("norm_split_conflict_d1_1050","silent_one_core_d1_1051"),1826,rep))
    print(json.dumps(result,indent=2,sort_keys=True))
