"""Audit decision coverage only. No fitted model and no case-by-case publication."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_d1.anchormark_d1 import record
from research.s3r_d1.compass_d1 import END

PROTOCOL="b396efb6cb960fd3ce9c31e1618c7d1bab4cb361"
PINS={
 188:("dyckwalk","342cef6f4b725e705f1fa2bb5ed9484b8ab6e895bd16f7f1d30a3f3c8f637f05"),
 189:("tollgate","0a7bd53ba49eb0fb1e20f7a0fe324055c71cc4ac84ec9f01220f1b32cbb795e9"),
 190:("feedback","06f2718e06a966693042082603e9da769e18204f47d423dd2e46ea05af24f9ab"),
 191:("counterleg","818822e0c99e97a0c37b001d407c219f7210b54cb6c42a03e7b443f195339a7e"),
 193:("offbeat","65bdf4358d922e79035ab499a427aaca96f305a782b3eda4f4d7440a9d6a6876"),
 195:("patchwork","18b3b6d39cafcca98efde8cd3f5bd8a4c173838def71aaf5c38490f723a0ce8b"),
 196:("pendulum","117b23693e2c0b4c80ef295620b81c6ca765c5bca0e333351f68d2640cddce56"),
 198:("cotmargin","4908df59861877094e2d10d839513153859fecbe80652030433842f45707637a"),
 199:("morph","18d19d3edfe68ba47296fe8d188c6d6ea53bfeb891e024dfcb3983f8ed35ecd2"),
}


def audit(y,base,preds,names):
    err=base!=y
    weights=np.where(y,.5/y.sum(),.5/(~y).sum())
    mass=lambda cases:float(weights[cases].sum())
    baseline=mass(~err)
    diff=preds!=base[None,:]
    votes=diff.sum(0)
    score={}
    for k in (1,2,3,5):
        allowed=votes>=k
        fix=err&allowed
        harm=(~err)&allowed
        score[k]=dict(touched=int(allowed.sum()),touched_weight=mass(allowed),
          errors_touched=int(fix.sum()),error_weight=mass(fix),correct_touched=int(harm.sum()),
          correct_weight=mass(harm),oracle=baseline+mass(fix))
        assert np.isclose(mass(allowed),mass(fix)+mass(harm))
    vote=votes>=5
    majority=mass((base^vote)==y)
    assert np.isclose(majority,score[5]["oracle"]-score[5]["correct_weight"])
    return dict(n=len(y),baseline=baseline,baseline_errors=int(err.sum()),coverage=score,
        majority_ba=majority,majority_changed=int(vote.sum()),
        unique_profiles=int(len(np.unique(preds,axis=0))),
        source_contributions={name:dict(unique_errors=int((d&err&(votes==1)).sum()),
          unique_error_weight=mass(d&err&(votes==1))) for name,d in zip(names,diff)})


def check():
    y=np.array([1,1,0,0],dtype=bool)
    ref=np.array([1,0,0,1],dtype=bool)
    preds=np.array([y]*5+[ref]*4)
    a=audit(y,ref,preds,list(range(9)))
    assert a["baseline"]==.5 and a["majority_ba"]==1. and a["coverage"][1]["oracle"]==1.
    preds[0,0]=False
    a=audit(y,ref,preds,list(range(9)))
    assert a["coverage"][1]["correct_touched"]==1 and a["coverage"][2]["correct_touched"]==0


def run(root,out):
    check()
    ref,rhash=record(root,38)
    assert len(ref["t"])==1826 and ref["t"].max()<END
    pred=[]
    names=[]
    for n,(name,pin) in PINS.items():
        assert sha256((root/f"daily{n}/metrics.json").read_bytes()).hexdigest()==pin
        p,_=record(root,n)
        for k in ("t","y","prior","additive"):
            np.testing.assert_array_equal(p[k],ref[k])
        assert np.all((0<=p[name])&(p[name]<=1))
        pred.append(p[name]>ref["prior"])
        names.append(f"{n}:{name}")
    result=audit(ref["y"],ref["additive"]>ref["prior"],np.array(pred),names)
    result.update(protocol=PROTOCOL,reference_hash=rhash,pins=PINS,trained=False,
                  implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps(result,sort_keys=True))


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--root",type=Path,default=Path("."))
    cli.add_argument("--out",type=Path,required=True)
    a=cli.parse_args()
    run(a.root,a.out)
