"""D1-816: typed neutrality pivot in an otherwise interrupted Gray word."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="b778b83e597eaa6713e54ae4a554d2b221365a62"
POP=np.array([i.bit_count() for i in range(16)])

from research.token_grammar.graychord_d1_814 import glyph as gray

BODY=np.array([-1,-1,1,1])
WICK=np.array([-1,1,1,-1])


def glyph(letters,amplitude,step,mode):
    n,w=letters.shape
    out=np.zeros((n,8))
    prev=np.full(n,-1);hold=prev.copy()
    fw=np.zeros(n,int);rev=fw.copy();nf=fw.copy();nr=fw.copy()
    used=np.zeros(n,bool)
    for j in range(w):
        p=letters[:,j]
        letter=(p>=0)&(p<4)
        pivot=p>=4
        keep=pivot&(hold<0)&(prev>=0)
        live=letter&(prev>=0)
        wait=hold>=0
        k=np.maximum(prev,0);r=np.clip(p,0,3)
        axis=hold>=6
        s=np.where(axis,WICK[k],BODY[k])
        u=np.where(axis,WICK[r],BODY[r])
        sign=2*(hold%2)-1
        neighbor=(p-prev)%2==1
        good=wait&live&neighbor&(s==u)
        if mode!="blind":good&=s==(sign if mode=="full" else -sign)
        live &= (~wait)|good
        d=(p-prev)%4
        forward=live&(d==1);backward=live&(d==3);diagonal=live&(d==2)
        fw[forward]|=1<<prev[forward];rev[backward]|=1<<p[backward]
        nf+=forward;nr+=backward
        used|=good
        sense=(fw==15).astype(int)-(rev==15).astype(int)
        hit=(out[:,0]==0)&diagonal&(sense!=0)&used
        z=np.c_[np.ones(n),np.full(n,(j+1)*step/360),sense,(prev-1.5)/1.5,(p-1.5)/1.5,
                (nf-nr)/np.maximum(1,nf+nr),np.where(sense>0,POP[rev],np.where(sense<0,POP[fw],0))/4,
                amplitude[:,j]]
        out[hit]=z[hit]
        reset=(~live&~keep)|diagonal
        used[reset]=False;fw[reset]=rev[reset]=nf[reset]=nr[reset]=0
        prev=np.where(keep,prev,np.where(letter,p,-1))
        hold=np.where(keep,p,-1)
    return out


def check():
    x=np.array([[0,1,7,2,3,0,2]])
    evaluate=lambda w,m="full":glyph(w,np.ones(w.shape),1,m)
    z=evaluate(x)
    assert z[0,1]==7/360 and z[0,2]==1
    assert not evaluate(x[:,:-1]).any()
    assert not evaluate(x,"opposed").any()
    np.testing.assert_array_equal(z,evaluate(np.c_[x,[-1]]))
    assert not evaluate(np.insert(x,2,7,axis=1)).any()
    x[0,2]=-1
    assert not evaluate(x).any()
    x[0,2]=6
    assert not evaluate(x).any() and evaluate(x,"blind").any() and evaluate(x,"opposed").any()


def fields(x,step):
    q=x.reshape(len(x),6,60//step,step,5)
    o=q[:,:,:,0,0];c=q[:,:,:,-1,3]
    h=q[:,:,:,:,1].max(3);l=q[:,:,:,:,2].min(3)
    v=q[:,:,:,:,4].sum(3)
    a=np.sign(c-o);b=np.sign(np.minimum(o,c)-l-(h-np.maximum(o,c)))
    good=(v>0)&(h>l)
    code=np.where(a<0,np.where(b<0,0,1),np.where(b>0,2,3))
    code=np.where(b==0,np.where(a==0,-1,4+(a>0)), np.where(a==0,6+(b>0),code))
    amp=np.divide(abs(c-o),h-l,out=np.zeros_like(c),where=h>l)
    w=60//step
    return np.where(good,code,-1).reshape(-1,w).astype(int),amp.reshape(-1,w)


def forms(ts,x,end):
    hits={k:np.zeros((len(end),8)) for k in ("full","coarse","blind","opposed","strict")}
    valid=np.zeros(len(end),bool)
    for a in range(0,len(end),96):
        s=slice(a,a+96)
        expected=end[s,None]-60*np.arange(359,-1,-1)
        ix=np.minimum(np.searchsorted(ts,expected),len(ts)-1)
        x0=x[ix]
        valid[s]=(ts[ix]==expected).all(1)&np.isfinite(x0).all((1,2))
        letters,amp=fields(x0,1)
        u={m:glyph(letters,amp,1,m) for m in ("full","blind","opposed")}
        u["strict"]=gray(np.where(letters<4,letters,-1),amp,1)["full"]
        u["coarse"]=glyph(*fields(x0,5),5,"full")
        for k,r in u.items():
            z=r.reshape(len(x0),6,8);flag=z[:,:,0]>0
            j=flag.argmax(1); f=z[np.arange(len(z)),j]
            f[:,1]+=j/6
            f[~flag.any(1)]=0
            hits[k][s]=f
    return hits,valid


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
    a,v=forms(mt,mx,end)
    good=oo&v
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    train_emissions={}
    mat=a
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(360*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy();train_emissions[k]=int(eligible.sum())
            if eligible.sum()>=40 and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    primary=adj&(mat["full"][ii,0]>0);overlap=primary&(mat["coarse"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,train_emissions=train_emissions,mean_close_minutes=age,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
