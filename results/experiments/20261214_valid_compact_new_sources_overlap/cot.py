import sys,hashlib,json
from pathlib import Path
import numpy as np
from research.s3r_exotic.cotmargin_h1_272 import source,check_arms
from research.s3r_exotic.cftcclock_h1_251 import parse
R=Path(sys.argv[1]);D=86400;END=1640995200
check_arms()
t,rel,net,pins=source(R); releases=rel[1]
tape=parse((R/'cot_sources/cme_133741_pre2022.json').read_bytes())
N=np.array(list(tape.values()),float)
gross=(N[:,1]+N[:,2])/N[:,0]
assert np.max(abs(net-(N[:,1]-N[:,2])/N[:,0]))<1e-10
f=R/'daily39/private_predictions.npz'
assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f);tt=z['t'];assert (tt<END).all() and (tt%D==0).all() and np.all(np.diff(tt)>0)
y=z['y'].astype(bool);cut=z['additive']>z['prior'];o=tt-D
marker=np.zeros(len(y),bool);dg=np.zeros(len(y));dn=dg.copy();older=dg.copy();oldg=dg.copy();valid_old=np.zeros_like(marker)
F={int(k):i for i,k in enumerate(o)}
for k in range(1,len(t)):
    if releases[k]>=END:continue
    origin=(int(releases[k])//D+1)*D
    j=F.get(origin)
    if j is None or not(releases[k-1]<=origin and 5*D<=t[k]-t[k-1]<=8*D):continue
    assert not marker[j] and releases[k]<o[j]
    marker[j]=True;dn[j]=net[k]-net[k-1];dg[j]=gross[k]-gross[k-1]
    if k>=2 and releases[k-2]<=origin and 5*D<=t[k-1]-t[k-2]<=8*D:
       valid_old[j]=True;older[j]=net[k-1]-net[k-2];oldg[j]=gross[k-1]-gross[k-2]
def ba(p):return sum(float(np.mean(p[y==b]==b)) for b in (0,1))/2
def arm(s,mask):
 p=np.where(mask,s>0,cut);rp=(p==y)&(cut!=y);dm=(p!=y)&(cut==y)
 return dict(n=int(mask.sum()),changed=int((p!=cut).sum()),rep=int(rp.sum()),harm=int(dm.sum()),ba=ba(p),ceiling=ba(np.where(rp,y,cut)))
on=marker&(dg>0)&(dn!=0);common=on&valid_old&(older!=0)
res=dict(n=len(y),admitted=int(marker.sum()),ref=ba(cut),source_pins=pins,arms=dict(gross_up=arm(dn,on),net_every=arm(dn,marker&(dn!=0)),matched_net=arm(dn,on),matched_current=arm(dn,common),matched_old=arm(older,common),old_gross_concordance=int((common&(oldg>0)).sum())))
ARTIFACT=(tt,cut,y,on,dn>0)
