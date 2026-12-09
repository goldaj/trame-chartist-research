"""D1-772: robust maturity-shape words in final-vintage Treasury archive."""
import json,sys,xml.etree.ElementTree as ET
from hashlib import sha256
from pathlib import Path
import numpy as np
PROTOCOL="b8a7d8cd3139715dc49fae8645b7e9bc7bf8098f"
KEYS=("3MONTH","1YEAR","2YEAR","3YEAR","5YEAR","7YEAR","10YEAR","20YEAR","30YEAR")
MATS=np.log([.25,1,2,3,5,7,10,20,30])
M=(MATS-MATS[0])/(MATS[-1]-MATS[0])

def relative(x):
    return x-((1-M)*x[:,0:1]+M*x[:,-1:])

def glyph(x,thr):
    r=relative(x)[:,1:-1]
    s=(r>thr+1e-10).astype(int)-(r<-thr-1e-10).astype(int)
    ok=(s[:,:-2]==s[:,2:])&(s[:,:-2]*s[:,1:-1]==-1)
    return ok.any(1),ok.argmax(1),s

def check():
    x=np.array([[0,3,-3,3,0,0,0,0,0],[0,2,-3,3,0,0,0,0,0],[0,2,2,3,0,0,0,0,0]])
    np.testing.assert_array_equal(glyph(x,2)[0],[1,0,0])
    np.testing.assert_array_equal(glyph(x+4+5*M,2)[0],[1,0,0])
    np.testing.assert_array_equal(glyph(x,0)[0],[1,1,0])

def run(root):
    check();p=Path("research/s3r_d1/treasury_pins.json")
    pins=json.loads(p.read_text());dates={}
    for y,h in pins.items():
        raw=(root/f"yield-{y}.xml").read_bytes()
        assert sha256(raw).hexdigest()==h and b"<!DOCTYPE" not in raw
        for v in ET.fromstring(raw).findall(".//{*}properties"):
            r={x.tag.rsplit("}",1)[-1]:x.text for x in v}
            d=r["NEW_DATE"][:10]
            assert d.startswith(y) and d not in dates
            if d>"2021-12-03":continue
            t=int(np.datetime64(d,"D").astype(int))
            assert t not in dates
            dates[t]=[int(round(100*float(r["BC_"+k]))) if r.get("BC_"+k) else np.nan for k in KEYS]
    t=np.array(sorted(dates));x=np.array([dates[k] for k in t])
    ok=(np.diff(t)>=1)&(np.diff(t)<=4)&np.isfinite(x[1:]).all(1)&np.isfinite(x[:-1]).all(1)
    td=t[1:][ok];d=np.diff(x,axis=0)[ok]
    q,i,_=glyph(d,0);r,j,s=glyph(d,2)
    assert np.all(q[r])
    v=d.copy();v[:,1:-1]=v[:,1:-1][:,::-1]
    rev=glyph(v,2)[0]
    slope=d[:,6]-d[:,2]
    m=(MATS[4]-MATS[2])/(MATS[6]-MATS[2])
    wing=d[:,4]-d[:,2]*(1-m)-d[:,6]*m
    yrs=td.astype("datetime64[D]").astype("datetime64[Y]").astype(str)
    out=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_sha256=pins,maturities=KEYS,days=int(len(td)),strict=int(q.sum()),robust=int(r.sum()),
      reverse=int(rev.sum()),reverse_changed=int((r!=rev).sum()),
      robust_near_flat_slope=int((r&(abs(slope)<=2)).sum()),
      robust_near_flat_slope_and_local_wing=int((r&(abs(slope)<=2)&(abs(wing)<=2)).sum()),
      first_triplet_robust=np.bincount(j[r],minlength=5).tolist(),
      by_year={y:dict(n=int((yrs==y).sum()),robust=int((r&(yrs==y)).sum())) for y in sorted(set(yrs))},
      price_targets_loaded=0)
    return out

if __name__=="__main__":
    v=run(Path(sys.argv[1]))
    Path(sys.argv[2]).write_text(json.dumps(v,indent=2,sort_keys=True)+"\n")
