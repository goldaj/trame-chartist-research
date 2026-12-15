from pathlib import Path
import sys
# Import the unchanged paired D1 experiment's readers but do not run its score loop.
text=Path(sys.argv[3]).read_text()
assert '\nv=years()' in text
exec(compile(text.split('\nv=years()',1)[0],sys.argv[3],'exec'))
v=years()
p=Path(sys.argv[2])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(p);t=j['t'];o=t-D
assert np.all(o%D==0) and max(t)<1640995200
rng=np.random.default_rng(20261215)
out={}
for yr in (2020,2021):
    a=stamp(datetime(yr,1,1,tzinfo=timezone.utc)); z=stamp(datetime(yr+1,1,1,tzinfo=timezone.utc))
    m=(o>=a)&(o<z);oo=o[m]; y=j['y'][m].astype(bool)
    p=j['prior'][m];q=j['additive'][m]; pred=q>p; wt=np.where(y,.5/sum(y),.5/sum(~y))
    err=pred!=y; base=100*(wt@~err)
    fg=[jet(v,int(x)) for x in oo]
    elig=np.array([v is not None for v in fg])&(p!=q)
    clash=np.array([v is not None and v[0]*v[1]==-1 for v in fg])&elig
    mass=100*(wt*err); gain=float(mass@clash)
    ms=oo.astype('datetime64[s]').astype('datetime64[M]')
    null=np.zeros(2000)
    for k in np.unique(ms):
        for d in (True,False):
            i=np.flatnonzero((ms==k)&(pred==d)&elig)
            n=int(sum(clash[i]))
            if n==0:continue
            if len(i)==n:null+=sum(mass[i]);continue
            idx=np.argpartition(rng.random((len(null),len(i))),n-1,axis=1)[:,:n]
            null+=mass[i[idx]].sum(1)
    out[yr]=dict(n=len(y),eligible=int(sum(elig)),activation=int(sum(clash)),errors=int(sum(clash&err)),
                  base=base,perfect_oracle=base+gain,null_q=(base+np.quantile(null,[.05,.5,.95])).tolist(),
                  p_null_ge=float(np.mean(null>=gain-1e-10)),fraction_needed=(60-base)/gain)
print(json.dumps(out,indent=2))
