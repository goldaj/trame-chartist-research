from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci
from twin_input import daily,cohort,DAY,END,H,fit,predict,encode,read
from research.s3r_d1.censor_d1 import features
from research.s3r_d1 import twin as base_twin
def imp(path,ix,vol,base,mode):
    vis=path[ix,:21]
    p=np.diff(np.log(vis[:,-4:]),axis=1)
    if mode=='mirror':p=-p
    if mode=='median':p=np.repeat(np.median(p,axis=1)[:,None],3,1)
    cur=np.c_[vis,vis[:,-1,None]*np.exp(np.cumsum(p,axis=1))]
    term=cur[:,-1]
    c=path[:,-1]
    ranks=np.column_stack([.5*np.sign(term[:,None]-c[ix[:,None]-np.arange(1,w+1)]).mean(1)
                          for w in (1,5,10,20)])
    intra=np.column_stack([.5*np.sign(cur[:,-1:]-cur[:,-w-1:-1]).mean(1)
                          for w in (3,6,12,23)])
    r=np.diff(np.log(np.c_[c[ix-1],cur]),axis=1)
    breadth=np.abs(r).sum(1)
    past,_=base_twin.price_metrics(path,(ix[:,None]-np.arange(1,6)).ravel())
    u=base_twin.diff_rank(breadth,past.reshape(len(ix),5))
    net=r.sum(1)/np.where(breadth>0,breadth,1.)
    vv,ok=base_twin.vrank(vol[:,:21],ix)
    return np.c_[ranks,base[:,4:6],intra,u,net,vv,ok]
def run():
    ht,h=read('H1',Path('input'),H);z=ht<END;ht,h=ht[z],h[z]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(ht-H,h[:,3]);tv,v=daily(ht-H,h[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1];base=encode(t,p,i,v)['additive']
    modes=('continue','mirror','median')
    ar={'flat':features(p,i,v,base,3),**{k:imp(p,i,v,base,k) for k in modes}}
    for j in np.flatnonzero(target>=int(np.datetime64('2017','s').astype(int)))[:25]:
        q0=p.copy();v0=v.copy();q0[i[j],-3:]*=13;v0[i[j],-3:]*=7
        b0=encode(t,q0,i[j:j+1],v0)['additive']
        for k in modes:
            np.testing.assert_array_equal(imp(q0,i[j:j+1],v0,b0,k)[0],ar[k][j])
    ref=Path('daily39/private_predictions.npz')
    assert sha256(ref.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    mask=target>=int(np.datetime64('2017','s').astype(int));assert sum(mask)==1826 and np.all(target<END)
    with np.load(ref) as rr:
        np.testing.assert_array_equal(rr['t'],target[mask]);np.testing.assert_array_equal(rr['y'],y[mask])
        pr,c,full=[rr[k] for k in ('prior','hours3','additive')]
    pred={k:np.zeros(len(i)) for k in ar}
    for year in range(2017,2022):
        s=int(np.datetime64(str(year),'s').astype(int));e=int(np.datetime64(str(year+1),'s').astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e)
        for k,x in ar.items():
            m=fit(x[tr],y[tr]);pred[k][te]=predict(x[te],m)
    np.testing.assert_allclose(pred['flat'][mask],c,rtol=0,atol=1e-12)
    ye=y[mask];rr=(c>pr)==ye
    for name,p in [('full',full),*[(k,v[mask]) for k,v in pred.items()]]:
        hit=(p>pr)==ye;d=hit.astype(int)-rr
        print(name,ba(ye,hit),float(np.mean((p-ye)**2)),int(sum(d==1)),int(sum(d==-1)),ci(ye,d,target[mask]))
if __name__=='__main__':run()
