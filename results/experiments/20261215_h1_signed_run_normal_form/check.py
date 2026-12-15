import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="1ea79b7608a08ae3eb8208780a1c1d2001df2473ae82c506e78d829cd853d928"
s=raw.decode()
x='    times=r.reshape(2,6).sum(1)'
assert x in s
s=s.replace(x,'''    def normal(z):
        runs=[]
        for d in z:
            if d==0:continue
            if runs and runs[-1]*d>0:runs[-1]+=d
            else:runs.append(d)
        tot=np.abs(z).sum()
        if not runs:return np.zeros(4)
        assert abs(sum(map(abs,runs))-tot)<1e-12
        assert abs(sum(runs)-sum(z))<1e-12
        x=0.;hit=back=0
        for d in runs:
            nxt=x+d
            if not hit and abs(nxt)>=.25*tot:hit=int(np.sign(nxt))
            if abs(x)>1e-14 and (x*nxt<0 or abs(nxt)<=1e-14):back=1
            x=nxt
        return np.array([int(np.sign(x)) if abs(x)>1e-14 else 0,hit,back,abs(runs[-1])/tot])
    assert normal([1,-3])[2]==1
    total=np.abs(r).sum()
    times=np.array([np.maximum(r,0).sum()/total if total else .5,0,0,0])''')
s=s.replace('"ratio(r)"','"normal(r)"').replace('"ratio(np.roll(r,3))"','"normal(np.roll(r,3))"').replace("np.array([.5,.5])","np.zeros(4)")
x='    s=s.replace(x,y)\nbuf=io.StringIO()'
assert x in s
edits=[("np.zeros(27)","np.zeros(45)"),("range(15,21)","range(21,33)"),("range(21,27)","range(33,45)"),("('dates',range(15))","('dates',range(21))")]
line='for old,new in '+repr(edits)+':\n    assert old in s,old\n    s=s.replace(old,new)\n'
s=s.replace(x,'    s=s.replace(x,y)\n'+line+'buf=io.StringIO()')
buf_final=io.StringIO()
with contextlib.redirect_stdout(buf_final):
    exec(compile(s,str(src),'exec'))
out=json.loads(buf_final.getvalue())
for year,item in out['years'].items():
    checks={'2020':.5663746411335464,'2021':.5319915720695582}
    assert abs(item['scores']['ohlc']['ba']-checks[year])<1e-12
    item['scores']={{'activity':'normal','body':'ratio'}.get(k,k):v for k,v in item['scores'].items()}
print(json.dumps(out,indent=2))
