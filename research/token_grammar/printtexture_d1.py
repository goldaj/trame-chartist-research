from hashlib import sha256
import csv, io, json, zipfile
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.s3r_exotic import binance_full as bn
PROTOCOL="0f8e986ab7578ba7fca9497855e46e9bdfbd5eba"
def glyph(s,w):
    d=np.where(s*w<0,s,0)
    return np.c_[(d>0).mean(1),(d<0).mean(1),(d[:,1:]*d[:,:-1]<0).mean(1)]
def encode(a):
    s,w=np.sign(a[:,6:]-np.median(a[:,:6],axis=1)[:,None,:]).transpose(2,0,1)
    m=np.c_[s.mean(1),w.mean(1),(s!=0).mean(1),(w!=0).mean(1)]
    rot=np.roll(w,2,axis=1);np.testing.assert_equal(np.sort(w,axis=1),np.sort(rot,axis=1))
    return m,glyph(s,w),glyph(s,rot)
def join(t,g):
    hours=t[:,None]-tr.DAY-np.arange(13,1,-1)[None,:]*tr.H1
    arr=np.array([[g.get(int(h),(np.nan,np.nan)) for h in row] for row in hours])
    ok=np.isfinite(arr).all(axis=(1,2))
    arr[~ok]=0
    return arr,ok
def check():
    s=np.array([[1,1,1,-1,-1,-1]]);w=-s
    assert glyph(s,w)[0,2]==.2 and glyph(s,np.roll(w,2,axis=1))[0,2]==0
    t=np.array([tr.DAY+13*tr.H1]);g={h*tr.H1:(.1,.2) for h in range(12)}
    a,x=join(t,g);g[12*tr.H1]=(.3,.4);b,y=join(t,g)
    assert x.all() and y.all();np.testing.assert_equal(a,b)
def extract():
    g={};pins={}
    folder=Path("crossvenue02")
    for month in bn.MONTHS:
        info,valid=bn.load_month(folder,month,False);pins[month]=info
        path=folder/bn.name(month)
        with zipfile.ZipFile(path) as z:
            rows=csv.reader(z.read(z.namelist()[0]).decode("ascii").splitlines())
            for row in rows:
                t=int(row[0])//1000+tr.H1
                if t not in valid or t>=tr.END:continue
                vol=float(row[5]);trades=int(row[8]);assert np.isfinite(vol) and vol>=0 and trades>=0
                assert (vol==0)==(trades==0) and t not in g
                g[t]=(vol,trades)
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
