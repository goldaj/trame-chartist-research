import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="a3a7c706963a377351c98d07e005cf2ae29e6fafa94271558c73d94e1f9c335f"
s=raw.decode()
for x,y in [
("    assert normal([1,-3])[2]==1","""    assert normal([1,-3])[2]==1
    def observed(z,exit0=.0001):
        f=normal(z)
        p=np.abs(np.cumsum(z));lo=p<=.0001
        f[2]=int(np.any(lo & (np.cumsum(p>exit0)>0)))
        return f
    assert observed([.0002,-.00015])[2]==1 and observed([.0002,-.00015],.0005)[2]==0
    assert observed([.0006,-.00055],.0005)[2]==1"""),
("times=np.array([np.maximum(r,0).sum()/total if total else .5,0,0,0])","times=observed(r)"),
('"normal(r)"','"observed(r,.0005)"'),
('"normal(np.roll(r,3))"','"observed(np.roll(r,3),.0005)"')]:
    assert x in s,x
    s=s.replace(x,y)
buf_final2=io.StringIO()
with contextlib.redirect_stdout(buf_final2):
    exec(compile(s,str(src),'exec'))
out=json.loads(buf_final2.getvalue())
for yr in (2020,2021):
    y0=out['years'][str(yr)]
    assert abs(y0['scores']['ratio']['ba']-{2020:.5653526178572115,2021:.5337509369668858}[yr])<1e-12
    m=(years==yr)&ok
    a=X[m][:,[11,15,19]].astype(bool)
    b=X[m][:,[23,27,31]].astype(bool)
    assert np.all(~b|a)
    y0['paths_last_slot']={'single':int(sum(a[:,-1])),'dual':int(sum(b[:,-1]))}
    y0['scores']={{'normal':'dual','ratio':'single'}.get(k,k):v for k,v in y0['scores'].items()}
print(json.dumps(out,indent=2))
