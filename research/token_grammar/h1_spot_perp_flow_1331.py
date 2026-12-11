"""Matched spot/perpetual flow and conflict interactions with explicit H1 origins."""
import csv,io,zipfile,json,sys,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.trame_parallel.gram_h1_origin_timestamp_guard import audit,check
from research.trame_parallel.world_perp_spot_panel_2020_2021 import MONTHS,load
def load_rows(root):
    pins={};parts=[]
    for mo in MONTHS:
        d,m=load(root,mo);pins[mo]=d["sha256"]
        f=root/f"BTCUSDT-1h-{mo}.zip"
        with zipfile.ZipFile(f) as z:
            r=csv.reader(io.StringIO(z.read(z.namelist()[0]).decode()))
            a=np.asarray([row for row in r if row and row[0].isdigit()],float)
        a=a[np.isin(a[:,0],np.array(list(m)))]
        assert (a[:,[1,2,3,4,5]]>0).all() and (a[:,8]>=0).all()
        parts.append(a)
    return np.concatenate(parts),pins
def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,proof=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);idx=np.searchsorted(ht,t);origin=t-tr.H1
    assert np.array_equal(ht[idx],t) and np.array_equal(ht[idx-1],origin) and np.array_equal(y,hx[idx,3]>hx[idx-1,3])
    w=origin[:,None]-np.array([2,1])[None]*tr.H1;audit(t,w,300)
    pins={};M=[];vals=[];controls=[]
    for folder in ("crossvenue02","perp_flow_2020_2021"):
        a,h=load_rows(root/folder);pins[folder]=h
        end=a[:,0].astype(np.int64)//1000+3600
        ix=np.minimum(np.searchsorted(end,w),len(end)-1)
        M.append((end[ix]==w).all(1))
        z=a[ix];v=z[:,:,5]
        vals.append(2*z[:,:,9]/np.maximum(v,1e-20)-1)
        x=z[:,-1];controls.append(np.c_[np.log(x[:,4]/x[:,1]),np.log(x[:,2]/x[:,3]),np.log1p(x[:,5]),np.log1p(x[:,8])])
    ok=M[0]&M[1]
    core=np.concatenate(controls,axis=1)
    sx,px=vals
    z=lambda a:(a>.05).astype(int)-(a<-.05).astype(int)
    s,v=z(sx),z(px);carry=(s*v<0).all(1)&(s[:,0]==s[:,1])
    s,pv=sx[:,-1],px[:,-1]
    fields=dict(price_control=core,spot=np.c_[core,s],perp=np.c_[core,pv],add=np.c_[core,s,pv],
        interaction=np.c_[core,s,pv,s*pv],persistence=np.c_[core,s,pv,carry*np.sign(s)])
    start=int(np.datetime64("2020","s").astype(np.int64));sep=int(np.datetime64("2021","s").astype(np.int64))
    train=ok&(origin>=start)&(t<sep-20*tr.H1);obs=ok&(origin>=sep)
    assert train.sum()>8500 and obs.sum()==8735
    pp={"base":q[obs].copy()}
    for k,x in fields.items():
        a=x[train];mu=a.mean(0);sd=np.maximum(a.std(0),.001)
        u=np.clip((a-mu)/sd,-6,6);v=np.clip((x[obs]-mu)/sd,-6,6)
        coef=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-q[train])/len(u))
        pp[k]=np.clip(q[obs]+.5*v@coef,0,1)
    pp["cross"]=pp.pop("interaction")
    out.mkdir(parents=True,exist_ok=True)
    stats=dict(protocol="H1-1331-spot-perp-flow",source_sha256=tr.SOURCE,reference_sha256=proof,
        archive_pins=pins,train_n=int(train.sum()),matched_n=int(obs.sum()),persistence_n=int(carry[obs].sum()),
        pooled=summary(t[obs]-tr.H1,y[obs],p[obs],pp))
    (out/"metrics.json").write_text(json.dumps(stats,indent=2,sort_keys=True,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t[obs],y=y[obs],prior=p[obs],**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
