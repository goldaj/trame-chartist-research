from hashlib import sha256
import csv, io, json, zipfile
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.s3r_exotic import perpdistance_source as ps
PROTOCOL="60b81a441f01e657f6d7be4f1fb666a7b9236d0b"
def glyph(s,w):
    p=s*w
    return np.c_[(p>0).mean(1),(p<0).mean(1),(p[:,1:]*p[:,:-1]<0).mean(1)]
def encode(a):
    s,w=np.sign(a).transpose(2,0,1)
    m=np.c_[a.mean(1),abs(a).mean(1),s.mean(1),w.mean(1)]
    rot=np.roll(w,3,axis=1)
    np.testing.assert_equal(np.sort(w,axis=1),np.sort(rot,axis=1))
    return m,glyph(s,w),glyph(s,rot)
def join(t,g):
    hours=t[:,None]-tr.DAY-np.arange(13,1,-1)[None,:]*tr.H1
    arr=np.array([[g.get(int(h),(np.nan,np.nan)) for h in row] for row in hours])
    ok=np.isfinite(arr).all(axis=(1,2))
    arr[~ok]=0
    return arr,ok
def check():
    s=np.array([[1]*5+[-1]*7]);w=s.copy()
    assert glyph(s,w)[0,0]==1 and glyph(s,np.roll(w,3,axis=1))[0,1]>0
    t=np.array([tr.DAY+13*tr.H1]);g={h*tr.H1:(.1,.2) for h in range(12)}
    a,x=join(t,g);g[12*tr.H1]=(.3,.4);b,y=join(t,g)
    assert x.all() and y.all();np.testing.assert_equal(a,b)
def extract():
    g={};pins={}
    for month in ps.MONTHS:
        info_m,mark=ps.collect(Path("perpdistance_sources"),"markPriceKlines",month,False)
        info_i,idx=ps.collect(Path("perpdistance_sources"),"indexPriceKlines",month,False)
        path=Path("crossvenue02")/f"BTCUSDT-1h-{month}.zip";raw=path.read_bytes()
        pin,name=path.with_suffix(".zip.CHECKSUM").read_text().split()
        assert name.lstrip("*")==path.name and sha256(raw).hexdigest()==pin
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            assert z.namelist()==[path.stem+".csv"]
            rows=list(csv.reader(z.read(z.namelist()[0]).decode("ascii").splitlines()))
        good=[r for r in rows if not r[0].isdigit() or int(r[6])-int(r[0])==3599999]
        assert all(int(r[0])%3600000==0 for r in rows if r[0].isdigit())
        stream=io.StringIO()
        csv.writer(stream).writerows(good)
        normalized=io.BytesIO()
        with zipfile.ZipFile(normalized,"w") as z:
            z.writestr(path.stem+".csv",stream.getvalue())
        spot=ps.parse(normalized.getvalue(),month,path.name)
        hh=set(mark)&set(idx)&set(spot)
        pins[month]=[info_m["sha256"],info_i["sha256"],pin,len(hh),len(rows)-len(good)]
        g.update({h:(10000*np.log(mark[h]/idx[h]),10000*np.log(idx[h]/spot[h]))
                  for h in hh if h<tr.END})
    return g,pins
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    g,pins=extract();a,ok=join(t,g);m,z,w=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      archives=pins,common_hours=len(g),first_adjusted=str(np.datetime64(int(t[adj].min()),"s")),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred), support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
