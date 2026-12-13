from datetime import datetime,timezone
from collections import Counter
import numpy as np
import csv,io,zipfile,hashlib,sys,json
from pathlib import Path
H=3600
def y0(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def sha(b):return hashlib.sha256(b).hexdigest()
META=[('ETHBTC','bfde2dc009fd0e9b4b305abb10094818c52aa548347160ee8a13bb14c870047f',24,36),
      ('PAXGUSDT','8463f2d9a4968393181722b8efce1f70f4c00d9b100a46f9b9113e6c43255dbb',16,48)]
def read(root,p):
    sym,digest,n,span=p;root=Path(root)
    files=sorted(root.glob(f'{sym}-1h-202[01]-*.zip.CHECKSUM'))
    assert len(files)==n and sha(b''.join(x.read_bytes() for x in files))==digest
    live={};bad={};allset=set()
    for f in files:
        p=root/f.stem;assert sha(p.read_bytes())==f.read_text().split()[0]
        with zipfile.ZipFile(p) as z,z.open(z.namelist()[0]) as b:
            for r in csv.reader(io.TextIOWrapper(b)):
                ms,end=int(r[0]),int(r[6]);assert y0(2020)*1000<=ms<y0(2022)*1000
                t=ms//1000+H;assert t not in allset;allset.add(t)
                V,B=float(r[5]),float(r[9]);q=[]
                if ms%(H*1000)!=0 or end-ms!=H*1000-1:q.append('clock')
                if not V>0:q.append('empty_volume')
                if not 0<=B<=V:q.append('taker_outside')
                if q:bad[t]='+'.join(q)
                else:live[t]=(B,V,float(r[1]),float(r[4]))
    return live
def sig(x):return 1/(1+np.exp(-x))
def score(v):return 2*sum(x[0] for x in v)/sum(x[1] for x in v)-1
def features(E,P):
    x=np.array([2*r[0]/r[1]-1 for r in E[3:]])
    R=np.sign(E[-1][3]-E[3][2]);S=np.sign(x)
    g=S[0] if np.all(S==S[0]) and S[0]==-R and R else 0
    a=score(E[3:]);b=score(P[3:]);c=score(P[:3]);delta=(b-c)/2;m=a*b<0
    return [g*abs(x).mean(),g,R,x.mean(),np.mean([2*r[0]/r[1]-1 for r in E[:3]]) if g else 0.,
            delta,b,c,np.sign(P[-1][3]-P[3][2]),np.sign(delta),
            (a-b)/2*m,(a-b)/2,np.sign(a-b)*m,(a-c)/2*m,a,b]
def main(e,p,base,eth,pax,mix):
    E,P=[read(path,m) for path,m in zip((e,p),META)]
    assert sha(Path(base).read_bytes())=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(base,allow_pickle=False) as f:t,y,prior,pred=(f[k] for k in ('t','y','prior','cut'))
    rows=[]
    for i,q in enumerate(t):
        if not y0(2020)<=q<y0(2022):continue
        d=list(range(q-7*H,q-H,H))
        assert len(d)==6 and d[-1]==q-2*H
        if all(x in E and x in P for x in d):rows.append((i,features([E[x] for x in d],[P[x] for x in d])))
    k=np.array([i for i,_ in rows]);X=np.array([x for _,x in rows])
    t,y,prior,pred=t[k],y[k].astype(bool),prior[k],pred[k]
    z=np.clip(np.log(pred/(1-pred))-np.log(prior/(1-prior)),-20,20)
    select=t>=y0(2021);assert select.sum()==8708
    Y=y[select];baseline=(pred[select]>prior[select])==Y
    w=np.where(Y,50/Y.sum(),50/(~Y).sum());base=float(w@baseline)
    arms=[];votes=[]
    for j,f in enumerate((eth,pax,mix)):
        A=json.loads(Path(f).read_text())['arms']
        assert len(A)==5
        for i,(name,v) in enumerate(A.items()):
            I=[j*5+i] if not(j==2 and i==4) else [14,15]
            u=X[:,I];b=np.atleast_1d(v['beta'])
            if j==2:u=u/u[~select].std(axis=0)
            d=u[select]@b
            g=np.where(d!=0,z[select]+d>0,pred[select]>prior[select])==Y
            R=g&~baseline;damage=~g&baseline
            count=[int((R&~Y).sum()),int((damage&~Y).sum()),int((R&Y).sum()),int((damage&Y).sum())]
            expect=v['evaluation']['pooled']['repair_harm_by_negative_positive_class']
            assert count==expect,(j,name,count,expect)
            arms.append([j,name,count]); votes.append(R|damage)
    V=np.stack(votes,axis=1)
    F=(V.reshape(len(Y),3,5).sum(axis=2)>=3).sum(axis=1)
    _,m=np.unique(t[select].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    assert m.max()==11
    sample=np.random.default_rng(171).integers(0,12,size=(9999,12))
    out={}
    for name,R in {'family_2':F>=2,'family_1':F>=1,'family_3':F==3,'arm_majority':V.sum(axis=1)>=8}.items():
        fix=R&~baseline;harm=R&baseline
        D=np.column_stack(((fix&~Y),(harm&~Y),(fix&Y),(harm&Y),~Y,Y))
        C=np.stack([np.bincount(m,weights=q,minlength=12) for q in D.T],axis=1)
        S=C[sample].sum(axis=1)
        ci=50*((S[:,0]-S[:,1])/S[:,4]+(S[:,2]-S[:,3])/S[:,5])
        out[name]=dict(counts=D[:,:4].sum(axis=0).tolist(),ba=float(w@(baseline^R)),delta_pp=float(w@(fix.astype(int)-harm)),
            ci95=np.quantile(ci,[.025,.975]).tolist(),half_first=D[m<6,:4].sum(axis=0).tolist(),half_second=D[m>=6,:4].sum(axis=0).tolist())
    print(json.dumps(dict(n=len(Y),baseline=base,classes=[int((~Y).sum()),int(Y.sum())],rules=out),indent=2))
if __name__=='__main__':main(*sys.argv[1:])
