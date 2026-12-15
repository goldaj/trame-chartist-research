import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="1ea79b7608a08ae3eb8208780a1c1d2001df2473ae82c506e78d829cd853d928"
s=raw.decode()
x='    times=r.reshape(2,6).sum(1)'
assert x in s
s=s.replace(x,'''    def age(z,include):
        j=np.flatnonzero(z)
        if len(j)<2:return np.ones(2)
        q=np.sign(z[j]);v=np.flatnonzero(q[1:]!=q[:-1])
        if not len(v):return np.ones(2)
        k=j[v[-1]+1]
        return np.array([(len(z)-1-k)/(len(z)-1),np.abs(z[k+int(not include):]).sum()/np.abs(z).sum()])
    assert age(np.array([1,-2,2]),True)[1]==age(np.array([1,-2,1,1]),True)[1]
    times=age(r,False)''')
s=s.replace('"ratio(r)"','"age(r,True)"').replace('"ratio(np.roll(r,3))"','"age(r[::-1],True)"').replace("np.array([.5,.5])","np.array([1.,1.])")
buf_final=io.StringIO()
with contextlib.redirect_stdout(buf_final):
    exec(compile(s,str(src),'exec'))
out=json.loads(buf_final.getvalue())
for year,item in out['years'].items():
    checks={'2020':.5663746411335464,'2021':.5319915720695582}
    assert abs(item['scores']['ohlc']['ba']-checks[year])<1e-12
    item['scores']={{'activity':'inclusive','body':'exclusive','rotation':'reverse'}.get(k,k):v for k,v in item['scores'].items()}
print(json.dumps(out,indent=2))
