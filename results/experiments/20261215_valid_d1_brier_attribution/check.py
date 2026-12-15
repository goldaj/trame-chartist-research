import hashlib,sys
from pathlib import Path
src=Path(sys.argv.pop(4)).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='a4b10e4c280b3aa769d9670172ee51ec592d7ab07df883896f23e30341443a04'
exec(compile(src.decode().split("out={'n_train'",1)[0],"ordinal/pinned","exec"))
from sklearn.metrics import roc_auc_score
def count(y,p,a,b):
    v0=a>p;v1=b>p;h=v0==y;j=v1==y
    d=(b-y)**2-(a-y)**2
    W=np.where(y,.5/sum(y),.5/sum(~y));assert abs(W.sum()-1)<1e-12
    cells={'same_correct':h&j,'same_wrong':~h&~j,'repairs':~h&j,'harms':h&~j}
    parts={k:dict(n=int(v.sum()),delta_brier=float(d[v].sum()/len(y)),ba_weight=float(W[v].sum())) for k,v in cells.items()}
    assert abs(sum(v['delta_brier'] for v in parts.values())-d.mean())<1e-12
    ba=float(W[h].sum());oracle=float(W[h|j].sum());need=.60-ba
    total=parts['repairs']['ba_weight']+parts['harms']['ba_weight']
    return dict(cells=parts,base_ba=ba,oracle=oracle,delta_brier=float(d.mean()),auc=[roc_auc_score(y,x) for x in (a,b,a-p,b-p)],
                needed_fraction_of_ideal_repair_weight=(need/parts['repairs']['ba_weight'] if parts['repairs']['ba_weight'] else None),all_changes_hypothetical_precision=(1+need/total)/2 if total else None)
f=count(np.array([1,1,0,0],bool),.5,np.array([.7,.4,.7,.42]),np.array([.6,.6,.75,.61]))
assert f['base_ba']==.5 and f['oracle']==.75 and all(v['n']==1 for v in f['cells'].values())
out={}
for yr in (2020,2021):
    m=years==yr
    out[yr]=count(y[m],p[m],base[m],arms['ordinal'][m])
print(json.dumps(out,indent=2))
