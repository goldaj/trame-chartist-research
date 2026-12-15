import sys,hashlib,io,contextlib,json
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="1ea79b7608a08ae3eb8208780a1c1d2001df2473ae82c506e78d829cd853d928"
s=raw.decode()
x='    times=r.reshape(2,6).sum(1)'
assert x in s
s=s.replace(x,'''    def equal(z):
        W=np.abs(z);e=W.cumsum();w=e[-1]/2
        if w==0:return np.array([.5,.5])
        b=np.r_[0,e[:-1]]
        whole=np.arange(3)*w
        part=np.maximum(0,np.minimum(e[:,None],whole[1:])-np.maximum(b[:,None],whole[:-1]))
        assert np.max(np.abs(part.sum(0)-w))<1e-12
        assert abs(np.sum(part*np.sign(z)[:,None])-z.sum())<1e-12
        return part[z>0].sum(0)/w
    times=ratio(r)''')
s=s.replace('"ratio(r)"','"equal(r)"').replace('"ratio(np.roll(r,3))"','"equal(np.roll(r,3))"')
buf_final=io.StringIO()
with contextlib.redirect_stdout(buf_final):
    exec(compile(s,str(src),'exec'))
out=json.loads(buf_final.getvalue())
for year,item in out['years'].items():
    checks={'2020':.5648927386884542,'2021':.531325669821161}
    assert abs(item['scores']['body']['ba']-checks[year])<1e-12
    item['scores']={{'activity':'equal','body':'fixed'}.get(k,k):v for k,v in item['scores'].items()}
print(json.dumps(out,indent=2))
