import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="dd11f2fbdecdb9ebce57ebf3fcafdaa40ece31f7eb5b58eef3abd5762516edd7"
s=raw.decode()
for x,y in [
("    assert normal([1,-3])[2]==1","""    assert normal([1,-3])[2]==1
    def tally(x,mode):
        q=normal(x)
        outside=armed=False;exact=total=0
        for v in np.abs(np.cumsum(x)):
            if v>.0005:outside=armed=True
            if v<=.0001 and outside:total+=1
            if v<=.0001 and armed:exact+=1;armed=False
        assert exact<=total
        q[2]=[int(exact>0),exact/12,total/24][mode]
        return q
    a=np.diff([0,.001,.00001,.00002,.002,0,.00001])
    assert tally(a,1)[2]==2/12 and tally(a,2)[2]==4/24"""),
("    W=np.array([normal(x) for x in r]);V=np.array([normal(x) for x in np.roll(r,6,axis=1)])","    C,W,V=[np.array([tally(x,k) for x in r]) for k in range(3)]"),
("np.c_[core,ratio,np.zeros((len(r),3))]","np.c_[core,C]"),
('"ratio","normal","rotation"','"binary","events","occupancy"')]:
    assert x in s,x
    s=s.replace(x,y)
match="adjusted=int(adj.sum()),scores=scores"
edit="adjusted=int(adj.sum()),event_days=int(sum(obs[1][:,-2]>0)),multiple=int(sum(obs[2][:,-2]>1/12)),dwell_excess=int(sum(obs[3][:,-2]*24>obs[2][:,-2]*12+1e-10)),scores=scores"
x="exec(compile(s,str(src),'exec'))"
assert x in s
s=s.replace(x,"s=s.replace("+repr(match)+","+repr(edit)+")\n"+x)
O_BUF=io.StringIO()
with contextlib.redirect_stdout(O_BUF):
    exec(compile(s,str(src),'exec'))
out=json.loads(O_BUF.getvalue())
assert abs(next(q['ba'] for q in out['scores'] if q['arm']=='binary')-.5470712672973166)<1e-12
print(json.dumps(out,indent=2))
