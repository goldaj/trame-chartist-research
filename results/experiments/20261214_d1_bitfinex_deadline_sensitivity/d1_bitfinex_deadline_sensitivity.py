from h1_bitfinex_first_passage_pilot import gate,passage
from datetime import datetime,timezone
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import numpy as np,json,sys
def vote(xs):
    return int(xs.count(1)>=3)-int(xs.count(-1)>=3)
def run(archive,ref):
    C,G=gate(archive);assert G['admitted']
    assert sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    D=defaultdict(dict)
    for k,(t,P) in C.items():D[k[:8]][int(k[-2:])]=passage(P,(t-300)*1000)+passage(P,(t-600)*1000)
    with np.load(ref,allow_pickle=False) as g:
        t=g['t'];assert t.max()<1640995200 and np.all(t%86400==0) and np.all(np.diff(t)>0)
        y0=g['y'].astype(bool);cut=g['additive']>g['prior']
    R=[]
    for d,H in sorted(D.items()):
        if set(H)!={1,7,13,19}:continue
        origin=int(datetime.strptime(d,'%Y%m%d').replace(tzinfo=timezone.utc).timestamp())+86400
        assert origin%86400==0
        j=np.searchsorted(t,origin+86400)
        if j==len(t) or t[j]!=origin+86400:continue
        a,b,c,e=zip(*H.values())
        R.append((int(d[:4]),origin,j,*(vote(list(z)) for z in (a,b,c,e))))
    A=np.asarray(R,dtype='int64');P=A[A[:,0]>=2020];assert len(P)==43
    Y=y0[P[:,2]];q0=cut[P[:,2]]
    _,b=np.unique((P[:,1]+3*86400)//604800,return_inverse=True)
    K=b.max()+1;i=np.random.default_rng(20261214).integers(K,size=(4096,K));w=lambda v:np.bincount(b,weights=v,minlength=K)[i].sum(axis=1)
    assert np.all(w(Y)>0) and np.all(w(~Y)>0)
    def score(p,q):
        d=(p==Y).astype(int)-(q==Y).astype(int)
        return dict(ba=float((p[Y].mean()+(~p[~Y]).mean())/2),repair=int((d==1).sum()),harm=int((d==-1).sum()),ci95=np.quantile(.5*(w(d*Y)/w(Y)+w(d*~Y)/w(~Y)),[.025,.975]).tolist())
    output=dict(n=len(P),TWIN=score(q0,q0)['ba'],arms={})
    for k,early,late in (('first',3,5),('terminal',4,6)):
        a,b0=P[:,early],P[:,late];common=(a!=0)&(b0!=0)
        res={}
        for tag,M in (('native',np.ones(len(P),bool)),('common',common)):
            x=np.where(M&(a!=0),a>0,q0);z=np.where(M&(b0!=0),b0>0,q0)
            res[tag]=dict(five=score(x,q0),ten=score(z,q0),ten_vs_five=score(z,x))
        output['arms'][k]=dict(emit_five=int(np.count_nonzero(a)),emit_ten=int(np.count_nonzero(b0)),shared=int(common.sum()),opposite=int((a*b0<0).sum()),scores=res)
    return output
if __name__=='__main__':print(json.dumps(run(*map(Path,sys.argv[1:])),indent=2))
