"""H1-885: compare equal-sized samples from two older TRAIN eras."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import affineseam_h1_884 as af, runresilience_h1_879 as rr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="80f5cd72b203cac7a8a30d21a4e73944e642b07e"

def pairing(keys,old,new):
    rng=np.random.default_rng(20261209)
    n=len(keys);r=rng.permutation(n)
    keys=keys[r];oo=old[r];nn=new[r]
    a=[];b=[];m=[];hist=[]
    for k in sorted(set(keys[oo|nn])):
        i=r[(keys==k)&oo];j=r[(keys==k)&nn];c=min(len(i),len(j))
        hist.append([int(k),len(i),len(j),c])
        if not c:continue
        i=i[:c];j=j[:c]
        a.extend(i);b.extend(j);m.extend(np.where((np.arange(c)+k)%2==0,i,j))
    a,b,m=(np.sort(np.array(x,dtype=int)) for x in (a,b,m))
    assert len(set(m))==len(a)==len(b) and not np.intersect1d(a,b).size
    np.testing.assert_array_equal(hist_arr(a,keys,r),hist_arr(b,keys,r))
    np.testing.assert_array_equal(hist_arr(a,keys,r),hist_arr(m,keys,r))
    return dict(old=a,new=b,mix=m,union=np.sort(np.r_[a,b])),hist

def hist_arr(idx,keys,r):
    return np.bincount(keys[np.argsort(r)][idx],minlength=144)

def frames(t,x,end):
    n=len(end); mat={k:np.zeros((n,5)) for k in ("affine","robust")}
    ok=np.zeros(n,bool);active=np.zeros(n)
    for a in range(0,n,750):
        s=slice(a,a+750); times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1); z=x[ix]
        ok[s]=(t[ix]==times).all(1); active[s]=(z[:,:,4]>0).mean(1)
        c,d,_=af.fields(z,1);mat["affine"][s]=af.glyph(c,d,1,"typed")
        c,d=rr.fields(z,1);mat["robust"][s]=rr.glyph(c,d,1,"full")
    return mat,ok,active

def run(out):
    af.check();rr.check()
    keys=np.repeat(np.arange(3),4);mask=np.tile([1,1,1,0],3).astype(bool)
    test,h=pairing(keys,mask,~mask)
    assert len(test["mix"])==3 and len(test["union"])==6 and len(h)==3
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    mid=stamp("2015-01-01");embargo=stamp("2017-01-01")-20*tr.H1
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete,active=frames(mt,mx,end);ok=oo&complete
    results={};archive={}
    for name,qx in mat.items():
        closed=qx[:,0]>0
        key=((((end//tr.H1%24)//6*4+np.digitize(np.rint(qx[:,1]*30),[6,11,21]))*3
            + np.sign(qx[:,-1]).astype(int)+1)*3+np.digitize(active,[.5,.9]))
        early=(ts<mid)&ok&closed
        recent=(ts>=mid)&(ts<embargo)&ok&closed
        groups,counts=pairing(key,early,recent)
        groups.update(all= np.flatnonzero(early|recent),recent=np.flatnonzero(recent))
        adj=ok[ii]&closed[ii]; pp={"base":q.copy()}
        for k,idx in groups.items():
            assert len(idx)>100 and ts[idx].max()<embargo
            pred=q.copy()
            pred[adj]=np.clip(q[adj]+.5*fit(qx,yy,idx,ii[adj]),0,1)
            pp["cross" if k=="mix" else k]=pred
        contrasts={}
        for a,b in (("cross","new"),("union","cross"),("old","new")):
            z={"base":q,"cross":pp[a],"control":pp[b]}
            contrasts[a+"-"+b]=summary(t,y,p,z)["paired_month"]["cross-control"]
        results[name]=dict(train_sizes={k:len(v) for k,v in groups.items()},strata=counts,
          strata_common=sum(c>0 for _,_,_,c in counts),
          mixture_early=int((ts[groups["mix"]]<mid).sum()),closed=int(adj.sum()), contrasts=contrasts,
          pooled=summary(t,y,p,pp),closed_support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}))
        archive.update({name+"_"+k:v for k,v in pp.items()})
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,models=results)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**archive)

if __name__=="__main__":
    run(Path(sys.argv[1]))
