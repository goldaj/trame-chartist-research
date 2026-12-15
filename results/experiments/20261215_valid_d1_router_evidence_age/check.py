"""Exact aggregate replay. Usage: python check.py PATH_VOLUME PATH_INTERVALS from data root."""
import contextlib, hashlib, io, json, sys
from pathlib import Path
import numpy as np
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
def main():
    v=replay(sys.argv[1],BLOBS[0],True); I=replay(sys.argv[2],BLOBS[1],False)
    for yr in v:
        for k in ('t','y','p','q'):np.testing.assert_array_equal(v[yr][k],I[yr][k])
    t,y,p,q=[np.concatenate([v[k][field] for k in v]) for field in ('t','y','p','q')]
    assert np.all(np.diff(t)==86400)
    years=t.astype('datetime64[s]').astype('datetime64[Y]')
    P=np.c_[np.concatenate([v[k]['volume'] for k in v]),np.concatenate([I[k]['grammar'] for k in I])]
    d=P>p[:,None]; base=q>p; dif=d!=base[:,None]
    outputs={}; records={}
    for mode in ('eight','days60','reset_year','consensus'):
        if mode=='consensus':
            go=(d[:,0]==d[:,1])&dif[:,0]
            outputs[mode]=(np.where(go,P.mean(1),q),np.ones(len(t),bool));continue
        choice=q.copy();ready=np.zeros(len(t),bool)
        hist=[[],[]]; age=np.zeros(len(t),int); previous=np.zeros(len(t),bool)
        for j in range(len(t)):
            if mode=='reset_year' and j>0 and years[j]!=years[j-1]:hist=[[],[]]
            k=j-2
            if k>=0 and (mode!='reset_year' or years[k]==years[j]):
                assert t[k]+2*86400<=t[j]
                for b in range(2):
                    if dif[k,b]:hist[b].append((k,1 if d[k,b]==y[k] else -1))
            candidates=[]
            for b in range(2):
                use=hist[b][-8:] if mode!='days60' else [u for u in hist[b] if j-u[0]<=60]
                if len(use)>=8:
                    ready[j]=True
                    rank=sum(h[1] for h in use)
                    if rank>0 and dif[j,b]:candidates.append((rank,b))
            candidates.sort(reverse=True)
            if candidates and (len(candidates)==1 or candidates[0][0]>candidates[1][0]):
                b=candidates[0][1]; choice[j]=P[j,b]
                h0=hist[b][-8:] if mode!='days60' else [u for u in hist[b] if j-u[0]<=60]
                age[j]=j-h0[0][0];previous[j]=years[h0[0][0]]!=years[j]
        outputs[mode]=(choice,ready); records[mode]=(age,previous)
    pro,ready=outputs['eight'];ages,prior=records['eight']
    outputs['bounded']=(np.where(ages<=60,pro,q),ready)
    outputs['TWIN']=(q,np.ones(len(t),bool))
    result={}
    for yr in (2019,2020,2021):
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
        filt=ages[m]>0
        take=filt&(ages[m]<=60)
        assert np.array_equal(filt,(pro[m]>p[m])!=(q[m]>p[m]))
        h0=(pro[m]>p[m])==yy
        delta=h0.astype(int)-B.astype(int)
        W=np.where(yy,.5/sum(yy),.5/sum(~yy))*delta
        rng=np.random.default_rng(20261215)
        boot=np.zeros(512); top=0.0
        for g in np.unique(group):
            for flag in (False,True):
                pool=np.flatnonzero(filt&(group==g)&((q[m]>p[m])==flag))
                n=int(take[pool].sum())
                if n:
                    rank=pool[np.argsort(-abs(pro[m][pool]-p[m][pool]),kind='stable')]
                    top+=W[rank[:n]].sum()
                    for i in range(len(boot)):
                        boot[i]+=W[rng.choice(pool,n,replace=False)].sum()
        tr=res['TWIN']['ba']; actual=float(W[take].sum())
        def meter(f):return dict(n=int(f.sum()),repairs=int(sum(delta[f]==1)),harms=int(sum(delta[f]==-1)),
                                contribution_pp=float(100*W[f].sum()))
        attribution=dict(ages_quantile=np.quantile(ages[m][filt],[.1,.5,.9]).tolist(),
            stale=meter(filt&~take),fresh=meter(take),past_model=meter(filt&prior[m]),
            witness_median=float(tr+np.median(boot)),witness_at_least=int(sum(boot>=actual-1e-14)),
            margin_witness=float(tr+top))
        result[str(yr)]={'n':int(m.sum()),'scores':res,'attribution':attribution}
    print(json.dumps({'blobs':BLOBS,'years':result},indent=2))
if __name__=='__main__':main()
