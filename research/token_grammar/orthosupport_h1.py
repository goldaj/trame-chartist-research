"""Audit decision diversity without choosing a model after seeing the labels."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PROTOCOL="1dd65e389c45e3bb8f64e5950098845d75425924"
NEW=(534,536,539,546,547,550,551)
OLD=tuple(range(507,520))
def score(y,a):
    return sum((a[y==i]==i).mean() for i in (0,1))/2
def counts(z,good):
    return dict(changed=int(z.sum()),repairs=int((z&~good).sum()),harms=int((z&good).sum()))
def check():
    y=np.array([0,1,1,0])
    base=np.array([0,0,1,0],bool)
    m=np.array([1,1,0,0],bool);good=base==y
    assert counts(m,good)==dict(changed=2,repairs=1,harms=1)
    assert score(y,base^(m&~good))==1.
def run(out):
    check();z,ref=tr.hourly(Path("."),54);t,y,p,q=(z[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    base=q>p;good=base==y
    info={};masks=[]
    for i in (*OLD,*NEW):
        path=Path(f"exotic{i}/a/private_predictions.npz")
        with np.load(path) as a:
            for k,v in (("t",t),("y",y),("prior",p),("base",q)):
                np.testing.assert_array_equal(a[k],v)
            f=(a["cross"]>p)!=base
        masks.append(f)
        info[i]=dict(source_sha256=sha256(path.read_bytes()).hexdigest(),**counts(f,good))
    m=np.stack(masks)
    old=m[:len(OLD)].any(0);nn=m[len(OLD):]
    new=nn.any(0);fresh=new&~old
    for i,a in zip(NEW,nn):
        info[i].update(fresh_vs_old=counts(a&~old,good),exclusive=counts(a&~old&(nn.sum(0)==1),good))
    bands=np.digitize(abs(q-p),[.01,.03],right=True);rs={}
    for i in range(3):
        b=bands==i
        rs[i]=dict(total=int(b.sum()),new=counts(b&new,good),fresh=counts(b&fresh,good))
    total=old|new
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      reference_sha256=ref,source=info,cohort=len(t),old=counts(old,good),new=counts(new,good),fresh=counts(fresh,good),
      bands=rs,cut_ba=score(y,base),old_ceiling=score(y,base^(old&~good)),expanded_ceiling=score(y,base^(total&~good)))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
