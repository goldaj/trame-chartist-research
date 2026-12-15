import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="dd11f2fbdecdb9ebce57ebf3fcafdaa40ece31f7eb5b58eef3abd5762516edd7"
s=raw.decode()
for x,y in [
("    assert normal([1,-3])[2]==1","""    assert normal([1,-3])[2]==1
    def observed(z):
        f=normal(z)
        p=np.abs(np.cumsum(z));lo=p<=.0001
        f[2]=int(np.any(lo & (np.cumsum(~lo)>0)))
        return f
    assert observed([1,-3])[2]==0 and observed([.01,-.00995])[2]==1"""),
("    W=np.array([normal(x) for x in r]);V=np.array([normal(x) for x in np.roll(r,6,axis=1)])","    C=np.array([normal(x) for x in r]);W=np.array([observed(x) for x in r]);V=np.array([observed(x) for x in np.roll(r,6,axis=1)])"),
("np.c_[core,ratio,np.zeros((len(r),3))]","np.c_[core,C]"),
('"ratio","normal","rotation"','"continuous","observed","rotation"'),
("adjusted=int(adj.sum()),scores=scores","adjusted=int(adj.sum()),coverage=dict(continuous=int(sum(obs[1][:,-2])),observed=int(sum(obs[2][:,-2])),continuous_only=int(sum((obs[1][:,-2]>0)&(obs[2][:,-2]==0))),observed_only=int(sum((obs[2][:,-2]>0)&(obs[1][:,-2]==0)))),scores=scores")]:
    if x.startswith("adjusted"):
        continue # inject into baseline script below, not wrapper
    assert x in s,x
    s=s.replace(x,y)
x="exec(compile(s,str(src),'exec'))"
assert x in s
orig="adjusted=int(adj.sum()),scores=scores"
edit="adjusted=int(adj.sum()),coverage=dict(continuous=int(sum(obs[1][:,-2])),observed=int(sum(obs[2][:,-2])),continuous_only=int(sum((obs[1][:,-2]>0)&(obs[2][:,-2]==0))),observed_only=int(sum((obs[2][:,-2]>0)&(obs[1][:,-2]==0)))),scores=scores"
s=s.replace(x,"s=s.replace("+repr(orig)+","+repr(edit)+")\n"+x)
buf_final2=io.StringIO()
with contextlib.redirect_stdout(buf_final2):
    exec(compile(s,str(src),'exec'))
out=json.loads(buf_final2.getvalue())
assert abs(next(q['ba'] for q in out['scores'] if q['arm']=='continuous')-.5408003678187552)<1e-12
print(json.dumps(out,indent=2))
