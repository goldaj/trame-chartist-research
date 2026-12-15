import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='6b58042471cc480a34afcf522a3e74e0320c85a749d9ef480e2899ba1ad33c17'
s=raw.decode()
s=s.replace("exec(compile(s,str(src),'exec'))", """
target="exec(compile(a,str(src),'exec'))"
R="exec(compile(a.split(\\"out={'n_train'\\",1)[0],str(src),'exec'))"
assert target in s
s=s.replace(target,R)
exec(compile(s,str(src),'exec'))
""")
exec(compile(s,str(src),'exec'))
O={}
for yr in (2020,2021):
    m=years==yr;p0=p[m];Y=y[m];origin=o[m];W=np.where(Y,.5/sum(Y),.5/sum(~Y))
    A={k:(z[m]>p0)==Y for k,z in arms.items()}
    for k,z in arms.items():assert np.array_equal(z[~ok],base[~ok])
    d=A['weekly'].astype(int)-A['raw'].astype(int);weekend=(origin//86400+3)%7>=5
    sem=origin.astype('datetime64[s]').astype('datetime64[M]').astype(int)%12<6
    U={n:{'n':int(sum(z)),'weekly_gain_pp_contribution':float(100*(W[z]@d[z])),
        'fixes':int(sum(z&(d==1))),'harms':int(sum(z&(d==-1))),
        'ba':{k:float((v[Y&z].mean()+v[~Y&z].mean())/2) for k,v in A.items()}} for n,z in [('weekday_S1',~weekend&sem),('weekend_S1',weekend&sem),('weekday_S2',~weekend&~sem),('weekend_S2',weekend&~sem)]}
    _,g=np.unique((origin+3*86400)//(7*86400),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
    G=[]
    for q in range(12):
        z=origin.astype('datetime64[s]').astype('datetime64[M]').astype(int)%12==q
        G.append(float((d[Y&z].mean()+d[~Y&z].mean())/2))
    O[yr]=dict(n=len(Y),delta_pp=float(100*W@d),weeks=len(den),ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist(),
        months_positive=int(sum(v>0 for v in G)),months_worse=int(sum(v<0 for v in G)),parts=U)
print(json.dumps(O,indent=2))
