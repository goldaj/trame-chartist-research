"""Matched pre-2022 Binance minute archives: taker-initiated buy/sell imbalance."""
import json,sys,numpy as np,csv,io,zipfile
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
def run(folder):
    pins={};result={}
    for year in range(2017,2022):
        f=folder/f"BTCUSDT-1m-{year}-11.zip";pin=f.with_suffix(".zip.CHECKSUM").read_text().split()[0]
        assert sha256(f.read_bytes()).hexdigest()==pin
        z=zipfile.ZipFile(f);assert len(z.namelist())==1
        data=np.asarray([[float(x) for x in r] for r in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode()))])
        assert data.shape[1]==12
        o,H,L,c,V,e,Q,N,B,BQ=data[:,:11].T[1:]
        t=data[:,0].astype(np.int64)
        start=int(datetime(year,11,1,tzinfo=timezone.utc).timestamp())*1000
        assert t.min()>=start and t.max()<start+30*86400000 and (np.diff(t)>0).all() and (t%60000==0).all()
        assert (e.astype(np.int64)==t+59999).all() and (o>0).all() and (c>0).all()
        assert ((V>=0)&(B>=0)&(B<=V)&(BQ>=0)&(BQ<=Q)&(N>=0)).all()
        ts=np.arange(start,start+30*86400000,3600000,dtype=np.int64)
        vals=[];returns=[];support=[]
        for mins in (5,180):
            end=ts-mins*60000; target=end[:,None]-np.arange(15,0,-1)*60000
            ix=np.minimum(np.searchsorted(t,target),len(t)-1)
            v=V[ix].sum(1)
            support.append((t[ix]==target).all(1)&(v>0)&(e[ix[:,-1]]<end))
            vals.append(2*B[ix].sum(1)/np.maximum(v,1e-20)-1)
            returns.append(np.sign(c[ix[:,-1]]-o[ix[:,0]]))
        m=support[0]&support[1];imb=[v[m] for v in vals]
        k=[(v>.05).astype(int)-(v<-.05).astype(int) for v in imb]
        result[year]=dict(total_rows=len(t),missing_rows=30*24*60-len(t),matched=int(m.sum()),
            changed_clock=int((k[0]!=k[1]).sum()),opposite_clock=int((k[0]*k[1]<0).sum()),
            nonneutral_fresh=int((k[0]!=0).sum()),opposite_fresh_price=int((k[0]*returns[0][m]<0).sum()),
            opposite_old_price=int((k[1]*returns[1][m]<0).sum()))
        pins[f.name]=pin
    agg={k:sum(r[k] for r in result.values()) for k in result[2017]}
    return dict(by_year=result,totals=agg,pins=pins,fit=False,source="Binance BTCUSDT, quote USDT not USD")
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),sort_keys=True,indent=2))
