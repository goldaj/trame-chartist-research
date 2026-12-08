"""Use normalized count and mean print size, not quote aggressor flow."""
import csv,json,sys,zipfile
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.ethpunct_d1 import gather
from research.token_grammar.wickchoir import summary
from research.s3r_exotic.ethphase_source import MONTHS,time_month,next_month
PROTOCOL="876b688f7ce05cbc5fe666c7f61a6016d3fb1504"
SOURCE_PROTOCOL="6cbd93a897ac670a7bad5485a5102a3045ef2b46"
def read(sym,folder,pins=None):
    rows={};hashes={};zero=0
    for m in MONTHS:
        key=f"{sym}-1h-{m}.zip";path=Path(folder)/key
        sig,claimed=(Path(folder)/(key+".CHECKSUM")).read_text().split()
        assert claimed.lstrip("*")==key and sha256(path.read_bytes()).hexdigest()==sig
        if pins is not None:assert sig==pins[m]
        hashes[m]=sig
        with zipfile.ZipFile(path) as f:
            assert f.namelist()==[key[:-4]+".csv"] and f.getinfo(f.namelist()[0]).file_size<1000000
            seen=set()
            for row in csv.reader(s.decode("ascii") for s in f.open(f.namelist()[0])):
                assert len(row)==12
                s,e=int(row[0]),int(row[6])
                assert s%(tr.H1*1000)==0 and time_month(m)<=s//1000<time_month(next_month(m))
                assert s not in seen;seen.add(s)
                if e!=s+tr.H1*1000-1:continue
                total,count=float(row[7]),int(row[8])
                assert total>=0 and count>=0 and np.isfinite(total)
                if total==0 or count==0:zero+=1;continue
                rows[s//1000+tr.H1]=(float(count),total/count)
    t=np.array(sorted(rows));assert int(t[-1])<=tr.END
    return t,np.array([rows[i] for i in t]),hashes,zero
def texture(v):
    count,size=v.transpose(2,0,1)
    c=np.sign(count-np.median(count,axis=1)[:,None])
    s=np.sign(size-np.median(size,axis=1)[:,None])
    return np.where(c*s<0,c,0)
def pair(a,b):
    return np.column_stack([((a==sa)&(b==sb)).mean(1) for sa in (1,-1) for sb in (1,-1)])
def check():
    x=np.array([[1,1,1,1,-1,-1,-1,-1]])
    assert pair(x,x)[0,0]==.5 and pair(x,np.roll(x,4,axis=1))[0,0]==0
    v=np.stack([x+2,2-x],axis=2);np.testing.assert_equal(texture(v),x)
    v[:,:,1]*=18;np.testing.assert_equal(texture(v),x)
    t=np.arange(80)*tr.H1;a=np.arange(80,dtype=float);o=t[[55]]-tr.H1
    f,k=gather(t,a,o,16);a[55:]*=30;v,h=gather(t,a,o,16)
    assert h.all() and k.all();np.testing.assert_equal(f,v)
def run(out):
    check();dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    master=json.loads(Path("exotic601/a/metrics.json").read_text());assert master["protocol"]==SOURCE_PROTOCOL
    pins=master["source_pins"]
    et,ev,ep,ez=read("ETHBTC","ethphase_sources",pins["ethbtc"]);bt,bv,bp,bz=read("BTCUSDT","crossvenue02",pins["btcusdt"])
    end=t-2*tr.H1;a,ka=gather(bt,bv,end,16);b,kb=gather(et,ev,end,16);ok=ka&kb
    a,b=texture(a),texture(b)
    m=np.c_[a.mean(1),a[:,-1],abs(a).mean(1),b.mean(1),b[:,-1],abs(b).mean(1)]
    f=pair(a,b);r=pair(a,np.roll(b,4,axis=1))
    obs=dict(cross=np.c_[m,f],rotate=np.c_[m,r],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==month)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      reference_sha256=ref,source_pins=dict(ethbtc=ep,btcusdt=bp),zero_rows=dict(ethbtc=ez,btcusdt=bz),
      coverage=int(ok.sum()),adjustable=int(adj.sum()),
      active_pairs=int(((a[adj]!=0)&(b[adj]!=0)).sum()),
      different_words=int((abs(f[adj]-r[adj])>1e-12).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    run(Path(sys.argv[1]))

