"""COIN-MASSE in matched BTC/USDT and BTC/PAXG bodies."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import sys,json
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
from research.trame_parallel.world_gold_barrier_bounds import load,btc_tape
from research.trame_parallel.valid_hidden_mass import cut
from research.token_grammar.hiddenmass_h1_1006 import check
W=7
def letters(r):
    return np.where(r==0,4,(r<0).astype(int)*2+(np.abs(r)>=.003))
def coords(w,n):
    i=np.arange(len(w));k=np.maximum(n-1,0);d=np.maximum(n,1)
    a=np.array([1,2,-1,-2,0])[w];up=(a>0);strong=(np.abs(a)==2)
    return np.c_[n/W,a.cumsum(1)[i,k]/(2*d),strong.cumsum(1)[i,k]/d,up.cumsum(1)[i,k]/d]*(n>0)[:,None]
def make(a,b,lag):
    w=[letters(a),letters(a-b),letters(a-lag),letters(b)]
    cutn=lambda q:np.array([cut(tuple(row))[0] for row in q])
    n=[cutn(q) for q in w[:3]]
    data={}
    for k,j,l in [('usd',0,0),('ratio',1,1),('lag',2,2),('separate',3,0),('duration',1,1)]:
        q=w[j];v=coords(q,n[l])
        if k=='duration':v[:,1:]=0
        data[k]=np.c_[np.ones(len(q)),*[np.mean(q==i,axis=1) for i in range(5)],v]
    return data,n
def run(out):
    check();assert letters(np.array([.003,-.003,.001,-.001,0])).tolist()==[1,3,0,2,4]
    b,bp,_=btc_tape(Path('crossvenue02'));g,gp,*_=load(Path('gold803/source'))
    dt,base=tr.hourly(Path('.'),54);tt,yy,p0,q0=(dt[k] for k in ('t','y','prior','cut'))
    rows=[];keep=[]
    for i,t in enumerate(tt):
        h=[int(t)-(3+j)*tr.H1 for j in range(6,-1,-1)]
        if all(j in b and j in g and j-24*tr.H1 in g for j in h):
            keep.append(i)
            rows.append([[np.log(z[j][3]/z[j][0]) for j in zt] for z,zt in ((b,h),(g,h),(g,[j-24*tr.H1 for j in h]))])
    time=tt[keep];ys=yy[keep];prior=p0[keep];q=q0[keep]
    a,b0,g0=np.array(rows).transpose(1,0,2);data,n=make(a,b0,g0)
    split=int(np.datetime64('2021-01-01','s').astype(int))
    train=time<split-24*tr.H1;ii=np.flatnonzero(time>=split);assert len(ii)>1000 and time.max()<tr.END
    pp={'base':q[ii].copy()};support={}
    for k,z in data.items():
        active=z[:,-4]>0;ss=train&active;j=ii[active[ii]]
        pp[k]=q[ii].copy();support[k]=dict(train=int(ss.sum()),monitor=len(j))
        if ss.sum()>=40 and len(j):pp[k][active[ii]]=np.clip(q[j]+.5*fit(z,ys,ss,j),0,1)
    pp['cross']=pp.pop('ratio')
    z=summary(time[ii],ys[ii],prior[ii],pp)
    m=dict(coverage=len(ii),train=int(train.sum()),support=support,different_from_usd=int((n[0][ii]!=n[1][ii]).sum()),pooled=z,btc_pins=bp,paxg_pins=gp,reference=base)
    out.mkdir(parents=True,exist_ok=True)
    (out/'metrics.json').write_text(json.dumps(m,indent=2,sort_keys=True)+'\n')
    np.savez_compressed(out/'private_predictions.npz',t=time[ii],y=ys[ii],prior=prior[ii],**pp)
if __name__=='__main__':run(Path(sys.argv[1]))
