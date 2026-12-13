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
    nom,_,_=glyph(d,0)
    fixed,_,_=glyph(d,2)
    assert (len(d),int(nom.sum()),int(fixed.sum()))==(1481,289,0)
    residual=relative(d)[nom,1:-1]
    h=np.vstack((np.eye(2),np.eye(2),np.repeat(np.c_[1-M[1:-1],M[1:-1]],2,axis=0)))
    options=np.array([(i,j) for i in range(len(h)) for j in range(i+1,len(h)) if abs(np.linalg.det(h[[i,j]]))>1e-12])
    matrix=np.linalg.inv(h[options])
    def alternate(s):
        return ((s[...,2:]==s[...,:-2]) & (s[...,1:-1]*s[...,:-2]==-1)).any(axis=-1)
    def robust_at_any(r,eps):
        b=np.r_[-1.,-1.,1.,1.,(r[:,None]+np.array([-1.,1.])).flatten()]
        coords=(matrix@b[options,None]).squeeze(-1)
        coords=coords[(abs(coords)<=1+eps).all(axis=1)]
        coords=np.clip(coords,-1,1)
        a=r[None,:]-coords@h[4::2].T
        s=(a>1+eps).astype(int)-(a<-1-eps).astype(int)
        assert len(s)>=4
        avoid=np.flatnonzero(~alternate(s))
        if avoid.size:
            k=avoid[0]
            adjusted=a[k]+np.clip(-a[k],-1,1)
            truth=(adjusted>eps).astype(int)-(adjusted<-eps).astype(int)
            assert not alternate(truth)
            return False
        return True
    assert robust_at_any(np.array([3,-3,3,0,0,0,0]),1e-10)
    assert not robust_at_any(np.array([1,-1,1,0,0,0,0]),1e-10)
    a=np.array([robust_at_any(r,1e-10) for r in residual])
    b=np.array([robust_at_any(r,1e-8) for r in residual])
    assert np.array_equal(a,b)
    return dict(n=len(d),nominal=int(nom.sum()),robust_fixed=int(fixed.sum()),robust_anywhere=int(a.sum()),adversarial_without_alternation=int((~a).sum()),archive_sha256=pins)
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),sort_keys=True))
