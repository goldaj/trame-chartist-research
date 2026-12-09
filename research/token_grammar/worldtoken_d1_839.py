"""D1-839: factorized forecast of the next five-block discrete token."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,terms,rows)
from research.token_grammar.macrorestore_d1_836 import extended_inputs,NEW_PIN
from research.token_grammar.macrosync_d1_824 import time
PROTOCOL="0a8add250b536bca3cf34940cc20d9e3763aafd2"
NAMES=("BTCUSD","ETHBTC","PAXGUSDT","M2","CPI")

def tris(*signs):
    return sum((np.sign(x).astype(int)+1)*3**i for i,x in enumerate(signs))

def status(ids):
    available=ids>=0
    prev=np.r_[False,available[:-1]]
    same=ids==np.r_[-1,ids[:-1]]
    return np.where(available,np.where(same,1,2),np.where(prev,3,0))

def freq(y,n):
    a=np.bincount(y,minlength=n)+1
    return a/a.sum()

def cond(k,y,train,n,backoff):
    a=np.zeros((int(k.max())+1,n))
    np.add.at(a,(k[train],y[train]),1)
    w=a[k]
    return (w+8*backoff)/(w.sum(1,keepdims=True)+8)

def check():
    ids=np.array([-1,11,11,12,12,-1,-1,13])
    assert status(ids).tolist()==[0,2,1,2,1,3,0,2]
    # The next publication counts even when its payload equals the previous one.
    y=np.ones(len(ids),int); assert y[3]==y[2] and status(ids)[3]==2
    seq=np.indices((3,3,3)).reshape(3,-1)-1
    assert len(np.unique(tris(*seq)))==27
    k=np.array([0,1,0,1]);y=np.array([0,1,0,1]);m=np.array([True,True,False,False])
    before=cond(k,y,m,2,np.full((4,2),.5))
    y[~m]=1-y[~m]
    np.testing.assert_array_equal(before,cond(k,y,m,2,np.full((4,2),.5)))

def run(out):
    check();f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);live=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,_,_,_=gold.load(Path("gold803/source"))
    t=np.arange(time("2020-01-01"),tr.END,tr.DAY);o=t-2*tr.DAY
    grid=o[:,None]-np.arange(6,-1,-1)*tr.DAY
    parts=[]
    def market(x,y):
        a,b,_=gold.on_grid(grid,x,y,0);ok=b.all(1);w=terms(a)
        return np.where(ok,o,-1),tris(w[:,4],w[:,5],w[:,2])
    for h,z in ((ht[live],hx[live,3]),rows(eb),rows(gb)):
        parts.append(market(h,z))
    mt,mv,_,ct,cv,_=extended_inputs()
    def macro(t,v):
        j=np.searchsorted(t,o,"right")-1;k=np.maximum(j,0);age=o-t[k]
        yes=(j>=1)&(age>=0)&(age<=35*tr.DAY)
        return np.where(yes,t[k],-1),tris(v[k,0],v[k,1],(abs(v[k,0])>=.5).astype(int))
    parts.extend([macro(mt,mv),macro(ct,cv)])
    firm=parts[0][0]
    split=time("2021-04-01")
    train=(t[1:]<split-20*tr.DAY)&(firm[:-1]>=0)&(firm[1:]>=0)
    ev=(t[:-1]>=split)&(firm[:-1]>=0)&(firm[1:]>=0)
    assert train.sum()>=100 and ev.sum()>=100 and t[1:][train].max()<o[:-1][ev].min()
    wd=(t[1:]//tr.DAY)%7
    day=(o[1:].astype("datetime64[s]").astype("datetime64[D]")-
         o[1:].astype("datetime64[s]").astype("datetime64[M]")).astype(int)
    btc=parts[0][1][:-1]%3
    score={};trace={};bundles={k:[] for k in ("calendar","persistence","conditional")};loss={k:[] for k in bundles}
    target={}
    for i,((ids,words),name) in enumerate(zip(parts,NAMES)):
        m=status(ids);s=m[1:];z=words[1:];present=ids[:-1]>=0
        now=np.where(present,words[:-1],27)
        age=np.where(present,np.minimum(7,np.maximum(0,(o[:-1]-ids[:-1])//(5*tr.DAY))),8)
        cal=(wd if i<3 else day//7)*2+present
        ctx=((cal*9+age)*4+m[:-1])*3+btc
        mask0=np.broadcast_to(freq(s[train],4),(len(s),4))
        mc=cond(cal,s,train,4,mask0)
        mm=cond(ctx,s,train,4,mc)
        updates=s==2
        a=train&updates;v=ev&updates
        assert a.sum()>=4 and v.sum()>=4
        prior=np.broadcast_to(freq(z[a],27),(len(z),27))
        same=np.eye(28)[now,:27];same[~present]=prior[~present]
        hist=.75*same+.25*prior
        wc=cond(3*now+btc,z,a,27,prior)
        all_={"calendar":(mc,prior),"persistence":(mc,hist),"conditional":(mm,wc)}
        target[name+"_mask"]=s[ev];target[name+"_payload"]=z[ev]
        d=dict(train_updates=int(a.sum()),eval_updates=int(v.sum()),
               eval_reprinted_unchanged=int(np.sum(v&present&(now==z))),eval_status=np.bincount(s[ev],minlength=4).tolist(),scores={})
        for label,(pm,pw) in all_.items():
            maskloss=-np.log2(pm[np.arange(len(s)),s])
            wordloss=-np.log2(pw[np.arange(len(z)),z])
            joint=maskloss+updates*wordloss
            picked=pm.argmax(1);pred=pw.argmax(1)
            success=(picked==s)&(~updates|(pred==z))
            bundles[label].append(success[ev])
            loss[label].append(joint[ev])
            d["scores"][label]=dict(mask_bits=float(maskloss[ev].mean()),mask_top1=float((picked[ev]==s[ev]).mean()),
              new_update_recall=float((picked[v]==2).mean()),
              content_bits_on_update=float(wordloss[v].mean()),content_top1_on_update=float((pred[v]==z[v]).mean()),
              whole_block_bits=float(joint[ev].mean()),whole_block_top1=float(success[ev].mean()))
            trace[name+"_"+label+"_mask"]=pm[ev];trace[name+"_"+label+"_word"]=pw[ev]
        score[name]=d
    macro_live=(target["M2_mask"]==2)|(target["CPI_mask"]==2)
    total={k:dict(exact_on_macro_update=int(np.stack(s).all(0)[macro_live].sum()),
                  macro_update_days=int(macro_live.sum()),exact_token_top1=float(np.stack(s).all(0).mean()),
                  equal_block_bits=float(np.stack(loss[k]).mean()),
                  equal_block_content_bits_on_update=float(np.mean([score[n]["scores"][k]["content_bits_on_update"] for n in NAMES])))
              for k,s in bundles.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      gap_audit_sha256=NEW_PIN,h1_sha256=tr.SOURCE,ethbtc_pins=epins,paxg_pins=gpins,
      n_train=int(train.sum()),n_eval=int(ev.sum()),blocks=score,world=total,direction_labels_read=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private.npz",t=t[1:][ev],**target,**trace)
if __name__=="__main__":
    run(Path(sys.argv[1]))
