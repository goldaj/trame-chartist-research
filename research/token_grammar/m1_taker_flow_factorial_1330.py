"""Matched 2-by-2 initiative flow experiment, five pre-2022 November M1 archives."""
import csv,io,json,sys,zipfile,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.trame_parallel.gram_h1_origin_timestamp_guard import clock,audit,check
def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    minute_pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    dt,proof=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);idx=np.searchsorted(ht,t);origin=t-tr.H1
    assert np.array_equal(ht[idx],t) and np.array_equal(ht[idx-1],origin) and np.array_equal(y,hx[idx,3]>hx[idx-1,3])
    mt,mx=read("M1",f,60);pin={};parts=[]
    for yr in range(2017,2022):
        zipf=root/"binance_minute_5"/f"BTCUSDT-1m-{yr}-11.zip"
        raw=zipf.read_bytes();s=sha256(raw).hexdigest()
        assert s==zipf.with_suffix(".zip.CHECKSUM").read_text().split()[0]
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            assert len(z.namelist())==1
            g=np.array(list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode()))),float)
        assert g.shape[1]==12 and (g[:,0]%60000==0).all() and (g[:,6]==g[:,0]+59999).all() and (g[:,9]<=g[:,5]).all()
        date=g[:,0].astype(np.int64).astype("datetime64[ms]").astype("datetime64[M]")
        assert (date==np.datetime64(f"{yr}-11")).all()
        pin[zipf.name]=s;parts.append(g)
    a=np.concatenate(parts);te=a[:,0].astype(np.int64)//1000+60
    assert (np.diff(te)>0).all()
    cal=origin.astype("datetime64[s]").astype("datetime64[M]").astype(int);yrs=cal//12+1970
    use=(cal%12==10);t,y,p,q,yrs=(x[use] for x in (t,y,p,q,yrs))
    ok=np.ones(len(t),bool);fields={}
    for name,delay in (("fresh",300),("old",10800)):
        actual,want=clock(t,step=60,n=15,publication_guard=delay)
        audit(t,want,delay)
        ix=np.minimum(np.searchsorted(te,want[:,1:]),len(a)-1)
        sm=np.minimum(np.searchsorted(mt,want[:,1:]),len(mt)-1)
        z=a[ix];bs=mx[sm]
        V=z[:,:,5].sum(1)
        clean=(te[ix]==want[:,1:]).all(1)&(mt[sm]==want[:,1:]).all(1)&(V>0)&(bs[:,:,4].sum(1)>0)
        ok&=clean
        xp=np.c_[np.log(z[:,-1,4]/z[:,0,1]),np.log(bs[:,-1,3]/bs[:,0,0]),
            np.log(z[:,:,2].max(1)/z[:,:,3].min(1)),np.log1p(V),np.log1p(z[:,:,8].sum(1))]
        flow=2*z[:,:,9].sum(1)/np.maximum(V,1e-20)-1
        fields[name+"_base"]=xp;fields[name+"_flow"]=np.c_[xp,flow]
    train=ok&(yrs<2019);obs=ok&(yrs>=2019)
    assert train.sum()>1300 and obs.sum()>1900
    pp={"base":q[obs].copy()}
    for k,x in fields.items():
        a=x[train];mu=a.mean(0);sd=np.maximum(a.std(0),.001)
        u=np.clip((a-mu)/sd,-6,6);v=np.clip((x[obs]-mu)/sd,-6,6)
        coef=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-q[train])/len(u))
        pp[k]=np.clip(q[obs]+.5*v@coef,0,1)
    pp["cross"]=pp.pop("fresh_flow")
    out.mkdir(parents=True,exist_ok=True)
    stats=dict(protocol="H1-1330-m1-taker-flow-factorial",source_sha256=tr.SOURCE,reference_sha256=proof,
        archive_pins=pin,minute_pins=minute_pins,train_n=int(train.sum()),matched_n=int(obs.sum()),
        pooled=summary(t[obs]-tr.H1,y[obs],p[obs],pp),
        by_year={int(k):summary((t[obs]-tr.H1)[yrs[obs]==k],y[obs][yrs[obs]==k],p[obs][yrs[obs]==k],{n:v[yrs[obs]==k] for n,v in pp.items()}) for k in (2019,2020,2021)})
    (out/"metrics.json").write_text(json.dumps(stats,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t[obs],y=y[obs],prior=p[obs],**pp)
def rescore(out):
    d=np.load(out/"private_predictions.npz")
    j=json.loads((out/"metrics.json").read_text())
    t,y,p=(d[k] for k in ("t","y","prior"));o=t-tr.H1
    yrs=o.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    pp={k:d[k] for k in d.files if k not in ("t","y","prior")}
    q=summary(o,y,p,pp)
    assert all(v["ba"]==j["pooled"]["scores"][k]["ba"] for k,v in q["scores"].items())
    j["pooled"]=q
    j["by_year"]={int(k):summary(o[yrs==k],y[yrs==k],p[yrs==k],{n:v[yrs==k] for n,v in pp.items()}) for k in (2019,2020,2021)}
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True,allow_nan=False)+"\n")
if __name__=="__main__":
    (rescore if "--rescore" in sys.argv else run)(Path(sys.argv[1]))

