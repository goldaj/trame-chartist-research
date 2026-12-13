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
    def emit(self,t):
        if self.end is None or self.end<t-H+60:return None
        n,x,r=self.closed
        return (n,(t-self.end)//60,x,r)
def main(inp,base):
    f=Parser();g=Parser();h=Parser(True)
    expect=None;bin0=None;book={}
    for name,digest in D.items():
        p=Path(inp)/name;assert sha(p)==digest
        with gzip.open(p,'rt') as s:
            for r in csv.DictReader(s):
                t=int(datetime.fromisoformat(r['datetime_utc']).timestamp())
                assert year(2020)<=t<year(2022) and t%60==0 and (expect is None or t>=expect)
                cur=t//H*H
                if cur!=bin0:
                    cnt=net=active=0;g.reset();bin0=cur
                if expect is not None and expect!=t:
                    f.reset();g.reset();h.reset()
                expect=t+60
                if float(r['volume'])<=0:x=0
                else:
                    a,b=float(r['open']),float(r['close']);x=int(b>a)-int(b<a)
                cnt+=1;active+=abs(x);net+=x
                for P in (f,g,h):P.push(x,t+60)
                if expect%H==0 and cnt==60:
                    out=[P.emit(expect) for P in (f,g,h)]
                    if all(v is not None for v in out):
                        book[expect]=([active/60,net/60],out)
    assert sha(base)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(base,allow_pickle=False) as g:t,y,p,cut=(g[k] for k in ('t','y','prior','cut'))
    rows=[(i,book[q-2*H]) for i,q in enumerate(t) if year(2020)<=q<year(2022) and q-2*H in book]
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
    out={};pred={}
    Xs={'P':np.column_stack((C,S[:,0])),'R':np.column_stack((C,S[:,1]))}
    for train_read,X in Xs.items():
        sd=X[a].std(axis=0);ok=sd>0;mu=X[a][:,ok].mean(axis=0)
        W=(X[a][:,ok]-mu)/sd[ok]
        beta=np.zeros(W.shape[1]);lam=20*np.eye(len(beta))
        for _ in range(24):
            Q=sig(Z[a]+W@beta)
            beta-=np.linalg.solve((W.T*(Q*(1-Q)))@W+lam,W.T@(Q-Y[a])+20*beta)
        for test_read,Xb in Xs.items():
            U=(Xb[b][:,ok]-mu)/sd[ok]
            shift=U@beta
            B=np.where(shift==0,Y0[b],Z[b]+shift>0)==YY
            pred[train_read+test_read]=B
            out[train_read+test_read]=metric(g0,B)
    assert np.isclose(out['PP']['ba'],53.32302659305907) and np.isclose(out['RR']['ba'],53.380923767676954)
    same=np.all(S[b,0]==S[b,1],axis=1)
    assert all(np.array_equal(pred[i+'P'][same],pred[i+'R'][same]) for i in ('P','R'))
    fact={}
    for train_read in ('P','R'):
        aa=pred[train_read+'R'];bb=pred[train_read+'P']
        fact['read_effect_'+train_read]=dict(changed=int((aa!=bb).sum()),**metric(aa,bb))
    for test_read in ('P','R'):
        aa=pred['R'+test_read];bb=pred['P'+test_read]
        fact['fit_effect_'+test_read]=dict(changed=int((aa!=bb).sum()),**metric(aa,bb))
    print(json.dumps(dict(n_train=int(a.sum()),n_monitor=int(b.sum()),baseline=float(w@g0),reading_token_disagreements=int((~same).sum()),
        arms=out,factor=fact),indent=2))
if __name__=='__main__':main(*sys.argv[1:])
