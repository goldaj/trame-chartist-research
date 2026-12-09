"""Small shifted-XAU source pilot, no synchronous ratio or live signal."""
import csv,json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.xaubrokerclock_h1_830 import SUMS
PROTOCOL="6aeb543a6f758b6760db6698a5fc31962afae1f3"


def source(folder):
    g={}
    for month,sha in SUMS.items():
        p=folder/f"{month}.csv"
        assert sha256(p.read_bytes()).hexdigest()==sha
        with p.open(newline="") as s:
            r=csv.reader(s);assert next(r)==["timestamp","open","high","low","close"]
            holder={}
            for t,o,h,l,c in r:
                h0,minute=divmod(int(t)//1000,3600)
                assert minute%60==0
                holder.setdefault(h0,[]).append((minute//60,float(h)>float(l),float(c)))
            for h0,rows in holder.items():
                if [j for j,*_ in rows]==list(range(60)) and any(v for _,v,_ in rows[-5:]):
                    g[(h0+1)*3600]=np.log(rows[-1][2])
    return g


def metrics(t,y,p,pp):
    wk=(t//86400+3)//7;groups=np.unique(wk)
    draw=np.random.default_rng(20261209).integers(len(groups),size=(2000,len(groups)))
    rates={};boots={}
    for k,v in pp.items():
        cf=tr.confusion(y,v,p); tab=np.array([cf[wk==m].sum(0) for m in groups])
        rates[k]=dict(ba=float(tr.ba(cf.sum(0))),brier=float(np.mean((v-y)**2)),
                      changed=int(((v>p)!=(pp["base"]>p)).sum()))
        boots[k]=tr.ba(tab[draw].sum(1))
    pairs={}
    for name in ("gold_short","gold_long"):
        for ref in ("btc_short","btc_long","cal_long","base"):
            a=boots[name]-boots[ref]
            pairs[name+"-"+ref]=dict(delta=rates[name]["ba"]-rates[ref]["ba"],
                                    ci95=np.nanquantile(a,[.025,.975]).tolist())
    return dict(n=len(t),weeks=len(groups),scores=rates,paired_descriptive=pairs)


def run(out):
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    px=np.log(hx[:,3]); past,oo=gather(ht,px,ts,tr.H1,1);lab=past[:,-1]>past[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(lab[ii],y)
    e=ts-3*tr.H1; b,bo=gather(ht,px,e,tr.H1,1);btc=b[:,1]-b[:,0]
    gold=source(root/"exotic830")
    z=np.array([[gold.get(int(k-j*tr.H1),np.nan) for j in (3,2,1)] for k in e])
    eligible=np.isfinite(z).all(1)&bo&oo
    short=(ts>=stamp("2016-01-01"))&(ts<stamp("2017-01-01")-20*tr.H1)&eligible
    long=(ts<stamp("2017-01-01")-20*tr.H1)&eligible
    c=eligible[ii];sel=ii[c]
    assert short.sum()>=350 and long.sum()>=700 and c.sum()>=350
    assert e[long].max()<e[sel].min()
    clip=lambda a:np.c_[np.nan_to_num(np.tanh(a/.01)),np.nan_to_num(np.sign(np.round(a,12)))]
    old=z[:,1]-z[:,0]; new=z[:,2]-z[:,1]
    hr=e//tr.H1%24;week=(e//tr.DAY+3)%7>=5
    mat=dict(gold=clip(btc-new),btc=clip(btc),lagged=clip(btc-old),
             separate=np.c_[clip(btc),clip(new)],cal=np.c_[np.sin(hr*np.pi/12),np.cos(hr*np.pi/12),week])
    pp={"base":q.copy()}
    for label,train in (("short",short),("long",long)):
        for name,x in mat.items():
            k=name+"_"+label
            pp[k]=q.copy();pp[k][c]=np.clip(q[c]+.5*fit(x,lab,train,sel),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      input_xau_sha=SUMS,input_btc_sha=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(long.sum()),
      matched=metrics(t[c],y[c],p[c],{k:v[c] for k,v in pp.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=c,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
