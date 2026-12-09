"""H1-928: full five-block, hourly discrete token forecast."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldstate_h1_904 import (
    MONTHS,load_month,gold,tr,read,terms,rows)
from research.token_grammar.macrorestore_d1_836 import extended_inputs,NEW_PIN
from research.token_grammar.macrosync_d1_824 import time
from research.token_grammar.worldtoken_d1_839 import NAMES,tris,status,freq,cond,check
PROTOCOL="2d5a6de0ab4fd6821585c912728c80d36cff3515"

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
    t=np.arange(time("2020-01-01"),tr.END,tr.H1);o=t-3*tr.H1
    grid=o[:,None]-np.arange(6,-1,-1)*tr.H1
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
    train=(t[1:]<split-20*tr.H1)&(firm[:-1]>=0)&(firm[1:]>=0)
    ev=(t[:-1]>=split)&(firm[:-1]>=0)&(firm[1:]>=0)
    assert train.sum()>=720 and ev.sum()>=720 and t[1:][train].max()<o[:-1][ev].min()
    wd=(o[1:]//tr.DAY)%7
    hour=(o[1:]//tr.H1)%24
    day=(o[1:].astype("datetime64[s]").astype("datetime64[D]")-
         o[1:].astype("datetime64[s]").astype("datetime64[M]")).astype(int)
    btc=parts[0][1][:-1]%3
    score={};trace={};bundles={k:[] for k in ("calendar","persistence","conditional")};loss={k:[] for k in bundles}
    target={}
    for i,((ids,words),name) in enumerate(zip(parts,NAMES)):
        m=status(ids);s=m[1:];z=words[1:];present=ids[:-1]>=0
        now=np.where(present,words[:-1],27)
        age=np.where(present,np.minimum(7,np.maximum(0,(o[:-1]-ids[:-1])//(5*tr.DAY))),8)
        cal=((hour+24*wd) if i<3 else (day//7)*6+hour//4)*2+present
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
                  macro_update_hours=int(macro_live.sum()),macro_update_days=len(np.unique(t[1:][ev][macro_live]//tr.DAY)),exact_token_top1=float(np.stack(s).all(0).mean()),
                  equal_block_bits=float(np.stack(loss[k]).mean()),
                  equal_block_content_bits_on_update=float(np.mean([score[n]["scores"][k]["content_bits_on_update"] for n in NAMES])))
              for k,s in bundles.items()}
    _,group=np.unique(tr.month(t[1:][ev]),return_inverse=True)
    ct=np.bincount(group)
    draws=np.random.default_rng(20261209).integers(len(ct),size=(2000,len(ct)))
    delta=np.stack(loss["conditional"]).mean(0)-np.stack(loss["calendar"]).mean(0)
    d=np.bincount(group,delta)
    ci=(d[draws].sum(1)/ct[draws].sum(1))
    contrast=dict(delta_bits_per_block=float(delta.mean()),ci95=np.quantile(ci,[.025,.975]).tolist())
    result=dict(conditional_calendar_paired_month=contrast,protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      gap_audit_sha256=NEW_PIN,h1_sha256=tr.SOURCE,ethbtc_pins=epins,paxg_pins=gpins,
      n_train=int(train.sum()),n_eval=int(ev.sum()),blocks=score,world=total,direction_labels_read=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private.npz",t=t[1:][ev],**target,**trace)
if __name__=="__main__":
    run(Path(sys.argv[1]))
