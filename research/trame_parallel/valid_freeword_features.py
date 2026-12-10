"""Audit closed free/commutative glyphs' exact feature redundancy."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.freeword_h1_1035 import make,W

def audit():
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("M1",f,60); result={}
    for name,row,delay,require in [
        ("H1",tr.hourly(root,54)[0],3*tr.H1,3730),
        ("D1",tr.daily_record(root,38)[0],2*tr.DAY,150)]:
        t=row["t"];assert t.max()<tr.END
        a,ok,act=make(mt,mx,t-delay)
        assert ok.all() and act.sum()==require
        f=a["front"][act,-4:];b=a["matched"][act,-4:]
        np.testing.assert_equal(a["front"][:,:-4],a["matched"][:,:-4])
        for z in [f,b]:
            assert (z[:,0]>0).all() and (z[:,1]==0).all()
            np.testing.assert_allclose(z[:,2],(1-z[:,3])/2,atol=1e-14)
        assert (f[:,0]>=b[:,0]).all()
        d=np.rint(W*(f[:,0]-b[:,0])).astype(int)
        result[name]=dict(total=len(t),closed=len(f),delayed=int((d>0).sum()),
            duration_identical=int((f[:,0]==b[:,0]).sum()),
            glyph_identical=int((f==b).all(1).sum()),neutral_share_changed=int((f[:,3]!=b[:,3]).sum()),
            max_delay=int(d.max()))
    return dict(result=result,pins=pins)

if __name__=="__main__":print(json.dumps(audit(),sort_keys=True,indent=2))
