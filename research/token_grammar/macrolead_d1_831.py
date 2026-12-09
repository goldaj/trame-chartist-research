"""D1-831: point-in-time market words and the order of the latest macro releases."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,summary,fit,terms,relation,rows)
from research.token_grammar.worldmacro_h1_916 import inputs,join,tests,PINS,CPI_PIN
from research.token_grammar.macrosync_d1_824 import time

PROTOCOL="89089b1020baa5be1c24dcb29213dfb6e4dfad23"

def clause(ma,ca,ag):
    order=np.sign(ma[:,0]-ca[:,0]) # positive means CPI is newer
    last=np.where(order>0,ag[:,1],np.where(order<0,ag[:,0],ag.mean(1)))
    return np.c_[ma,ca,order,abs(ma[:,0]-ca[:,0])],np.c_[ag[:,0]*ag[:,1]*order,last]

def check():
    tests()
    ma=np.array([[.4,False],[0,True],[.2,False]])
    ca=np.array([[.1,False],[.6,False],[.2,False]])
    c,z=clause(ma,ca,np.array([[1,-1],[1,-1],[1,-1]]))
    np.testing.assert_array_equal(c[:,-2],[1,-1,0])
    np.testing.assert_array_equal(z,[[-1,-1],[1,1],[0,0]])

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);live=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,_,_,_=gold.load(Path("gold803/source"))
    o=t-2*tr.DAY;grid=o[:,None]-np.arange(6,-1,-1)*tr.DAY
    def make(h,z):
        a,b,_=gold.on_grid(grid,h,z,0)
        return terms(a),b.all(1)
    b,bok=make(ht[live],hx[live,3]);e,eok=make(*rows(eb));g,gok=make(*rows(gb))
    r=relation(b,e);mk=np.c_[b,e,r];three=np.c_[mk,g,relation(b,g),relation(e,g)]
    mt,mv,months,ct,cv=inputs()
    mi,mok,x,xlag,ma=join(o,mt,mv)
    ci,cok,c,clag,ca=join(o,ct,cv)
    ab=bok&eok&mok&cok
    ag=np.c_[np.sign(x[:,1]),np.sign(c[:,1])]
    clock,z=clause(ma,ca,ag)
    def scope(k):
        return dict(n=int(k.sum()),m2=[months[i] for i in np.unique(mi[k])],
              cpi_editions=len(np.unique(ci[k])),couples=len(np.unique(np.c_[mi,ci][k],axis=0)))
    result={}
    for name,cut,v,market in (("primary_two","2021-04-01",ab,mk),
      ("common_two","2021-07-01",ab&gok,mk),("common_three","2021-07-01",ab&gok,three)):
        train=v&(t<time(cut)-20*tr.DAY);ev=v&(t>=time(cut))
        assert t[train].max()<o[ev].min()
        counts={"train":scope(train),"evaluation":scope(ev)}
        eligible=all(s["n"]>=90 and len(s["m2"])>=6 and s["cpi_editions"]>=6 for s in counts.values())
        item=dict(support=counts,fit=eligible)
        if eligible:
            field=dict(markets=market,clocks=np.c_[market,clock],additive=np.c_[market,clock,x,c],
                       lag=np.c_[market,clock,xlag,clag],cross=np.c_[market,clock,x,c,z[:,0],z[:,1]*r[:,0]])
            pred={"base":q[ev]}
            for k,raw in field.items():
                pred[k]=np.clip(q[ev]+.5*fit(raw,y,train,np.flatnonzero(ev)),0,1)
            item["matched"]=summary(t[ev],y[ev],p[ev],pred)
            for k,vv in pred.items():
                w=np.clip(vv,1e-6,1-1e-6)
                item["matched"]["scores"][k]["log_loss_bits"]=float(-np.mean(y[ev]*np.log2(w)+(1-y[ev])*np.log2(1-w)))
            np.savez_compressed(out/(name+"_private.npz"),t=t[ev],y=y[ev],prior=p[ev],**pred)
        result[name]=item
    assert result["common_two"]["support"]==result["common_three"]["support"]
    output=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=epins,paxg_pins=gpins,macro_pins=PINS,cpi_sha256=CPI_PIN,experiment=result)
    (out/"metrics.json").write_text(json.dumps(output,indent=2,sort_keys=True)+"\n")

if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    run(out)
