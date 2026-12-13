import csv,gzip,hashlib,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
H=3600
D={
'BTCUSD_bitstamp_1min_2020.csv.gz':'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
'BTCUSD_bitstamp_1min_2021.csv.gz':'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def year(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class Parser:
    def __init__(self,fixed=False):self.fixed=fixed;self.reset()
    def reset(self):self.rule=1;self.n=0;self.last=0;self.end=None;self.closed=None
    def push(self,x,t):
        if not x:return
        pair=self.n and ((self.last==x)==(self.rule==1))
        self.n+=1;self.last=x
        if pair or self.n==5:
            self.closed=(self.n,x,self.rule);self.end=t
            self.n=0
            if not self.fixed:self.rule=x
def representation(Z):
    n=len(Z)
    assert n>=2
    return (n/1440,sum(x[0] for x in Z)/n,sum(x[1] for x in Z)/n,
        sum(x[2]==-1 for x in Z)/n,sum(x[2]!=y[2] for x,y in zip(Z,Z[1:]))/(n-1))
def fixed_read(a):
    p=Parser(True)
    rows=[]
    for i,x in enumerate(a,1):
        p.push(x,i)
        if p.end==i:rows.append(p.closed)
    return representation(rows)
def main(inp,base):
    h=Parser(True)
    expect=None;bin0=None;book={};train_close={}
    for name,digest in D.items():
        p=Path(inp)/name;assert sha(p)==digest
        with gzip.open(p,'rt') as s:
            for r in csv.DictReader(s):
                t=int(datetime.fromisoformat(r['datetime_utc']).timestamp())
                assert year(2020)<=t<year(2022) and t%60==0 and (expect is None or t>=expect)
                cur=t//(24*H)*(24*H)
                if cur!=bin0:
                    cnt=net=active=0;bin0=cur;L=[];raw=[]
                if expect is not None and expect!=t:
                    h.reset()
                expect=t+60
                if float(r['volume'])<=0:x=0
                else:
                    a,b=float(r['open']),float(r['close']);x=int(b>a)-int(b<a)
                cnt+=1;active+=abs(x);net+=x
                raw.append(x);h.push(x,expect)
                if h.end==expect:L.append(h.closed)
                if expect%(24*H)==0 and cnt==1440 and expect<year(2021):train_close[expect]=float(r['close'])
                if expect%(24*H)==0 and cnt==1440 and min(len(L),active//5)>=2:
                    assert len(raw)==1440
                    rr=raw[720:]+raw[:720];rr2=raw[::-1]
                    assert sorted(rr)==sorted(raw)==sorted(rr2)
                    book[expect]=([active/1440,net/1440],[representation(L),fixed_read(raw),fixed_read(rr),fixed_read(rr2)])
    assert sha(base)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(base,allow_pickle=False) as g:t,y,p,cut=(g[k] for k in ('t','y','prior','additive'))
    assert np.array_equal(t,np.arange(year(2017),year(2022),24*H))
    rows=[(i,book[q-48*H]) for i,q in enumerate(t) if year(2020)<=q<year(2022) and q-48*H in book]
    k=np.array([i for i,_ in rows]);C=np.array([r[0] for _,r in rows]);S=np.array([r[1] for _,r in rows])
    T,Y,P,F=t[k],y[k].astype(bool),p[k],cut[k];Y0=F>P;G=Y0==Y
    Z=np.clip(np.log(F/(1-F))-np.log(P/(1-P)),-20,20)
    test=T>=year(2021);a,b=(~test),test;YY=Y[b];g0=G[b]
    w=50/np.bincount(YY,minlength=2)[YY.astype(int)]
    _,M=np.unique(T[b].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    rng=np.random.default_rng(17);sample=rng.integers(0,M.max()+1,size=(999,M.max()+1))
    def sig(z):return 1/(1+np.exp(-z))
    def metric(A,G):
        repair=~A&G;harm=A&~G
        V=np.column_stack(((repair&~YY),(harm&~YY),(repair&YY),(harm&YY),~YY,YY))
        C=np.stack([np.bincount(M,weights=c,minlength=M.max()+1) for c in V.T],axis=1)
        v=C[sample].sum(axis=1)
        ci=50*((v[:,0]-v[:,1])/v[:,4]+(v[:,2]-v[:,3])/v[:,5])
        return dict(ba=float(w@G),delta_pp=float(w@(repair.astype(int)-harm)),repair_harm=V[:,:4].sum(axis=0).tolist(),ci95=np.quantile(ci,[.025,.975]).tolist())
    n_train=int(a.sum());n_monitor=int(b.sum())
    assert (n_train,n_monitor)==(363,365)
    returns=np.log(np.array([train_close[t]/train_close[t-24*H] for t in T[a]]))
    mismatch=int(np.count_nonzero((returns>0)!=Y[a]))
    if mismatch:
        print(json.dumps(dict(stage="blocked_label_identity",n_train=n_train,n_monitor=n_monitor,label_mismatches=mismatch),indent=2))
        return
    amp=np.abs(returns);amp_hi=amp>=np.median(amp)
    rng=np.random.default_rng(17);P=np.ones(n_train)+amp_hi;PW=P.copy()
    for c in (False,True):
        k=Y[a]==c;PW[k]=rng.permutation(P[k])
    X=np.column_stack((C,S[:,1]));sd=X[a].std(axis=0);ok=sd>0
    U=(X[:,ok]-X[a][:,ok].mean(axis=0))/sd[ok]
    W=U[a];lam=20*np.eye(len(sd[ok]));out={};pred={}
    for name,p in [('uniform',np.ones(n_train)),('amplitude',P),('permuted',PW)]:
        p=p/p.mean()
        beta=np.zeros(U.shape[1])
        for _ in range(24):
            Q=sig(Z[a]+W@beta)
            beta-=np.linalg.solve((W.T*(p*Q*(1-Q)))@W+lam,W.T@(p*(Q-Y[a]))+20*beta)
        shift=U[b]@beta
        B=np.where(shift==0,Y0[b],Z[b]+shift>0)==YY
        out[name]=metric(g0,B);pred[name]=B
    assert abs(out['uniform']['ba']-56.659)<0.001
    print(json.dumps(dict(stage="evaluated",n_train=n_train,n_monitor=n_monitor,label_mismatches=mismatch,n_over_median=int(amp_hi.sum()),twin_ba=float(w@g0),arms=out,amp_vs_uniform=metric(pred['uniform'],pred['amplitude']),amp_vs_permute=metric(pred['permuted'],pred['amplitude'])),indent=2))
if __name__=='__main__':main(*sys.argv[1:])
