"""D1-540: paired release-episode audit, no new fit."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import ppifusion_d1 as dd,ppifusionhour_h1 as hh
PROTOCOL="9980bc306445b5388b2727bddbc20e77dd319cdd"
def load(root,g,step,span,expected):
    a=Path(root)/"a/private_predictions.npz";b=Path(root)/"b/private_predictions.npz"
    raw=a.read_bytes();assert raw==b.read_bytes()
    with np.load(a,allow_pickle=False) as z:
        o={k:z[k] for k in ("t","y","prior","adjustable","edition","base","cross","stale")}
    t=o["t"];m=o["adjustable"];idx=o["edition"][m]
    assert len(t)==expected and t.max()<tr.END and (np.diff(t)>0).all()
    assert ((idx>0)&(idx<36)).all()
    orig=t[m]-step;lag=orig-g[idx];assert ((lag>=0)&(lag<span*step)).all()
    p=o["prior"][m];y=o["y"][m].astype(bool)
    def score(key):return ((o[key][m]>p)==y).astype(int)
    return dict(origin=orig,id=idx,base=score("cross")-score("base"),
                stale=score("cross")-score("stale")),sha256(raw).hexdigest()
def aggregate(rows):
    a=np.array(rows)
    h=a[:,0];d=a[:,1]
    return dict(positive_both=int(((h>0)&(d>0)).sum()),negative_both=int(((h<0)&(d<0)).sum()),
        opposite=int((h*d<0).sum()),zero_at_least_one=int(((h==0)|(d==0)).sum()),
        net_h1=int(h.sum()),net_d1=int(d.sum()),
        leave_one_net_h1=[int((h.sum()-h).min()),int((h.sum()-h).max())],
        leave_one_net_d1=[int((d.sum()-d).min()),int((d.sum()-d).max())])
def run():
    ga,*_=dd.macro();gb,*_=hh.macro()
    d,ds=load("daily538",ga,tr.DAY,6,1826);h,hs=load("exotic625",gb,tr.H1,72,43800)
    dx=np.unique(d["id"]);hx=np.unique(h["id"]);common=np.intersect1d(dx,hx)
    masks={};short=[]
    for i in common:
        epd=d["id"]==i;eph=h["id"]==i
        dhour=h["origin"]//tr.DAY*tr.DAY
        ch=eph&np.isin(dhour,d["origin"][epd]);cd=epd&np.isin(d["origin"],dhour[eph])
        for kind,b,c in (("edition",eph,epd),("calendar",ch,cd)):
            masks.setdefault(kind,[]).append((i,b,c))
    output={}
    for kind,uses in masks.items():
        w={}
        for comp in ("base","stale"):
            nums=[];annual={}
            for i,b,c in uses:
                if not b.any() or not c.any():continue
                h1=h[comp][b];d1=d[comp][c]
                y=str(np.datetime64(int(ga[i]),"s"))[:4]
                pair=(int(h1.sum()),int(d1.sum()));nums.append(pair)
                annual.setdefault(y,[]).append(pair)
            def flips(data,po,m,comp):
                z=data[comp][np.any(np.stack([j[po] for j in m]),axis=0)]
                return [int((z>0).sum()),int((z<0).sum())]
            w[comp]=dict(**aggregate(nums),by_year={y:aggregate(a) for y,a in annual.items()},
              h1_repairs_harms=flips(h,1,uses,comp),d1_repairs_harms=flips(d,2,uses,comp))
        output[kind]=dict(n_h1=sum(int(b.sum()) for _,b,c in uses),n_d1=sum(int(c.sum()) for _,b,c in uses),comparisons=w)
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_pins={"h1":hs,"d1":ds},episodes={"common":len(common),"h1":len(hx),"d1":len(dx)},details=output,
      no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":run()
