from pathlib import Path
import csv,gzip,zipfile,io,sys,json,hashlib
from collections import Counter
from decimal import Decimal
from datetime import datetime,timezone
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
PINS={"BTCUSDT-1h-2021-01.zip":"a2fa12bec12d942e58dbc7fb223973bd2173dfccf8e09edc501bda40b3c3638e","BTCUSDT-1h-2021-02.zip":"8cd20f5058dc7585cfa874a3ab0e5fd0096f369c182d8fda80dc16495050e018","BTCUSDT-1h-2021-03.zip":"748783e9715835dd334fbc0cbbff0518962ebbcbe0430acb65f2f506193bad2d","BTCUSDT-1h-2021-04.zip":"e5a33803814e6771c4c85e8f2e28e90e46d40f14ca3180a8c10c305cf07fab74","BTCUSDT-1h-2021-05.zip":"728503d417904afff17b403e66f74c18ed0067d3f8e4215130c8a97180c9fccc","BTCUSDT-1h-2021-06.zip":"9ea9585cf2c938044d2d1b613f451ff9482bd7d2a38da2c9d22cf0c9f00f65ac","BTCUSDT-1h-2021-07.zip":"993a88728e31b4c4e6f3b28442ab251de5ee434fe06865e1b57063a4f91fc8d9","BTCUSDT-1h-2021-08.zip":"5cadb462255761842326a2c4b5fe2a91c8a2135c3ba6dd5f0969877f0722f4be","BTCUSDT-1h-2021-09.zip":"0d344f8ab39d910c148b89fada91256afcb3e8b20eb812ebc158ac8ac527ea07","BTCUSDT-1h-2021-10.zip":"8065fe2ddd9992398b49fb76e83a60e51392e1ecd4b46c438c075d3e5f6e2291","BTCUSDT-1h-2021-11.zip":"64d376e949c3518c3b526cac41322114a2e7287395e9089f0da34e25079c2940","BTCUSDT-1h-2021-12.zip":"b01133a69b22aa7904742a06a892ff3811152377f61e23977051a937afe2fbaa","ETHUSDT-1h-2021-01.zip":"01d6bb8175fb847a256ca1cc14dce06194a86c740d7edc951a5d2835aba9b577","ETHUSDT-1h-2021-02.zip":"f2e871ec862f36045bfa06a05210832d6b772a101a62b18bc7acddf906083b44","ETHUSDT-1h-2021-03.zip":"64d15bc69f1788ccfa775cea47bf2f614a2ccb4eccf66257f512c8cd99d497ad","ETHUSDT-1h-2021-04.zip":"299b928009158743a92860a66c75ba898243ecbdfa8ef9b346c0a7fd553bcbff","ETHUSDT-1h-2021-05.zip":"56707e7dbceacc194a6ecd31ea2b2a75a5c5f428182e63055217188c7e47c89d","ETHUSDT-1h-2021-06.zip":"e5244f5f095543d47d24a617c67292cf5daf95cc403407f5fff2fbd394580512","ETHUSDT-1h-2021-08.zip":"9e390848fe76625e72b8f4eac86d405ed33c79ca9d79d9af14266c54d9d215af","ETHUSDT-1h-2021-09.zip":"c10a61248a5c92280e35beadcfdf33220fdc0561ab1973893a4fe5a3335d3b78","ETHUSDT-1h-2021-10.zip":"332cdaac0de88dd2452c0ed2561f86e99ebba6f89d9db69b35aa9f52acafe805","ETHUSDT-1h-2021-11.zip":"fc8093a34678bd6ce4436c411127a69f245b2d5cfa6208aee67ffda504a70664","ETHUSDT-1h-2021-12.zip":"7cec67435b94112e7d1a8ec45b4d0167735102d12cb8649699aedf5018b09a80","ETHUSDT-1h-2021-07.zip":"7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241"}
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def grid_zips(path,ticker):
    T={};bad=0;prev=0
    for name,h in sorted(PINS.items()):
        if not name.startswith(ticker+"-"):continue
        p=Path(path)/name;verify(p,h);m=int(name[-6:-4]);lo=B(2021,m);hi=B(2021,m+1) if m<12 else B(2022)
        with zipfile.ZipFile(p) as z, io.TextIOWrapper(z.open(name.removesuffix(".zip")+".csv")) as f:
            for r in csv.reader(f):
                t=int(r[0]);assert t%3600000==0 and lo<=t//1000<hi and t>prev;prev=t
                if int(r[6])!=t+3599999:bad+=1;continue
                T[t//1000+3600]=Decimal(r[4])
    return T,bad
def sgn(a,b):return int(a>b)-int(a<b)

class Parser:
    def __init__(self,mode):
        self.mode=mode;self.reset()
    def reset(self):
        self.rule="net";self.last=0;self.total=0;self.run=0;self.prev=0;self.size=0;self.out=None
    def add(self,r,t,h):
        self.total+=r
        self.run=(self.run+1 if r==self.prev else 1) if r else 0
        self.prev=r;self.size+=1
        v=sgn(self.total,0) if self.rule=="net" and abs(self.total)==3 else r if self.rule=="run" and self.run==3 else 0
        if not v and self.size<11:return None
        self.out=(t-self.size*h,t,v,self.rule,sgn(self.total,0) if v else 0)
        if v:
            if self.mode=="dynamic":self.rule="run" if self.last and self.last!=v else "net"
            if self.mode=="alternate":self.rule="run" if self.rule=="net" else "net"
            self.last=v
        self.total=self.run=self.prev=self.size=0
        return self.out
def feats(q,h):
    D,N,A=[Parser(z) for z in ("dynamic","net","alternate")];F={};warm=0
    for t in range(B(2021)+h,B(2022)-h,h):
        if any(k not in q for k in range(t-h,t+1,3600)):
            warm=0
            for z in (D,N,A):z.reset()
            continue
        r=sgn(q[t],q[t-h])
        for z in (D,N,A):z.add(r,t,h)
        warm+=1
        if warm>24:
            assert D.out and N.out and A.out and max(D.out[1],N.out[1],A.out[1])<=t
            F[t]=(D.out[2],N.out[2],A.out[2],D.out[4])
    return F
def main(data,ref):
    h=21600;target_gap=86400;stepblock=7
    verify(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    Q,bad=grid_zips(data,"BTCUSDT");F=feats(Q,h)
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022))
        t,y,prior,p=(g[k][use] for k in ("t","y","prior","additive"))
    assert len(t)==365 and (t%target_gap==0).all()
    vals=np.array([F.get(int(k-target_gap-h),(0,0,0,0)) for k in t]);data=np.isin(t-target_gap-h,list(F))
    M=t>=B(2021,7);A=~M
    y=y.astype(bool);base=p>prior
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    rng=np.random.default_rng(911);n=int(M.sum());b=stepblock
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    ym=y[M];bm=base[M];w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    assert (w0>0).all() and (w1>0).all()
    out=dict(n=n,train_n=int(A.sum()),eligible_train=int(data[A].sum()),eligible_monitor=int(data[M].sum()),baseline=score(ym,bm),arms={},noncanonical=bad,sign_at_fixed_times=int((vals[M,0]!=vals[M,3]).sum()))
    preds={}
    for j,k in enumerate(("dynamic","net","alternate","same_clock_net")):
        x=vals[:,j]
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*x>prior)[A]),abs(a),a))
        q=(p+coeff*x>prior)[M]
        preds[k]=q
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][k]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(x[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    out["decisions_dynamic_vs_fixed"]=int((preds["dynamic"]!=preds["same_clock_net"]).sum())
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
