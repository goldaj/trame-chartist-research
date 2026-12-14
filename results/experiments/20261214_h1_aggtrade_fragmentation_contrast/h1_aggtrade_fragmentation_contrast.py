from pathlib import Path
import numpy as np
from datetime import datetime,timezone
import hashlib,json,csv,io,zipfile,sys

def inputs(p):
    monthly={}
    for f in sorted(p.glob('BTCUSDT-aggTrades-2019-*.status.json')):
        r=json.loads(f.read_text());z=f.with_name(f.name.replace('.status.json','.zip'))
        if z.is_file() and r['status']=='received':monthly.setdefault(z.name[18:25],(z,r))
    return list(monthly.values())

def read(z,r):
    assert hashlib.sha256(z.read_bytes()).hexdigest()==r['zip_sha256'] and z.stat().st_size==r['zip_bytes']
    date=z.name.removeprefix('BTCUSDT-aggTrades-').removesuffix('.zip')
    start=int(datetime.fromisoformat(date+'T00:00:00+00:00').timestamp())*1000
    assert date.startswith('2019-')
    vals=np.zeros((24,3));prev_id=None;prev_end=None;prev_t=None;count=0;bad=0;gaps=0
    with zipfile.ZipFile(z) as Z:
        names=Z.namelist();assert len(names)==1 and names[0].endswith('.csv')
        with Z.open(names[0]) as stream:
            for a in csv.reader(io.TextIOWrapper(stream)):
                if not a[0].isdigit():
                    assert count==0
                    continue
                i,f,l,t=map(int,(a[0],a[3],a[4],a[5]))
                assert start<=t<start+86400000 and l>=f
                if prev_id is not None:
                    bad+=int(t<prev_t or i<=prev_id or f<=prev_end)
                    gaps+=int(i!=prev_id+1 or f!=prev_end+1)
                prev_id,prev_end,prev_t=i,l,t;count+=1
                j,part=divmod(t-start,3600000)
                if part>=3300000:continue
                q=a[6].strip().lower();assert q in ('true','false')
                side=1 if q=='false' else -1
                vals[j]+=side*np.array([1,l-f+1,float(a[2])])
    return np.arange(start//1000+3600,start//1000+86401,3600),vals,dict(date=date,rows=count,overlap_or_order=bad,gap=gaps,sha256=r['zip_sha256'])

def run(root,ref):
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(ref) as C:
        o=C['t'].astype('int64')-3600;p=C['cut']>C['prior'];y=C['y'].astype(bool)
    data=[read(z,r) for z,r in inputs(root)]
    assert len(data)==12
    good=[(t,v) for t,v,z in data if z['overlap_or_order']==0 and z['gap']==0]
    out={'sources':[x[2] for x in data],'good_days':len(good)}
    if not good:return out
    t=np.concatenate([x[0] for x in good]);v=np.concatenate([x[1] for x in good])
    tx,i,j=np.intersect1d(o,t,return_indices=True);v=v[j];assert len(tx)==len(t)
    v=np.sign(v)
    mask=v[:,0]*v[:,1]<0
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    U=y[i];w2=.5/np.bincount(U.astype(int))[U.astype(int)]
    wrong=p!=y;base=w[~wrong].sum();base2=w2[~wrong[i]].sum()
    out.update(local_n=len(i),mask=int(mask.sum()),local_cut=float(base2),global_cut=float(base),
               upper_global=float(base+w[i][mask&wrong[i]].sum()))
    group=np.unique(tx//86400,return_inverse=True)[1]
    d0=np.stack([np.bincount(group,weights=U==s) for s in (False,True)])
    rng=np.random.default_rng(20261214)
    b=rng.integers(d0.shape[1],size=(1024,d0.shape[1]))
    for k,name in enumerate(('messages','id_span','quantity')):
        new=np.where(mask&(v[:,k]!=0),v[:,k]>0,p[i])
        h=new!=p[i];delta=h*np.where(wrong[i],1,-1)
        s0=np.stack([np.bincount(group,weights=delta*(U==s)) for s in (False,True)])
        boot=.5*(s0[:,b].sum(axis=-1)/d0[:,b].sum(axis=-1)).sum(axis=0)
        out[name]=dict(local=float(base2+w2@delta),global_score=float(base+w[i]@delta),
            repair=int((h&wrong[i]).sum()),harm=int((h&~wrong[i]).sum()),ci=np.quantile(boot,[.025,.975]).tolist())
    return out
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1]),Path(sys.argv[2])),indent=2))
