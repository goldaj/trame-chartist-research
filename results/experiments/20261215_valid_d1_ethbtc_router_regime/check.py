"""Exact aggregate replay. Usage: python check.py PATH_VOLUME PATH_INTERVALS from data root."""
import contextlib, hashlib, io, json, sys
from pathlib import Path
import numpy as np
from zipfile import ZipFile
from hashlib import sha256
import csv, io
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
BLOBS=('91778cf7941e1ee3c7d8486c14a4dbc507ba27ca','c0f338a2f9f4a7377e3914be39cf0a3c57735765')
def replay(filename,blob,volume):
    p=Path(filename)
    x=p.read_bytes()
    assert hashlib.sha1(f'blob {len(x)}\0'.encode()+x).hexdigest()==blob
    out={}
    def capture(yr,t,y,p,q,P,m):
        out[yr]={'t':t[m],'y':y[m],'p':p[m],'q':q[m],
          **({'volume':P['nine_vol'][m]} if volume else {'trunk':P['trunk'],'grammar':P['grammar']})}
    s=x.decode().replace('        R[str(yr)]', '        capture(yr,t,y,p,q,P,m)\n        R[str(yr)]')
    ns={'__name__':'__replay__','capture':capture}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(s,str(p),'exec'),ns);ns['main']()
    assert tuple(out)==(2019,2020,2021)
    return out
def release(folder):
    files=sorted(folder.glob("ETHBTC-1h-202[01]-*.zip.CHECKSUM"));assert len(files)==24
    assert sha256(b''.join(p.read_bytes() for p in files)).hexdigest()=="bfde2dc009fd0e9b4b305abb10094818c52aa548347160ee8a13bb14c870047f"
    T=[];X=[]; rejected=0
    for p in files:
        want,name=p.read_text().split();z=folder/name
        assert p.name==z.name+".CHECKSUM" and sha256(z.read_bytes()).hexdigest()==want
        with ZipFile(z) as f:
            names=f.namelist();assert len(names)==1 and names[0].endswith(".csv")
            for row in csv.reader(io.StringIO(f.read(names[0]).decode('ascii'))):
                a,b=int(row[0]),int(row[6])
                assert 1577836800000<=a<1640995200000 and a%3600000==0
                if b!=a+3599999:
                    rejected+=1; continue
                t=(b+1)//1000; v=float(row[4])
                if t<tr.END:
                    assert v>0 and np.isfinite(v)
                    T.append(t);X.append(np.log(v))
    T=np.array(T);assert np.all(np.diff(T)>0)
    return T,np.array(X),rejected
def get(t,x,points):
    j=np.minimum(np.searchsorted(t,points),len(t)-1)
    return x[j],(t[j]==points).all(1)
def main():
    v=replay(sys.argv[1],BLOBS[0],True); I=replay(sys.argv[2],BLOBS[1],False)
    for yr in v:
        for k in ('t','y','p','q'):np.testing.assert_array_equal(v[yr][k],I[yr][k])
    t,y,p,q=[np.concatenate([v[k][field] for k in v if k>=2020]) for field in ('t','y','p','q')]
    assert np.all(np.diff(t)==86400)
    years=t.astype('datetime64[s]').astype('datetime64[Y]')
    P=np.c_[np.concatenate([v[k]['volume'] for k in v if k>=2020]),np.concatenate([I[k]['grammar'] for k in I if k>=2020])]
    d=P>p[:,None]; base=q>p; dif=d!=base[:,None]
    c,x=read('H1',Path('input'),3600)
    k=c<1640995200;c,x=c[k],x[k]
    assert sha256(c.astype('<i8').tobytes()+x.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    rt,rx,rejected=release(Path('ethphase_sources'))
    a=t[:,None]-86400-3600*np.array([36,12])
    assert np.all(a<t[:,None]-86400)
    R0,G0=get(rt,rx,a);R1,G1=get(rt,rx,a-6*3600);B0,G2=get(c,np.log(x[:,3]),a)
    ok=G0&G1&G2
    feature={name:np.sign(np.diff(r,axis=1)[:,0]).astype(int) for name,r in
                [('ratio',R0),('ratio_early',R1),('btc',B0)]}
    feature['plain']=np.zeros(len(t),int)
    outputs={}
    for mode in feature:
        signs=feature[mode]
        choice=q.copy();ready=np.zeros(len(t),bool)
        hist=[{-1:[],0:[],1:[]} for _ in range(2)]
        for j in range(len(t)):
            k=j-2
            if k>=0 and ok[k]:
                assert t[k]+2*86400<=t[j]
                for b in range(2):
                    if dif[k,b]:hist[b][signs[k]].append((k,1 if d[k,b]==y[k] else -1))
            if not ok[j]:continue
            candidates=[]
            for b in range(2):
                use=hist[b][signs[j]][-8:]
                if len(use)>=8:
                    ready[j]=True
                    rank=sum(h[1] for h in use)
                    if rank>0 and dif[j,b]:candidates.append((rank,b))
            candidates.sort(reverse=True)
            if candidates and (len(candidates)==1 or candidates[0][0]>candidates[1][0]):
                choice[j]=P[j,candidates[0][1]]
        outputs[mode]=(choice,ready)
    outputs['TWIN']=(q,np.ones(len(t),bool))
    result={}
    for yr in (2020,2021):
        m=years==np.datetime64(str(yr),'Y')
        yy=y[m];B=(q[m]>p[m])==yy
        group=t[m].astype('datetime64[s]').astype('datetime64[M]')
        masks=np.asarray([group==x for x in np.unique(group)])
        N=np.c_[(masks&yy).sum(1),(masks&~yy).sum(1)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)))
        denom=N[J].sum(1)
        res={}
        for name,(u,ready) in outputs.items():
            w=u[m];hit=(w>p[m])==yy;delta=hit.astype(int)-B.astype(int)
            C=np.c_[(masks&yy&hit).sum(1),(masks&~yy&hit).sum(1)]
            Delta=np.c_[((masks&yy)*delta).sum(1),((masks&~yy)*delta).sum(1)]
            res[name]=dict(ba=float((hit[yy].mean()+hit[~yy].mean())*.5),
                brier=float(np.square(w-yy).mean()),ready=int(ready[m].sum()),
                switched=int(sum(delta!=0)),repaired=int(sum(delta==1)),harmed=int(sum(delta==-1)),
                lower=float(np.quantile((C[J].sum(1)/denom).mean(1),.05)),
                ci_pp=np.quantile(100*(Delta[J].sum(1)/denom).mean(1),[.025,.975]).tolist())
        result[str(yr)]={'n':int(m.sum()),'support':int((m&ok).sum()),'regime_counts':{k:np.bincount(v[m&ok]+1,minlength=3).tolist() for k,v in feature.items()},'scores':res}
    print(json.dumps({'blobs':BLOBS,'archive_closures':len(rt),'rejected_off_hour':rejected,'years':result},indent=2))
if __name__=='__main__':main()
