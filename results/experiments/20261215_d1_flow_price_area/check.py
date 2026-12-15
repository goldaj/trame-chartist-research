from pathlib import Path
import sys
src=Path(sys.argv[4]).read_text()
assert '\nassert hashlib.sha256(pred.read_bytes())' in src
exec(compile(src.split('\nassert hashlib.sha256(pred.read_bytes())',1)[0],sys.argv[4],'exec'))
raw={}
pins={};rejected=0
for yr in (2020,2021):
    for m in range(1,13):
        f=root/'crossvenue02'/f'BTCUSDT-1h-{yr}-{m:02}.zip';b=f.read_bytes()
        pin,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n.lstrip('*')==f.name and hashlib.sha256(b).hexdigest()==pin
        pins[f.name]=pin
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            names=[k for k in z.namelist() if k.endswith('.csv')];assert len(names)==1
            r=csv.reader(io.StringIO(z.read(names[0]).decode()))
            for q in r:
                if q[0].lower() in ('open_time','opentime'):continue
                a,c=int(q[0]),int(q[6])
                if a%(H*1000) or c!=a+H*1000-1:
                    rejected+=1;continue
                t=(c+1)//1000
                assert t<=END and t not in raw
                op,cl,hi,lo,vol,buy=map(float,[q[1],q[4],q[2],q[3],q[7],q[10]])
                assert 0<lo<=min(op,cl)<=max(op,cl)<=hi and np.isfinite(vol) and 0<=buy<=vol
                raw[t]=(np.log(cl/op),2*buy-vol)
def ori(x):
    return x*np.sign(x.sum())/(abs(x).sum() or 1)
def area(r,f):
    p,u=ori(r),ori(f)
    return float(np.r_[0,np.cumsum(u)[:-1]]@p-np.r_[0,np.cumsum(p)[:-1]]@u)
def feat(o,book):
    tt=[o-H-k*H for k in range(23,-1,-1)]
    assert tt[-1]==o-H
    if not all(j in book for j in tt):return None
    r,f=np.asarray([book[j] for j in tt]).T
    raw=int(np.sign(f.sum())) if np.sign(f.sum())*np.sign(r.sum())==-1 else 0
    return (raw if area(r,f)>0 else 0,raw if area(r,np.roll(f,12))>0 else 0,raw)
u=np.r_[1.,np.zeros(23)];v=np.roll(u,23)
assert area(v,u)==area(-v,-u)==1 and area(u,v)==-1
toy={k*H:(float(v[k-1]),float(-u[k-1])) for k in range(1,25)}
assert feat(25*H,toy)[0]==-1
assert feat(25*H,{**toy,25*H:(-100.,100.)})==feat(25*H,toy)
del toy[2*H];assert feat(25*H,toy) is None
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];o=t-D
assert len(t)==1826 and max(t)<END and np.all(o%D==0)
out={'source_sha256':pins,'rejected':rejected,'years':{}}
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    obs=o[m]; y=j['y'][m].astype(bool); p=j['prior'][m];q=j['additive'][m]
    s=[feat(int(k),raw) for k in obs]
    X=np.asarray([u if u is not None else (0,0,0) for u in s])
    both=(X[:,0]!=0)&(X[:,1]!=0)
    assert np.all(X[both,0]==X[both,1])
    arms={'TWIN':np.zeros(len(obs)),'area':X[:,0],'rotation':X[:,1],'no_phase':X[:,2]}
    out['years'][yr]=dict(qualified=sum(v is not None for v in s),activations={k:int(sum(v!=0)) for k,v in arms.items()},
        both_area_rotation=int(sum(both)),full=measure(obs,y,p,q,arms))
print(json.dumps(out,indent=2))
