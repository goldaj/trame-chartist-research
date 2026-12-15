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
    o={}
    for yr in v:
        a,b=v[yr],I[yr]
        for k in ('t','y','p','q'):np.testing.assert_array_equal(a[k],b[k])
        t,y,p,q=[a[k] for k in ('t','y','p','q')]
        base=q>p; bh=base==y
        W=np.where(y,.5/sum(y),.5/sum(~y))
        BA=lambda good:float(np.sum(W[good]))
        P={'volume':a['volume'],'trunk':b['trunk'],'grammar':b['grammar']}
        expected={2019:(.5170393076090876,.5246724365909364,.5301568698160837),2020:(.6005503745604648,.6009478672985782,.6009478672985782),2021:(.5568407138136153,.5267529892447276,.5407979330649522)}
        for w,z in zip(P.values(),expected[yr]):assert abs(BA((w>p)==y)-z)<1e-12
        G={k:(w>p)==y for k,w in P.items()}
        M=t.astype('datetime64[s]').astype('datetime64[M]')
        masks=np.asarray([M==x for x in np.unique(M)])
        N=np.c_[(masks&y).sum(1),(masks&~y).sum(1)]
        J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)))
        denom=N[J].sum(1)
        menu={}
        for keys in (('volume','grammar'),('volume','trunk'),('trunk','grammar'),('volume','trunk','grammar')):
            H=np.array([G[k] for k in keys]); nr=H.sum(0)
            r=(~bh)&(nr>0); oracle=BA(bh|r)
            span=np.sort(W[(nr>0)&(nr<len(keys)) | ((nr>0)&~bh) | ((nr<len(keys))&bh)])
            maxmiss=int(sum(np.cumsum(span)<=oracle-.6+1e-15)) if oracle>=.6 else None
            row={'oracle':oracle,'corrected':int(r.sum()),
                'unique':{k:int(sum(H[i]&(nr==1)&~bh)) for i,k in enumerate(keys)},
                'max_smallest_consequential_misses':maxmiss}
            if len(keys)==2:
                A,B=(P[k] for k in keys)
                active=((A>p)==(B>p))&((A>p)!=base)
                out=np.where(active,(A+B)/2,q);h=(out>p)==y
                np.testing.assert_array_equal(h,np.where(active,H[0],bh))
                C=np.c_[(masks&y&h).sum(1),(masks&~y&h).sum(1)]
                row.update(ba=BA(h),brier=float(np.square(out-y).mean()),switches=int(active.sum()),
                    lower=float(np.quantile((C[J].sum(1)/denom).mean(1),.05)),
                    repairs=int(sum(h&~bh)),harms=int(sum(~h&bh)))
            menu['+'.join(keys)]=row
        o[yr]={'n':len(t),'reference':BA(bh),'menus':menu}
    print(json.dumps({'blobs':BLOBS,'years':o},indent=2))
if __name__=='__main__':main()
