"""H1-851: first transition from cross-venue accord to opposition."""
import csv, io, json, sys, zipfile
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
PROTOCOL="755482504910b11dbbd5b389c4a55d9a5b5c1545"
H=3600

def load_binance(folder):
    archive=sorted(folder.glob("BTCUSDT-1h-*.zip"))
    assert [f.stem[-7:] for f in archive]==np.arange(
        np.datetime64("2017-08"),np.datetime64("2022-01"),dtype="datetime64[M]").astype(str).tolist()
    t=[]; flow=[]; pins={}; rejected=0
    for f in archive:
        pin=sha256(f.read_bytes()).hexdigest()
        assert pin==f.with_suffix(".zip.CHECKSUM").read_text().split()[0]
        pins[f.name]=pin
        with zipfile.ZipFile(f) as z:
            assert len(z.namelist())==1
            with z.open(z.namelist()[0]) as zf:
                for r in csv.reader(io.TextIOWrapper(zf)):
                    assert len(r)==12
                    a,b=int(r[0]),int(r[6])
                    if a%(H*1000)!=0 or b!=a+H*1000-1:
                        rejected+=1
                        continue
                    end=(b+1)//1000
                    assert not t or t[-1]<end
                    assert str(np.datetime64(a//1000,"s").astype("datetime64[M]"))==f.stem[-7:]
                    v,buy=float(r[7]),float(r[10])
                    assert 0<=buy<=v and 0<=float(r[9])<=float(r[5]) and int(r[8])>=0
                    t.append(end);flow.append(2*buy/v-1 if v>0 else 0.)
    return np.array(t),np.array(flow),pins,rejected

def scan(u,v):
    a=np.sign(u)*np.sign(v)
    n=len(a)
    out={k:np.zeros((n,5)) for k in ("cross","reverse","bag")}
    for j in range(2,a.shape[1]):
        p,q,r=a[:,j-2],a[:,j-1],a[:,j]
        x=np.c_[np.ones(n),np.full(n,(j+1)/4),np.sign(u[:,j]),u[:,j],v[:,j]]
        rules={"cross":(p==1)&(q==1)&(r==-1),
               "reverse":(p==-1)&(q==1)&(r==1),
               "bag":(p+q+r==1)&(p*q*r==-1)}
        for k,r in rules.items():
            hit=r&(out[k][:,0]==0);out[k][hit]=x[hit]
    return out

def check():
    u=np.array([[.2,.3,.2,0],[.2,.3,.2,0]])
    v=np.array([[.5,.4,-.3,0],[-.3,.4,.5,0]])
    z=scan(u,v)
    assert z["cross"][:,0].tolist()==[1,0] and z["reverse"][:,0].tolist()==[0,1]
    assert z["bag"][:,0].tolist()==[1,1]
    np.testing.assert_array_equal(z["cross"],scan(u[:,:3],v[:,:3])["cross"])
    assert not scan(u,v*0)["cross"].any()

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    mt,mx=read("M1",f,60);bt,bf,bpins,rejected=load_binance(root/"crossvenue02")
    n=len(t);m=np.empty((n,4));v=np.empty((n,4));ok=np.zeros(n,bool)
    end=t-3*H
    off=np.arange(240,-1,-1)*60
    for a in range(0,n,800):
        s=slice(a,a+800)
        want=end[s,None]-off
        i=np.minimum(np.searchsorted(mt,want),len(mt)-1)
        w=end[s,None]-H*np.arange(3,-1,-1)
        j=np.minimum(np.searchsorted(bt,w),len(bt)-1)
        price=mx[i,3]
        ok[s]=(mt[i]==want).all(1)&(bt[j]==w).all(1)&(price>0).all(1)
        vote=np.sign(np.diff(price,axis=1)).reshape(-1,4,60)
        m[s]=vote.mean(2);v[s]=bf[j]
    b2019=int(np.datetime64("2019-01-01","s").astype(int))
    b2018=int(np.datetime64("2018-01-01","s").astype(int))
    tr_long=(t < b2019-20*H)&ok
    tr_short=tr_long&(t>=b2018)
    ev=(t>=b2019)&ok
    assert tr_long.sum()>tr_short.sum()>7000 and ev.sum()>20000
    mat=scan(m,v)
    mat["flow"]=np.c_[v,v.mean(1)]
    mat["price"]=np.c_[m,m.mean(1)]
    pp={"base":q.copy()};counts={}
    for name,x in mat.items():
        cuts=x[:,0]>0
        if name in ("cross","reverse","bag"):
            counts[name]={k:int((mask&cuts).sum()) for k,mask in
                          (("long",tr_long),("short",tr_short),("eval",ev))}
        for tag,train in (("long",tr_long),("short",tr_short)):
            key="cross" if (name,tag)==("cross","long") else name+"_"+tag
            pp[key]=q.copy()
            pp[key][ev]=np.clip(q[ev]+.5*fit(x,y,train,ev),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,binance_zip_sha256=bpins,h1_sha256=tr.SOURCE,reference_sha256=base,
      n_short=int(tr_short.sum()),n_long=int(tr_long.sum()),binance_rows=len(bt),binance_irregular_rejected=rejected,
      n_eval=int(ev.sum()),closed=counts,
      matched=summary(t[ev],y[ev],p[ev],{k:w[ev] for k,w in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=ev,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
