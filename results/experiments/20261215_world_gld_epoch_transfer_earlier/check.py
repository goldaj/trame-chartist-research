import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
s=raw.decode()
args=sys.argv[:]
b=io.StringIO()
with contextlib.redirect_stdout(b):
    exec(compile(s,str(src),'exec'),{})
old=json.loads(b.getvalue())
assert abs(old['results']['2005']['arms']['base']['ba']-.5167020803478777)<1e-12
assert abs(old['results']['2010']['arms']['strict']['ba']-.512748925235954)<1e-12
for a,c in [
("('2010','2014'),('2015','2019')","('2010','2014')"),
("(o>=np.datetime64('2019'))&(t<np.datetime64('2022'))","(o>=np.datetime64('2014'))&(t<np.datetime64('2019'))"),
("assert W0.sum()==756","assert W0.sum()>=1250"),
("for older in ('2005','2010'):","for older in ('2005',):"),
("_minus_2015_","_minus_2010_"),("bs(A['2015'][k])","bs(A['2010'][k])")]:
    assert a in s,a
    s=s.replace(a,c)
sys.argv=args[:]
with contextlib.redirect_stdout(b2:=io.StringIO()):
    exec(compile(s,str(src),'exec'),{})
out=json.loads(b2.getvalue())
assert out['n_train']==1005
out['old_lot_reproduced']={k:old['results'][k] for k in ('2005','2010')}
print(json.dumps(out,indent=2))
