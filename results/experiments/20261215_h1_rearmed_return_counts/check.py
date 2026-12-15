import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="8696061dcf5a66df2f3944bf11412f2659e65fb4f063b227b803a11c5691b0b7"
s=raw.decode()
i=s.index('    def observed(z,exit0=');j=s.index('"""),',i)
s=s[:i]+'''    def tally(x,mode):
        q=normal(x)
        outside=armed=False;exact=total=0
        for v in np.abs(np.cumsum(x)):
            if v>.0005:outside=armed=True
            if v<=.0001 and outside:total+=1
            if v<=.0001 and armed:exact+=1;armed=False
        assert exact<=total
        q[2]=[int(exact>0),exact/6,total/12][mode]
        return q
    a=np.diff([0,.001,.00001,.00002,.002,0,.00001])
    assert tally(a,1)[2]==2/6 and tally(a,2)[2]==4/12'''+s[j:]
for x,y in [
("times=observed(r)","times=tally(r,0)"),('"observed(r,.0005)"','"tally(r,1)"'),
('"observed(np.roll(r,3),.0005)"','"tally(r,2)"'),
(".5653526178572115",".565752912046309"),(".5337509369668858",".5314574996409619")]:
    assert x in s,x
    s=s.replace(x,y)
FINAL_BUF3=io.StringIO()
with contextlib.redirect_stdout(FINAL_BUF3):
    exec(compile(s,str(src),'exec'))
out=json.loads(FINAL_BUF3.getvalue())
for yr in (2020,2021):
    m=(years==yr)&ok
    q=out['years'][str(yr)]
    a=X[m,31]*6;b=X[m,43]*12
    assert np.all(a<=b+1e-10)
    q['paths_last_slot']={'events':int(sum(a>0)),'multiple':int(sum(a>1)),'dwell_excess':int(sum(b>a+1e-10))}
    q['scores']={{'single':'binary','dual':'events','rotation':'occupancy'}.get(k,k):v for k,v in q['scores'].items()}
print(json.dumps(out,indent=2))
