"""Binance hourly flow archive support on explicit Bitstamp decision time."""
import json,sys,numpy as np,csv,io,zipfile,calendar
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
def load_panel(folder):
    pins={}; rows=[];bad=0;slots=0;offgrid={};step=3600000
    for year in range(2017,2022):
        for m in range(8 if year==2017 else 1,13):
            f=folder/f"BTCUSDT-1h-{year}-{m:02d}.zip"
            pin=f.with_suffix(".zip.CHECKSUM").read_text().split()[0]
            assert sha256(f.read_bytes()).hexdigest()==pin
            z=zipfile.ZipFile(f);assert len(z.namelist())==1
            g=np.asarray([[float(x) for x in r] for r in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode()))])
            assert g.shape[1]==12
            t=g[:,0].astype(np.int64);start=int(datetime(year,m,1,tzinfo=timezone.utc).timestamp())*1000
            n=24*calendar.monthrange(year,m)[1];slots+=n
            assert np.all((t>=start)&(t<start+n*step)) and (np.diff(t)>0).all()
            assert np.all(g[:,[1,4]]>0)
            clock=(g[:,6]==t+step-1)&(t%step==0)
            if (~clock).any():offgrid[f.name]=int((~clock).sum())
            valid=(g[:,5]>=0)&(g[:,9]>=0)&(g[:,9]<=g[:,5])&(g[:,10]>=0)&(g[:,10]<=g[:,7])&(g[:,8]>=0)
            assert valid.all();bad+=int((~valid).sum())
            rows.append(g[clock]);pins[f.name]=pin
    a=np.concatenate(rows);assert len(rows)==53 and (np.diff(a[:,0])>0).all()
    return a,pins,slots,bad,offgrid
def run(folder,fore):
    a,pins,slots,bad,offgrid=load_panel(folder)
    boundary=1640995200;tt=np.load(fore)["t"];start=(a[:,0]/1000).astype(np.int64);end=start+3600
    assert len(tt)==43800 and tt.max()<boundary
    t=tt-3600
    result={}
    sta=[]
    for delay in (1,2):
        c=t-delay*3600;idx=np.minimum(np.searchsorted(end,c),len(end)-1)
        ok=(end[idx]==c)&(a[idx,5]>0)&(end[idx]+300<t)
        row=a[idx]
        imb=2*row[:,9]/np.maximum(row[:,5],1e-20)-1
        sym=(imb>.05).astype(int)-(imb<-.05).astype(int)
        sta.append((sym,ok,np.sign(row[:,4]-row[:,1])))
    x,y=sta; m=x[1]&y[1]
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    for ys in (2017,2018,2019,2020,2021):
        u=(yr==ys)&m
        result[ys]=dict(eligible=int((yr==ys).sum()),matched=int(u.sum()),different_symbol=int((u&(x[0]!=y[0])).sum()),
             opposite_price=int((u&(x[0]*x[2]<0)).sum()),opposite_clock=int((u&(x[0]*y[0]<0)).sum()))
    assert np.all((t[m]-3600+300)<t[m])
    nov=int(datetime(2017,11,1,tzinfo=timezone.utc).timestamp()); cut=int(datetime(2019,1,1,tzinfo=timezone.utc).timestamp())
    return dict(pins=pins,train_from_nov2017=int((m&(t>=nov)&(t<cut)).sum()),monitor_from_2019=int((m&(t>=cut)).sum()),unreported_year_2016=int((yr==2016).sum()),data_rows=len(a),bad_fields=bad,offgrid_excluded=offgrid,archive_slots=slots,by_year=result,fit=False)
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1]),sys.argv[2]),sort_keys=True,indent=2))
