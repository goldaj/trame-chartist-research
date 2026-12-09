"""D1-780: causal boundaries from conflicting frozen Markov dictionaries."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="d9bd13bc1457150791835e5d2e255dd85d3e8a23"
def table(w):
    a=w[:,:-1].ravel();b=w[:,1:].ravel()
    c=w[:,:-2].ravel();d=w[:,1:-1].ravel();e=w[:,2:].ravel()
    n=np.bincount(a*3+b,minlength=9).reshape(3,3)
    m=np.bincount(c*9+d*3+e,minlength=27).reshape(3,3,3)
    return n,m

def head(x):
    p=x+1.
    p/=p.sum(-1,keepdims=True)
    s=np.sort(p,axis=-1)
    return p,p.argmax(-1),(s[:,:,-1]-s[:,:,-2])>=.05

def encode(w,fit_tables,mode):
    n,m=fit_tables
    a=w[:,:-1];b=w[:,1:]
    pp,j0,c0=head(n[b]);qq,j1,c1=head(m[a,b])
    population0=n[b].sum(-1);population1=m[a,b].sum(-1)
    hit=(j0!=j1)&c0&c1&(population0>=30)&(population1>=30)
    if mode=="fixed":
        hit[:]=False;hit[:,w.shape[1]//2-2]=True
    rows=np.arange(len(w))
    cut=hit.argmax(1);good=hit.any(1)
    t=cut+1
    zz=np.array([0,1,-1])
    z=np.c_[good,(t+1)/w.shape[1],(qq-pp)[rows,cut,1],
            (qq-pp)[rows,cut,2],zz[j0[rows,cut]],zz[j1[rows,cut]]]
    if mode=="clock":z[:,2:]=0
    z[~good]=0
    nxt=np.minimum(t+1,w.shape[1]-1)
    return z,good&(nxt>t), (j0[rows,cut]==w[rows,nxt]),(j1[rows,cut]==w[rows,nxt])

def check():
    n=np.ones((3,3),int);n[1]=[0,90,0]
    m=np.ones((3,3,3),int);m[0,1]=[0,0,90]
    w=np.array([[0,1,2,1,2,1]])
    z=encode(w,(n,m),"full")
    assert z[0][0,0]==1 and z[0][0,4]==1 and z[0][0,5]==-1
    np.testing.assert_array_equal(z[0],encode(np.array([[0,1,0,0,0,0]]),(n,m),"full")[0])
    assert not encode(w,(n,n.repeat(3,axis=0).reshape(3,3,3)*0),"full")[0].any()

def forms(ts,x,end,s):
    expected=end[:,None]-60*np.arange(119,-1,-1)
    ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
    y=x[ix].reshape(-1,120//s,s,5)
    z=np.sign(np.round(np.log(y[:,:,-1,3]/y[:,:,0,0]),12))
    w=np.where(z<0,2,z).astype(int)
    return w,(ts[ix]==expected).all(1)&np.isfinite(y).all((1,2,3))

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    m,g=forms(mt,mx,end,1);m5,g5=forms(mt,mx,end,5)
    common=oo&g&g5
    b14,b15,b17=map(stamp,("2014-01-01","2015-01-01","2017-01-01"))
    dictionary=(ts<b15)&common; shorter=dictionary&(ts>=b14)
    decode=(ts>=b15)&(ts<b17-20*tr.DAY)&common
    assert (dictionary&decode).sum()==0
    adj=common[ii];pp={"base":q.copy()};counts={};words={}
    tabs=table(m[dictionary]);tab_short=table(m[shorter]);tab5=table(m5[dictionary])
    for key,w,training,mode in (("cross",m,tabs,"full"),("short_dict",m,tab_short,"full"),
                                ("clock",m,tabs,"clock"),("fixed",m,tabs,"fixed"),("coarse",m5,tab5,"full")):
        x,with_next,c1,c2=encode(w,training,mode)
        opens=x[:,0]>0
        c=adj&opens[ii];tr0=decode&opens
        s=adj&with_next[ii]
        n=int(s.sum())
        words[key]=dict(n=n,correct_order1=int((s&c1[ii]).sum()),correct_order2=int((s&c2[ii]).sum()))
        counts[key]=dict(train=int(tr0.sum()),monitor=int(c.sum()))
        pp[key]=q.copy()
        if tr0.any() and c.any():pp[key][c]=np.clip(q[c]+.5*fit(x,yy,tr0,ii[c]),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,dict_long_days=int(dictionary.sum()),dict_short_days=int(shorter.sum()),n_decoder=int(decode.sum()),
      coverage=int(adj.sum()),counts=counts,next_word=words,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
