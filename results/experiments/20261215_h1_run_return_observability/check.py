import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="a3a7c706963a377351c98d07e005cf2ae29e6fafa94271558c73d94e1f9c335f"
s=raw.decode()
for x,y in [
("    assert normal([1,-3])[2]==1","""    assert normal([1,-3])[2]==1
    def observed(z):
        f=normal(z)
        p=np.abs(np.cumsum(z));lo=p<=.0001
        f[2]=int(np.any(lo & (np.cumsum(~lo)>0)))
        return f
    assert observed([1,-3])[2]==0 and observed([.01,-.00995])[2]==1"""),
("times=np.array([np.maximum(r,0).sum()/total if total else .5,0,0,0])","times=normal(r)"),
('"normal(r)"','"observed(r)"'),
('"normal(np.roll(r,3))"','"observed(np.roll(r,3))"')]:
    assert x in s,x
    s=s.replace(x,y)
buf_final2=io.StringIO()
with contextlib.redirect_stdout(buf_final2):
    exec(compile(s,str(src),'exec'))
out=json.loads(buf_final2.getvalue())
for yr in (2020,2021):
    y0=out['years'][str(yr)]
    assert abs(y0['scores']['ratio']['ba']-{2020:.565381001595333,2021:.5312002541895862}[yr])<1e-12
    m=(years==yr)&ok
    a=X[m][:,[11,15,19]].astype(bool)
    b=X[m][:,[23,27,31]].astype(bool)
    y0['paths_last_slot']={'continuous':int(sum(a[:,-1])),'near_observed':int(sum(b[:,-1])),
      'continuous_only':int(sum(a[:,-1]&~b[:,-1])),'near_only':int(sum(b[:,-1]&~a[:,-1]))}
    y0['scores']={{'normal':'near_observed','ratio':'continuous'}.get(k,k):v for k,v in y0['scores'].items()}
print(json.dumps(out,indent=2))
