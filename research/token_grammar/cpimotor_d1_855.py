"""Known CPI composition, not the next CPI: matched D1 residual."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
from decimal import Decimal
import sys,json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
from research.trame_parallel.world_cpi_complete import STEMS,read,extract,glyph,CATS,PIN
PROTOCOL="13c1ee2d53860a26d7b6bb0ff0efa9e7fd73eb40"

def states(g,x):
    i=np.searchsorted(g,x,"right")-1;k=np.maximum(0,i)
    age=x-g[k]
    valid=(i>=1)&(age>=0)&(age<=35*tr.DAY)
    return valid,k,age/tr.DAY

def check():
    g=np.array([100,300,500])
    x=np.array([299,300,499,500,500+35*tr.DAY,501+35*tr.DAY])
    ok,k,age=states(g,x)
    assert ok.tolist()==[False,True,True,True,True,False]
    for a,b in zip(states(g,x[:3]),states(np.r_[g,9_999_999],x[:3])):
        np.testing.assert_array_equal(a,b)

def load_macro(folder):
    data=read(Path("printtime_sources"))
    for stem,initial,obs,reissue,id_,headline,scope,pin in STEMS:
        b=(folder/(stem+".htm")).read_bytes();assert sha256(b).hexdigest()==pin
        p=Decimal(headline)
        z=glyph(extract(b.decode("utf-8","replace"),p))
        gate=(datetime.fromisoformat(reissue)+timedelta(days=1)).replace(tzinfo=ZoneInfo("America/New_York"))
        data.append((gate.astimezone(ZoneInfo("UTC")),int(p>0)-int(p<0)+1,CATS.index(z["dominant"])))
    data.sort()
    assert len(data)==60 and len({(d.year,d.month) for d,_,_ in data})==60 and data[-1][0].year<2022
    return tuple(np.array(a) for a in zip(*[(int(d.timestamp()),s,l) for d,s,l in data]))

def run(src,out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    g,head,lead=load_macro(src)
    ok,idx,age=states(g,t-2*tr.DAY)
    split=int(np.datetime64("2020-01-01","s").astype(int))
    train=(t<split-20*tr.DAY)&ok
    ev=(t>=split)&ok
    nt,ne=(len(np.unique(idx[m])) for m in (train,ev))
    assert nt>=30 and ne>=20
    age=np.clip(age/35,0,1)
    w=np.c_[age,np.eye(3)[head[idx]]]
    frames={"age":age[:,None],"headline":w,"cross":np.c_[w,np.eye(4)[lead[idx]]],
            "lagged":np.c_[w,np.eye(4)[lead[np.maximum(idx-1,0)]]]}
    pp={"base":q[ev].copy()}
    for k,x in frames.items():
        pp[k]=np.clip(q[ev]+.5*fit(x,y,train,np.flatnonzero(ev)),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,cpi_orig_sha256=PIN,release_reissue_pins=[v[-1] for v in STEMS],
      n_train_days=int(train.sum()),n_train_editions=nt,n_monitor_editions=ne,
      n_monitor_possible=int((t>=split).sum()),monitor_matches=int(ev.sum()),matched=summary(t[ev],y[ev],p[ev],pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t[ev],y=y[ev],prior=p[ev],**pp)
if __name__=="__main__":run(*(Path(x) for x in sys.argv[1:]))
