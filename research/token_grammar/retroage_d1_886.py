"""D1-886: select long/short RETROINK training with TRAIN-only prequential rows."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.retroink_d1_885 import make,check
PROTOCOL="D1-886-retroage"

def stamp(x):
    return int(np.datetime64(x,"s").astype(int))
def state(z,l,s):
    return 3*(z[:,-4]>0).astype(int)+np.sign(l-s).astype(int)+1
def choose(z,l,s,y,mask):
    c=state(z,l,s)
    diff=(.5+.5*l-y)**2-(.5+.5*s-y)**2
    table=np.zeros(6,dtype=bool);diag=[]
    for j in range(6):
        i=mask&(c==j);count=int(i.sum())
        avg=float(diff[i].mean()) if count else 0.
        table[j]=count>=40 and avg>=.001
        diag.append(dict(n=count,short=bool(table[j]),gain=avg))
    return table,diag

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY
    long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    z=mat["front"];a=np.zeros(len(ts));b=a.copy();seen=np.zeros(len(ts),bool)
    eligible=long&(ts>=stamp("2015-07-01"))
    months=tr.month(ts)
    for m in np.unique(months[eligible]):
        cut=int(m.astype("datetime64[s]").astype(int))
        fit_l=long&(ts<cut-20*tr.DAY)
        fit_s=fit_l&(ts>=cut-730*tr.DAY)
        ix=np.flatnonzero(eligible&(months==m))
        assert not seen[ix].any() and ts[fit_l].max()+20*tr.DAY<ts[ix].min()
        if fit_s.sum()<100 or np.array_equal(fit_l,fit_s):
            continue
        a[ix]=fit(z,yy,fit_l,ix);b[ix]=fit(z,yy,fit_s,ix);seen[ix]=True
    assert seen.sum()>300 and ts[seen].max()<emb and not seen[ii].any()
    table,diag=choose(z,a,b,yy,seen)
    on=ok[ii];ix=ii[on]
    l=fit(z,yy,long,ix);s=fit(z,yy,short,ix)
    use=table[state(z[ix],l,s)]
    pred={"base":q.copy()}
    for k,w in (("cross",np.where(use,s,l)),("long",l),("short",s),("average",(l+s)/2)):
        pred[k]=q.copy();pred[k][on]=np.clip(q[on]+.5*w,0,1)
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
              selected_short=int(use.sum()),prequential=int(seen.sum()),train_cells=diag,
              source=tr.SOURCE,reference_sha256=base,pooled=summary(t,y,p,pred))
    (out/"metrics.json").write_text(json.dumps(pack,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pred)

if __name__=="__main__":
    run(Path(sys.argv[1]))
