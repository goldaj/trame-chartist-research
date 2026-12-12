from datetime import datetime, timezone
from pathlib import Path
import hashlib, json
import numpy as np
import pandas as pd

YEARS=range(2017,2022)
H=3600
D=86400
CUT_SHA='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
def stamp(y,m=1):return int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def minutes(folder,t):
    want=np.arange(stamp(2017),stamp(2022),60)
    p=np.full(len(want),np.nan)
    src={}
    for y in YEARS:
        fn=Path(folder)/f'BTCUSD_bitstamp_1min_{y}.csv.gz'
        src[fn.name]=sha(fn)
        a=pd.read_csv(fn,usecols=['datetime_utc','close'])
        tt=pd.to_datetime(a.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
        assert np.all((tt>=stamp(y)) & (tt<stamp(y+1)) & (tt%60==0))
        assert np.all(np.diff(tt)>0) and np.all(a.close>0) and np.all(np.isfinite(a.close))
        z=(tt-stamp(2017))//60+1
        g=z<len(p)
        p[z[g]]=a.close.to_numpy()[g]
    i=(t-H-stamp(2017))//60
    ix=i[:,None]-np.arange(60,-1,-1)
    ok=(ix[:,0]>=0)&(ix[:,-1]<len(p))
    q=p[np.clip(ix,0,len(p)-1)]
    ok &= np.isfinite(q).all(axis=1)
    x=np.zeros((len(t),12),int)
    x[ok]=np.trunc(np.diff(np.log(q[ok,::5]),axis=1)*2000).astype(int)
    return x,ok,src

def features(x,dual):
    n=len(x)
    u,d,ct,signed,length=[np.zeros(n,int) for _ in range(5)]
    last=np.full(n,-1)
    all_ct=[]
    for j in range(12):
        ru=np.maximum(x[:,j],0);rd=np.maximum(-x[:,j],0)
        if dual:
            f=((ru>0)&(d>=2)&(u+ru>=2))|((rd>0)&(u>=2)&(d+rd>=2))
            used_u=np.where(f,np.minimum(ru,np.maximum(2-u,0)),0)
            used_d=np.where(f,np.minimum(rd,np.maximum(2-d,0)),0)
            signed[f]=(u+used_u-d-used_d)[f]; length[f]=(u+used_u+d+used_d)[f]
            u=np.where(f,ru-used_u,u+ru); d=np.where(f,rd-used_d,d+rd)
            ct+=f
        else:
            a=u+d
            total=a+ru+rd; nclosed=total//4; f=nclosed>0
            s=np.sign(x[:,j])
            signed[f]=np.where(nclosed==1,u-d+s*(4-a),4*s)[f];length[f]=4
            r=total%4
            u=np.where(f,np.where(s>0,r,0),u+ru)
            d=np.where(f,np.where(s<0,r,0),d+rd)
            ct+=nclosed
        last[f]=j
        all_ct.append(ct.copy())
    return np.c_[ct,11-last,signed,length,u+d,u-d],np.array(all_ct).T
def predict(y,q,t,x,ok):
    p=q.copy()
    for year in range(2018,2022):
        te=(t>=stamp(year))&(t<stamp(year+1))&ok
        tr=(t<stamp(year)-20*D)&ok
        if not tr.any():continue
        mu=x[tr].mean(0);sd=x[tr].std(0);sd[sd==0]=1
        a=np.c_[np.ones(tr.sum()),(x[tr]-mu)/sd]; b=np.c_[np.ones(te.sum()),(x[te]-mu)/sd]
        pen=np.diag([0]+[100]*x.shape[1])
        w=np.linalg.solve(a.T@a+pen,a.T@(y[tr]-q[tr]))
        p[te]=np.clip(q[te]+b@w,0,1)
    return p
def ba(y,hit):return float((hit[y].mean()+hit[~y].mean())*50)
def interval(y,delta,mon):
    cells=np.array([[(y[m==mon]).sum(),(~y[m==mon]).sum(),
                    delta[(m==mon)&y].sum(),delta[(m==mon)&~y].sum()]
                    for m in np.unique(mon)])
    rng=np.random.default_rng(20261212)
    take=cells[rng.integers(len(cells),size=(2000,len(cells)))].sum(1)
    return list(np.quantile(50*(take[:,2]/take[:,0]+take[:,3]/take[:,1]),[.025,.975]))
def main():
    p='exotic54/private_predictions.npz'; assert sha(p)==CUT_SHA
    z=np.load(p)
    t,y,q,prior=[z[k] for k in ('t','y','cut','prior')]
    assert np.all(t<stamp(2022)) and np.all(np.diff(t)>0)
    x,ok,src=minutes('input',t)
    a,ca=features(x,True);b,cb=features(x,False);c,_=features(x[:,::-1],True)
    base=np.c_[np.abs(x).sum(1),x.sum(1),12-np.max(np.where(x!=0,np.arange(1,13),0),axis=1)]
    ps={'CUT':q,'context':predict(y,q,t,base,ok),
        'variation':predict(y,q,t,np.c_[base,b],ok),'opposition':predict(y,q,t,np.c_[base,a],ok),
        'reversed':predict(y,q,t,np.c_[base,c],ok)}
    m=t>=stamp(2018);t,y,prior=t[m],y[m],prior[m]
    mon=t.astype('datetime64[s]').astype('datetime64[M]')
    hits={k:(p[m]>=prior)==y for k,p in ps.items()}
    tab={}
    for key,p in ps.items():
        h=hits[key];d=h.astype(int)-hits['CUT']
        tab[key]={'BA':ba(y,h),'brier':float(np.mean((p[m]-y)**2)),
                  'wins_losses':[int((d==1).sum()),int((d==-1).sum())],
                  'CI_vs_CUT':interval(y,d,mon),
                  'annual_BA':[ba(y[z],h[z]) for Y in range(2018,2022) if (z:=(t>=stamp(Y))&(t<stamp(Y+1))).any()]}
        if key=='opposition':
            tab[key]['CI_vs_context']=interval(y,h.astype(int)-hits['context'],mon)
    g=m&ok
    print(json.dumps({'source_sha256':src,'n':int(m.sum()),'covered':int(g.sum()),
                      'no_dual_close':int((a[g,0]==0).sum()),
                      'cum_count_MAE_per_5m':float(np.abs(ca[g]-cb[g]).mean()),'scores':tab},indent=2))
if __name__=='__main__':main()
