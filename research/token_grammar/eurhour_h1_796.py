"""H1-796: qualify matched hourly Bitstamp USD and EUR spot bars."""
from datetime import datetime,timezone
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PROTOCOL="0225227b81bd6922a6f7d85514068600c4c0b70a"
SHA={
 "btcusd":"24c19ee59e3c2e1d25b24471e09bb3fc3fb1d2aaa1b8cb6b802197385eb67cd2",
 "btceur":"1c2628937508c40c9dc4a6034724002fd0b88db33f5ac1174ed7ed72ed3bcf94",
 "btcusd-169":"0cf9be2d34d0986b97202bd804b28c0c82344e6f2e0a98979372e96e7116e3fd",
 "btceur-169":"818635e0fa4add569c6b6e3bb1602eb20dfcdc3d9aac0311554e48507bb9297f"}
def epoch(text):
    return int(datetime.fromisoformat(text).replace(tzinfo=timezone.utc).timestamp())
LO=epoch("2019-01-07");HI=epoch("2019-01-14")
def read_response(root,name):
    f=root/(name+".json");b=f.read_bytes()
    assert len(b)<100_000 and sha256(b).hexdigest()==SHA[name]
    d=json.loads(b)["data"]
    assert d["pair"]=="BTC/"+name[3:6].upper()
    rows={}
    for v in d["ohlc"]:
        k=int(v["timestamp"])
        o,h,l,c,vol=[float(v[w]) for w in ("open","high","low","close","volume")]
        assert k%tr.H1==0 and k<=HI and k not in rows
        assert np.isfinite([o,h,l,c,vol]).all() and 0<l<=min(o,c)<=max(o,c)<=h and vol>0
        rows[k]=(o,h,l,c,vol)
    return rows
def audit(root,out):
    expected=np.arange(LO,HI,tr.H1); data={}; extra={}
    for p in ("btcusd","btceur"):
        raw=read_response(root,p);fixed=read_response(root,p+"-169")
        assert sorted(fixed)==[*expected,HI]
        assert all(raw[k]==v for k,v in fixed.items())
        extra[p]=sum(t<LO for t in raw)
        assert extra[p]==11 and len(raw)==180
        data[p]=np.array([fixed[k] for k in expected])
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1)
    j=np.searchsorted(ht,expected+tr.H1)
    assert np.array_equal(ht[j],expected+tr.H1)
    usd=data["btcusd"];eur=data["btceur"]
    same=np.isclose(usd,hx[j],rtol=0,atol=1e-8)
    r=np.diff(np.round(np.log(usd[:,3]),12));s=np.diff(np.round(np.log(eur[:,3]),12));d=r-s
    week=np.array([datetime.fromtimestamp(int(t),timezone.utc).weekday()<5 for t in expected[1:]])
    z={}
    for k,m in (("all",np.ones(len(r),bool)),("weekday_utc",week),("weekend_utc",~week)):
        a=abs(r[m]);b=abs(s[m]);c=abs(d[m])
        z[k]=dict(n=int(m.sum()),same_sign=int((np.sign(r[m])==np.sign(s[m])).sum()),
             explicit_opposite=int((r[m]*s[m]<0).sum()),
             median_usd_bps=float(1e4*np.median(a)),median_eur_bps=float(1e4*np.median(b)),
             median_implied_bps=float(1e4*np.median(c)),max_implied_bps=float(1e4*c.max()))
    d=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),response_shas=SHA,
       previous_cache_sha=tr.SOURCE,api_early_rows=extra,hours=len(expected),cut_boundary_rows=2,
       usd_fields_within_1e_8=same.sum(0).tolist(),usd_complete_matches=int(same[:,:4].all(1).sum()),
       max_usd_cache_close_dollars=float(abs(usd[:,3]-hx[j,3]).max()),public_first_receipts_confirmed=0,returns=z)
    out.write_text(json.dumps(d,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    import sys
    audit(Path(sys.argv[1]),Path(sys.argv[2]))
