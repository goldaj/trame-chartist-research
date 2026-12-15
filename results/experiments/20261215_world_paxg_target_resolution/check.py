import sys,json,hashlib
from pathlib import Path
src=Path(sys.argv.pop(4)).read_bytes()
assert hashlib.sha256(src).hexdigest()=='0eafb070c90cbae6f485a88e9c0b903a7103ca74d646cce7342d2d83f95363d6'
exec(compile(src.decode().split('out=dict(n_train',1)[0],"paxg/pinned","exec"))
out={}
r=np.array([np.log(P[u+H][0]/P[u][0])*1e4 for u in t])
assert np.array_equal(r>0,y)
for a,b in [(1609459200,1625097600),(1625097600,1640995200)]:
    sel=(t>=a)&(t<b);Y=y[sel];z=r[sel];W=np.where(Y,.5/sum(Y),.5/sum(~Y))
    B=(arms['paxg'][sel]>.5)==Y
    Z=(np.abs(z)==0,(np.abs(z)>0)&(np.abs(z)<=1),(np.abs(z)>1)&(np.abs(z)<=5),np.abs(z)>5)
    assert np.all(np.sum(Z,axis=0)==1)
    Q={}
    for k in ('plus_usdc','plus_btc','relation','lag'):
        q=(arms[k][sel]>.5)==Y;diff=q.astype(int)-B.astype(int)
        v=[dict(n=int(g.sum()),up=int(sum(g&Y)),changed=int(sum(g&(diff!=0))),fix=int(sum(g&(diff>0))),harm=int(sum(g&(diff<0))),delta_ba_pp=float(100*np.dot(W[g],diff[g]))) for g in Z]
        assert abs(sum(i['delta_ba_pp'] for i in v)-100*np.dot(W,diff))<1e-10
        Q[k]=dict(delta_ba_pp=float(100*np.dot(W,diff)),buckets=v)
    out[a]=dict(n=int(sum(sel)),base_ba=float(W[B].sum()),groups=Q)
print(json.dumps(out,indent=2))
