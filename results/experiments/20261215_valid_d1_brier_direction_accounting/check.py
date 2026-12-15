from pathlib import Path
import contextlib,io,sys,hashlib,json
import numpy as np
W=list(zip(map(Path,sys.argv[1:4]),('large','same','fixed')))
tpl=Path(sys.argv[4])
pins=["aebd8187651917df8a71e64eb063a8eacf3fbcc9","4cf5cc43e89f9490eeb2035f0e6f087291d36335","9482e72a80b92dbbc4ea60cd3cf54c6c8fa226d8","e3e782b21a6cb5033944339e0e3f73af897288a3"]
for f,h in zip([p for p,k in W]+[tpl],pins):
    b=f.read_bytes();assert hashlib.sha1(("blob "+str(len(b))+chr(0)).encode()+b).hexdigest()==h
R={}
for p,k in W:
    C={}
    def collect(yr,t,y,p,q,P,m,train):
        C[yr]=(t[m].copy(),y[m].copy(),p[m].copy(),q[m].copy(),P[k][m].copy())
    raw=p.read_text()
    n="exec(compile(s,str(src),'exec'))"
    assert raw.count(n)==1
    instrument="s=s.replace('        scr={}', '        _collector(yr,t,y,p,q,P,m,train)\\n        scr={}');"
    raw=raw.replace(n,instrument+n)
    old=sys.argv
    sys.argv=[str(p),str(tpl)]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(raw,str(p),'exec'),{'_collector':collect,'__name__':'__main__'})
    finally:sys.argv=old
    assert set(C)=={2020,2021};R[k]=C
D={}
for yr in (2020,2021):
    b=R['large'][yr];t,y,p,q,_=b
    H=(q>p)==y
    def ba(h):return float((h[y].mean()+h[~y].mean())/2)
    D[yr]=dict(n=len(y),twinBA=ba(H),twinBrier=float(np.square(q-y).mean()),scores={})
    for k,W in R.items():
        x=W[yr];v=x[-1]
        for c,d in zip(b[:4],x[:4]):np.testing.assert_equal(c,d)
        h=(v>p)==y
        d=np.square(q-y)-np.square(v-y)
        z={'stable_correct':h&H,'stable_wrong':~h&~H,'repair':h&~H,'harm':~h&H}
        np.testing.assert_equal(sum(a.astype(int) for a in z.values()),1)
        groups={s:dict(n=int(sum(w)),contribution=float(d[w].sum()/len(y))) for s,w in z.items()}
        unchanged=float(d[h==H].sum()/len(y))
        total=float(d.mean())
        np.testing.assert_allclose(sum(P['contribution'] for P in groups.values()),total,atol=1e-14)
        f=np.where(h==H,v,q)
        np.testing.assert_equal((f>p)==y,H)
        np.testing.assert_allclose(unchanged,np.square(q-y).mean()-np.square(f-y).mean(),atol=1e-14)
        D[yr]['scores'][k]=dict(ba=ba(h),brier=float(np.square(v-y).mean()),groups=groups,
              gain=total,gain_without_flips=unchanged,fraction_unchanged=unchanged/total if total else None)
print(json.dumps(dict(pins=pins,data=D),indent=2))

