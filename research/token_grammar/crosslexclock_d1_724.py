"""D1-724: local causal dictionary transfer and next-symbol audit."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.phasereset_d1_722 import fit
from research.token_grammar.wickchoir import read,summary
PROTOCOL="c3de5337692d65bca2f09123599c467f7d941722"
def glyph(z):
    r=np.round(np.diff(z,axis=1),12);v=abs(r);s=np.empty(r.shape,int)
    s[:,:4]=4
    h=np.median(np.lib.stride_tricks.sliding_window_view(v,4,axis=1)[:,:-1],axis=2)
    a=r[:,4:];s[:,4:]=np.where(a==0,4,(a>0)*2+((abs(a)-h)>1e-12))
    return s
def table(s,reverse=False):
    a,b=s[:,:-1],s[:,1:]
    if reverse:a,b=b,a
    tab=np.full((len(s),5,5),.5)
    np.add.at(tab,(np.arange(len(s))[:,None],a,b),1)
    return tab/tab.sum(2,keepdims=True)
def blocks(g):
    a,b=glyph(g),glyph(g[:,::2]);prev=a[:,71:-1];cur=a[:,72:]
    n=np.arange(len(a))[:,None]
    slices={"native":table(a[:,4:72]),"cross":table(b[:,4:36]),"reversed":table(b[:,4:36],True)}
    slices["blend"]=(slices["native"]+slices["cross"])*.5
    u=np.full((len(a),5),.5);np.add.at(u,(n,a[:,4:72]),1);u/=u.sum(1,keepdims=True)
    slices["uni"]=np.broadcast_to(u[:,None,:],slices["native"].shape)
    features={};results={}
    for k,j in slices.items():
        p=j[n,prev];loss=-np.log2(np.take_along_axis(p,cur[:,:,None],2)[:,:,0])
        s=np.where(cur<2,-1,np.where(cur<4,1,0))
        features[k]=np.c_[loss.mean(1),loss[:,-1],j[np.arange(len(a)),a[:,-1],2:4].sum(1),(s*loss).mean(1)]
        results[k]=(loss.mean(1),(p.argmax(2)==cur).mean(1))
    return features,results
def check():
    x=np.array([[0,1,2,2]])
    assert not np.array_equal(table(x),table(x,True))
    z=np.cumsum(np.sin(np.arange(100)+.4))[None,:]
    np.testing.assert_array_equal(glyph(z)[:,:-1],glyph(z[:,:-1]))
def bench(t,y,p,q,g,ok):
    fs,d=blocks(g)
    pred,adj=fit(t,y,p,q,fs,ok)
    assert adj.any()
    d={k:dict(bits=float(v[0][adj].mean()),accuracy=float(v[1][adj].mean())) for k,v in d.items()}
    rep={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()}
    return dict(n=int(adj.sum()),symbols_per_origin=24,syntax=d,repairs=rep,
       matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),pooled=summary(t,y,p,pred)),adj,pred
def run(out):
    check();root=Path(".")
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);grid=t[:,None]-2*tr.DAY-np.arange(96,-1,-1)*tr.H1
    v,ok,_=ref.on_grid(grid,ht,hx[:,3],0)
    args=(t,y,p,q)
    info,adj,pred=bench(*args,v,ok.all(1))
    bt,bp,gt,gp,src=ref.build(root)
    b,bok,_=ref.on_grid(grid,bt,bp,0);g,gok,_=ref.on_grid(grid,gt,gp,6*tr.H1)
    same=(bok&gok).all(1)
    usd,ma,up=bench(*args,b,same);gold,ga,gp=bench(*args,b-g,same)
    np.testing.assert_array_equal(ma,ga)
    comparative=summary(t[ga],y[ga],p[ga],{k:v[ga] for k,v in dict(base=q,cross=gp["cross"],usd=up["cross"],gold_native=gp["native"],usd_native=up["native"]).items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,native=info,usd=usd,gold=gold,comparative=comparative,**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,gold_adjustable=ga,**pred,
       **{"gold_"+k:v for k,v in gp.items()},**{"usd_"+k:v for k,v in up.items()})
if __name__=="__main__":
    run(Path(sys.argv[1]))
