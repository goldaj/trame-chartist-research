"""H1-723: cross-venue agreement of typed candle symbols."""
from hashlib import sha256
import csv,json,zipfile
from io import TextIOWrapper
from research.s3r_exotic.binance_full import MONTHS,load_month,name
from research.s3r_exotic.binance_flows import window
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="9015b30270a38a54191c33081553ba9f88ba9dbc"
def tape(folder):
    pins={};out={};invalid=0
    for m in MONTHS:
        info,valid=load_month(folder,m,False);pins[m]=info["sha256"]
        base=name(m)
        with zipfile.ZipFile(folder/base) as z, z.open(base.removesuffix(".zip")+".csv") as stream:
            for row in csv.reader(TextIOWrapper(stream,encoding="ascii")):
                k=int(row[0])//1000+tr.H1;o,h,l,c=map(float,row[1:5])
                if k not in valid or int(row[6])!=k*1000-1 or int(row[0])%(tr.H1*1000)!=0:
                    continue
                if not(np.isfinite([o,h,l,c]).all() and 0<l<=min(o,c)<=max(o,c)<=h):
                    invalid+=1;continue
                assert k not in out
                out[k]=(o,h,l,c)
    return out,pins,invalid
def fields(x,z):
    a=word(x);b=word(z)
    def block(z):return z.reshape(-1,2,4,4).mean(3).reshape(-1,8)
    m=np.c_[block(a),block(b)]
    return dict(cross=np.c_[m,block(a*b)],nonzero=np.c_[m,block(abs(a*b))],
                rotated=np.c_[m,block(a*np.roll(b,3,axis=2))],margins=m)
def check():
    t=np.arange(1,21)*tr.H1;a={k:(10.,14.,8.,12.) for k in t}
    z,ok=window(np.array([t[16],t[17]]),a,16)
    assert ok.all();a.pop(t[17])
    zz,ok=window(np.array([t[16],t[17]]),a,16)
    np.testing.assert_equal(ok,[True,False]);np.testing.assert_equal(z[0],zz[0])
    x=np.log(z[:,::-1])
    np.testing.assert_equal(fields(x,x),fields(x,x+np.log(17.)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,st=source(ht,hx,end);tp,pins,invalid=tape(Path("crossvenue02"));v,bn=window(end,tp,16)
    ok=st&bn
    fs=fields(x,np.log(np.where(bn[:,None,None],v[:,::-1,:],1.)))
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,binance_pins=pins,binance_invalid_rows=invalid,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            feature_rows_changed={k:int(np.any(v[adj,16:]!=fs["cross"][adj,16:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

