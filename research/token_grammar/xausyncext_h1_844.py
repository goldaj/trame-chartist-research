"""Bounded H1 XAU/USD bid archive pilot: synchronous close quotient."""
import csv,json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.xaubrokerclock_h1_830 import audit,SOURCE
SUMS={"2013_01":"2f99c6a645ea360d9ddfa92ac0506c7be7b6719a77dcb14421025c6ffc5b0a63","2014_06":"27799f2566ab9fe687540b624e7b92e7a86f2d8b67d4438c407bace9bfaf6094","2015_03":"e56abc200190d9dd86f12ccb89c468b5306302ac208e13f275b7f53a35c36e37","2016_10":"e4c38fe65a116ab981d248a2f3926fadb7de59a43a9c877962fb4941f1375101","2018_11":"817c9754a946005db249b67f2ad4e757ccec066ca54603141bacc33285e7170b","2019_07":"fb91c6b00a9314ddfcfbe7366e12000ad3565d16d97622c07a7e569678b2f64c","2020_09":"30f059a05f615ff0c224abd908079115bbdec1c42b210ca59791b01f23ff7a78"}
PROTOCOL="57016debe42b0d75bea8587be346512dff5158a4"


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
    z=np.array([[gold.get(int(k-j*tr.H1),np.nan) for j in (2,1,0)] for k in e])
    eligible=np.isfinite(z).all(1)&bo&oo
    short=(ts>=stamp("2015-01-01"))&(ts<stamp("2017-01-01")-20*tr.H1)&eligible
    long=(ts<stamp("2017-01-01")-20*tr.H1)&eligible
    c=eligible[ii];sel=ii[c]
    coverage={m:audit(root/"exotic830"/f"{m}.csv",m) for m in SUMS}
    new_bytes=sum((root/"exotic830"/f"{m}.csv").stat().st_size for m in ("2014_06","2015_03","2018_11","2019_07"))
    assert new_bytes<10*1024**2
    weeks=len(np.unique((t[c]//86400+3)//7))
    if short.sum()<600 or long.sum()<1200 or c.sum()<1000 or weeks<10:
        out.mkdir(parents=True,exist_ok=True)
        (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,fit=False,source=SOURCE,coverage=coverage,monitor_n=int(c.sum()),weeks=weeks),sort_keys=True,indent=2)+"\n")
        return
    assert e[long].max()<e[sel].min()
    clip=lambda a:np.c_[np.nan_to_num(np.tanh(a/.01)),np.nan_to_num(np.sign(np.round(a,12)))]
    old=z[:,1]-z[:,0]; new=z[:,2]-z[:,1]
    projected=(b[:,1]-z[:,2])-(b[:,0]-z[:,1])
    np.testing.assert_allclose(projected[eligible],(btc-new)[eligible],atol=1e-12,rtol=0)
    hr=e//tr.H1%24;week=(e//tr.DAY+3)%7>=5
    mat=dict(gold=clip(btc-new),btc=clip(btc),lagged=clip(btc-old),
             separate=np.c_[clip(btc),clip(new)],cal=np.c_[np.sin(hr*np.pi/12),np.cos(hr*np.pi/12),week])
    pp={"base":q.copy()}
    for label,train in (("short",short),("long",long)):
        for name,x in mat.items():
            k=name+"_"+label
            pp[k]=q.copy();pp[k][c]=np.clip(q[c]+.5*fit(x,lab,train,sel),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      input_xau_sha=SUMS,source=SOURCE,new_bytes=new_bytes,fit=True,coverage=coverage,input_btc_sha=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(long.sum()),
      matched=metrics(t[c],y[c],p[c],{k:v[c] for k,v in pp.items()}))
    mo=tr.month(t)
    result["monthly"]={}
    for m in np.unique(mo[c]):
        k=c&(mo==m)
        two_classes=y[k].any() and not y[k].all()
        result["monthly"][str(m)]=dict(n=int(k.sum()),ba={a:float(tr.ba(tr.confusion(y[k],v[k],p[k]).sum(0))) if two_classes else None for a,v in pp.items()})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=c,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
