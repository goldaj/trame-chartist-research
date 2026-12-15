import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="2fa871c5ac97f6713dad76d2357b9fbe0e55ca43722f99c474009e09c40ac3a4"
s=raw.decode()
for x,y in [
("def observed(z):","def observed(z,exit0=.0001):"),
("np.cumsum(~lo)","np.cumsum(p>exit0)"),
("C=np.array([normal(x) for x in r]);W=np.array([observed(x) for x in r]);V=np.array([observed(x) for x in np.roll(r,6,axis=1)])",
 "C=np.array([observed(x) for x in r]);W=np.array([observed(x,.0005) for x in r]);V=np.array([observed(x,.0005) for x in np.roll(r,6,axis=1)])"),
(".5408003678187552",".5455453263003684")]:
    assert x in s,x
    s=s.replace(x,y)
FINAL_BUF=io.StringIO()
with contextlib.redirect_stdout(FINAL_BUF):
    exec(compile(s,str(src),'exec'))
out=json.loads(FINAL_BUF.getvalue())
assert out['coverage']['observed_only']==0
out['coverage']={{'continuous':'single','observed':'dual','continuous_only':'single_only','observed_only':'dual_only'}[k]:v for k,v in out['coverage'].items()}
for a in out['scores']:a['arm']={'continuous':'single','observed':'dual'}.get(a['arm'],a['arm'])
print(json.dumps(out,indent=2))
