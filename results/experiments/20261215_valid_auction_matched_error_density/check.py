from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from hashlib import sha256,sha1
import json,sys,numpy as np
BLOB="eb271b2d98a362b2dc926fca1e9a49cea618aed3"
D=86400
PINS={"H1":("exotic54/private_predictions.npz","cut","ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546",3600,[1,24]),
      "D1":("daily39/private_predictions.npz","additive","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383",D,[1,7])}
def dt(t):return datetime.fromtimestamp(int(t),timezone.utc)
def main():
    raw=Path(sys.argv[1]).read_bytes()
    assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==BLOB
    release=[int(datetime.fromisoformat(d["AuctionDate"]+"T"+d["ReleaseTime"]).replace(tzinfo=ZoneInfo("America/New_York")).timestamp())
             for v in json.loads(raw).values() for d in [v["fields"]]]
    assert len(set(release))==12
    start=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
    end=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
    out={}
    for h,(path,key,pin,step,durs) in PINS.items():
        p=Path(path); assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p) as z:
            a=z["t"]; m=(a>=start+(step if h=="H1" else 0))&(a<end)
            origin=a[m]-step;y=z["y"][m].astype(bool)
            q=z[key][m];prior=z["prior"][m]
        assert np.all(np.diff(origin)==step) and len(origin)==(8759 if h=="H1" else 365)
        assert np.isfinite(q).all() and np.isfinite(prior).all()
        w=np.where(y,50/y.sum(),50/(~y).sum())*((q>prior)!=y)
        ev=sorted((r//step+1)*step for r in release)
        assert all(r<e for r,e in zip(sorted(release),ev))
        for dur in durs:
            rng=np.random.default_rng(20261215)
            cp=np.r_[0,np.cumsum(w)]
            true=0.; draw=np.zeros(4096); counts=[]
            collision=np.zeros(len(origin),bool)
            for e in ev:
                alternatives=[b for q in range(-5,6)
                  if origin[0]<=(b:=e+q*7*D) and b+(dur-1)*step<=origin[-1]
                  and dt(b).month==dt(e).month==dt(b+(dur-1)*step).month]
                assert e in alternatives and len(alternatives)>=2
                ix=np.searchsorted(origin,alternatives); assert np.array_equal(origin[ix],alternatives)
                members=(ix[:,None]+np.arange(dur)).ravel()
                assert not collision[members].any()
                collision[members]=True
                s=cp[ix+dur]-cp[ix]
                true+=s[alternatives.index(e)]
                draw+=s[rng.integers(len(s),size=len(draw))]
                counts.append(len(s))
            tail=(1+np.sum(draw>=true-1e-10))/(1+len(draw))
            out[f"{h}_{dur}"]=dict(n=len(origin),event_count=len(ev),min_and_max_anchor_options=[min(counts),max(counts)],real_oracle_gain_pp=true,
                 matched_random_median_pp=float(np.median(draw)),matched_random_p95_pp=float(np.quantile(draw,.95)),
                 upper_tail_rank=tail,bonferroni_upper_tail=min(1.,4*tail))
    print(json.dumps({"index":BLOB,"seed":20261215,"draws":4096,"contrasts":out},indent=2))
if __name__=="__main__":main()
