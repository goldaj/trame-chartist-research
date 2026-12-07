"""Exploratory slow-state attention with seven full days of conservatism."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr, attentiontape_h1 as en, attentionbiling_d1 as fr
from research.token_grammar.wickchoir import summary

PROTOCOL="1c24d57739d01ef7dc339e21b1019ea6329c30ec"
PINS={"EN":{"Bitcoin":"93019c79c832254feec0be194c51703a54f2acf3cbe0d413b7bd203bde731b57",
            "Gold":"e86975305dba141fe4d3fe4ef15019969c8b3b96eb50870810649958c606e03e"},
      "FR":{"Bitcoin":"185852d423dff11bd501d590209f35beeb14f5d0736a4f0f8cd300167effd100",
            "Or":"0914b17489d8a6233a9eb5d4cef1b448e2b9b04a5d2da6216c23d1c045e5f283"}}

def windows(o,start,a):
    ix=o//tr.DAY-start-8
    ok=(ix>=14)&(ix<len(a))
    k=np.clip(ix,14,len(a)-1)
    def g(j):
        return np.tanh(a[j]-a[j[:,None]-np.arange(1,8)].mean(1))
    z=g(k); old=g(k-7)
    both=lambda x:np.c_[x,x[:,0]*x[:,1]]
    return dict(cross=both(z),old=both(old),en=z[:,:1],fr=z[:,1:]),ok,ix

def check():
    tr.check()
    q=np.arange(80)
    a=np.c_[q*.01,q*q*.001]
    ts=np.array([40*tr.DAY-1,40*tr.DAY])
    v,ok,idx=windows(ts,0,a)
    assert ok.all() and idx.tolist()==[31,32] and not np.array_equal(v["cross"][0],v["cross"][1])
    a[33:]*=55
    w,_,_=windows(ts,0,a)
    for k in v: np.testing.assert_array_equal(v[k],w[k])
    assert not windows(np.array([21*tr.DAY]),0,a)[1].any()

def payload(root):
    all_z=[]
    for language,folder,parse in (("EN",root/"exotic400/private",en.parse),("FR",root/"daily317/private",fr.parse)):
        data=[]
        for title,h in PINS[language].items():
            b=(folder/(title+".body")).read_bytes();assert sha256(b).hexdigest()==h
            data.append(np.array(parse(b,title),dtype=float))
        all_z.append(np.log((data[0]+1)/(data[1]+1)))
    start=int(np.datetime64(en.START,"D").astype(int))
    return start,np.column_stack(all_z)

def main(out):
    check(); root=Path(".")
    dt,ref=tr.hourly(root,54)
    t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    base,x=payload(root)
    obs,ok,ids=windows(t-tr.H1,base,x)
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.H1); ev=ok&(m==d)
        if train.sum()<720 or np.unique(ids[train]).size<30 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                attention_pins=PINS,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                distinct_adjusted_source_days=int(np.unique(ids[adj]).size),
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
