import hashlib,sys
from pathlib import Path
p=Path(sys.argv.pop(1));raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"
s=raw.decode()
i=s.index('rows=json.loads');j=s.index('dates=np.array',i)
s=s[:i]+'''import csv
pin="c06b238128a10fa8c994584116e7db9530061dbf2252764871f96cba351a13de"
assert hashlib.sha256(source.read_bytes()).hexdigest()==pin
rows=[]
for d in csv.DictReader(source.open()):
    if d["observation_date"]>="2022-01-01":break
    try:v=float(d["DCOILBRENTEU"])
    except ValueError:continue
    if np.isfinite(v) and v>0:rows.append((d["observation_date"],v))
assert len(rows)==1780 and rows[-1][0]<"2022"
'''+s[j:]
s=s.replace("ok[origin[:,None]-np.arange(10,-1,-1)]","ok[origin[:,None]-np.arange(10,-1,-1)]")
s=s[:s.index('train=[')]+'''train=(t<np.datetime64("2019"))
V=R[:,-8:]
cut=np.median(np.abs(V[train]))
tokens=np.array([process(v) for v in (np.sign(V).astype(int)*(1+(np.abs(V)>cut))).tolist()])
pred={k:fit(v,train) for k,v in dict(base=U,strict=np.c_[U,tokens[:,0,0]],first=np.c_[U,tokens[:,1,0]]).items()}
pred["persistence"]=(R[:,-1]>0).astype(float)
out={}
for lbl,lo,hi in [("2019-20","2019","2021"),("2021","2021","2022")]:
    m=(o>=np.datetime64(lo))&(t<np.datetime64(hi))
    base=pred["base"]>.5
    C=[np.flatnonzero(m&(M==j)) for j in np.unique(M[m])]
    idx=np.random.default_rng(42).integers(len(C),size=(4096,len(C)))
    assert not np.any(train&m)
    out[lbl]={}
    for k,v in pred.items():
        b=score(m,v,base)
        d=((v>.5)==y).astype(int)-(base==y).astype(int)
        N=np.stack([np.bincount(y[t].astype(int),minlength=2) for t in C])
        W=np.stack([np.bincount(y[t].astype(int),weights=d[t],minlength=2) for t in C])
        val=50*(W[idx].sum(1)/N[idx].sum(1)).sum(1)
        b["ci_pp"]=np.quantile(val,[.025,.975]).tolist()
        b["brier"]=float(np.mean((v[m]-y[m])**2))
        out[lbl][k]=b
print(json.dumps(dict(n_observations=len(rows),n_train=int(train.sum()),source_sha=pin,results=out),indent=2))
'''
exec(compile(s,str(p),"exec"))
