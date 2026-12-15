import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='309cf71c21d0f95af236755b03e1ffc8488121878efcb75fc5f90124e006d22d'
s=raw.decode()
s=s.replace("cells=[np.flatnonzero((cal==q)&(B==b)) for q in np.unique(cal) for b in (False,True)]", """
    margin=np.digitize(np.abs(V['base'][m]-p),[.001,.0025,.005,.01,.02])
    cells=[np.flatnonzero((cal==q)&(B==b)&(margin==k)) for q in np.unique(cal) for b in (False,True) for k in range(6)]
""".strip())
s=s.replace('null=[];ns=[]','null=[];ns=[];direct=[];mobile=int(sum(D[z].sum() for z in cells if D[z].any() and not D[z].all()))').replace('ns.append(int(sum(cand&~ctrl)))','ns.append(int(sum(cand&~ctrl)));direct.append(float(w@((B^cand)==y)))')
s=s.replace('actual_flip=int(sum(D))','actual_flip=int(sum(D)),mobile=mobile,direct_controls=(100*np.quantile(direct,[0,.025,.5,.975,1])).tolist()')
assert 'margin==k' in s and 'direct.append' in s
exec(compile(s,str(src),'exec'))
