from valid_oracle_manifest import REFS
from pathlib import Path
from collections import defaultdict
import hashlib,json,numpy as np,sys
MAPPED={'H':{765:('prior_relay','2f28137f6087d23ca6893cd2b0295a6b9ec453c2'),720:('priors_frozen','9da2daf11f8ea32b0677b69163afc039a84afa21')},
        'D':{681:('prior_relay','e6d37a95293818453672e3d9941c43b513a05b24'),635:('priors_frozen','359dc824777e2654e27cdf7322acbbe6f4ccfa49')}}
def run(reg):
    out={}
    for h,v in reg.items():
        p=REFS[h][1];x=defaultdict(list);k=defaultdict(list)
        for q in v['candidates']:
            j=q['id'];f=Path(f'{p}{j:02d}')/'a/private_predictions.npz'
            assert f.stat().st_size==q['bytes'] and hashlib.sha256(f.read_bytes()).hexdigest()==q['sha256']
            with np.load(f,allow_pickle=False) as Z:
                cols=set(Z.files)
            if j in MAPPED[h]:
                assert MAPPED[h][j][0] in cols
            keys=tuple(sorted(s for s in cols if ('prior' in s or 'threshold' in s) and 'train' not in s))
            x[keys].append(j)
            for s in keys:k[s].append(j)
        out[h]=dict(n=len(v['candidates']),documented=MAPPED[h],signatures=[dict(fields=keys,n=len(J),examples=[J[i] for i in sorted(set([0,len(J)//2,len(J)-1]))],ids=J) for keys,J in sorted(x.items())])
    return out
if __name__=='__main__':print(json.dumps(run(json.loads(Path(sys.argv[1]).read_text())),indent=2))
