"""Audit decision coverage only. No fitted model and no case-by-case publication."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_d1.anchormark_d1 import record
from research.s3r_d1.compass_d1 import END

PROTOCOL="7811351c4031b3dccf2346db6b04b35f3fbf18c0"
PINS={
 201: ('quadshift', '8d8f2c8074b65a4dabe0b40711f4d7a15bc68739e5e09b55e463c72a4edbaf77'),
 202: ('mesh', 'daecac7850b9ee34e83d266cf0d8cdf31eae8fc3a058d15733e6664423c433f1'),
 203: ('netting', '59485fa0dfb73ab9a0e61309626b5426836e633e07ef6a4d8c570e4c1dc2796d'),
 204: ('landmark', '6363d18c3b2c2d08943568154046a7212760953fd91393bdab792f73ee6037e7'),
 205: ('dither', 'e124770ec7aefe2e9d0e3dbdd54dabe43d716da20a09e4b36b5a0b7e2a2c62b6'),
 206: ('w32_t120', '748cf6b7619b1a7e133b8edd42f122eb478963a734bc98a0844a57873396d8e5'),
 207: ('scaleecho', '9587c874a8b83589a5e36ec374881e1ec23859320a807ed4fefe483bfa15d635'),
 208: ('slidecode', 'bbf21bdcbd8f5f2d8d9f1c24f6df3d3ee600d341c0efe917454705d475da4172'),
 209: ('carryshape', 'f653fb48cd581dc566fb65ce3fc3faa36abc9a0688c03f16d4a84b51d79938ca'),
 210: ('fiatweather', 'f981b5830a2801a23337ba1218b3fd535e367f07c44161ebfbba914d01009b77'),
 211: ('bulktail', 'fb776c375cd44f408297a96311c80d44145268e660f1d49700db44380b0faae3'),
 212: ('stratum', 'd9cf7c5f56470c824359787c09c63e4a1542208afa8bb6c210439c65d829a8da'),
 214: ('semaphore', 'ccec6073bc392019062605323a501099fe4962b3f1065a840545e2fb16fbd4a3'),
 215: ('fog', '2321c8805797a7b7e5d3db83f1bc4ffae8d994e67b15e651939a805a1698cf9f'),
 216: ('bridgebend', 'e5abe60835f87152abc563a24b933630e6699141ae9bc478e3cdfd5738856dde'),
 217: ('dovetail', '6ccd14ed73ac7842311285dbc84189ba29098929830592635e1047964e1a0454'),
 218: ('palindrome', 'b66e7da5e37c935fe8bb1cf1413e93715db6bdd33af9d7e72d908bd0ef288f75'),
 219: ('vowels', '0a7957e920169f1fb45f1800a6edad80897a89ef2a7cad5774998313c3cb0b13'),
 220: ('clockface', '33d9155451e19ce89f34d444d1430828ac332261d9996d2bec630bdcbe2965ec'),
 222: ('masonry', '32794dceafc81b05b10f64ef9a64a95a7d628ee1fa42177b7791183e6b7cc0c1'),
 224: ('relayvolume', '3aefb794589bab79104525f137ff29266b004c2ba56d4c363677b85291aa01bc'),
 225: ('breathing', '2e6941f05df8796b155845a8b1aa2199e6c708bbc0a0be9569305871792e1b24'),
}


def audit(y,base,preds,names):
    err=base!=y
    weights=np.where(y,.5/y.sum(),.5/(~y).sum())
    mass=lambda cases:float(weights[cases].sum())
    baseline=mass(~err)
    raw_n=len(preds)
    profiles, i=np.unique(preds,axis=0,return_index=True)
    order=np.sort(i)
    preds=preds[order]
    names=[names[ii] for ii in order]
    diff=preds!=base[None,:]
    votes=diff.sum(0)
    score={}
    strict=len(preds)//2+1
    for k in sorted({1,2,3,5,strict}):
        allowed=votes>=k
        fix=err&allowed
        harm=(~err)&allowed
        score[k]=dict(touched=int(allowed.sum()),touched_weight=mass(allowed),
          errors_touched=int(fix.sum()),error_weight=mass(fix),correct_touched=int(harm.sum()),
          correct_weight=mass(harm),oracle=baseline+mass(fix), vote_ba=mass((base^allowed)==y),
          fraction_to_70_if_no_harm=(.70-baseline)/mass(fix) if mass(fix)>0 else None)
        assert np.isclose(mass(allowed),mass(fix)+mass(harm))
    vote=votes>=strict
    majority=mass((base^vote)==y)
    assert np.isclose(majority,score[strict]["oracle"]-score[strict]["correct_weight"])
    return dict(n=len(y),baseline=baseline,baseline_errors=int(err.sum()),coverage=score,
        majority_ba=majority,majority_changed=int(vote.sum()),
        unique_profiles=len(preds),requested_profiles=raw_n,strict_majority=strict,
        source_contributions={name:dict(unique_errors=int((d&err&(votes==1)).sum()),
          unique_error_weight=mass(d&err&(votes==1))) for name,d in zip(names,diff)})


def check():
    y=np.array([1,1,0,0],dtype=bool)
    ref=np.array([1,0,0,1],dtype=bool)
    preds=np.array([y]*5+[ref]*4)
    a=audit(y,ref,preds,list(range(9)))
    assert a["baseline"]==.5 and a["unique_profiles"]==2
    assert a["coverage"][1]["oracle"]==1. and a["majority_ba"]==.5
    preds[0,0]=False
    a=audit(y,ref,preds,list(range(9)))
    assert a["coverage"][1]["correct_touched"]==1 and a["coverage"][2]["correct_touched"]==0
    assert a["coverage"][2]["vote_ba"]==1.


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
