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
def flow(rows):
    return 2*sum(x[0] for x in rows)/sum(x[1] for x in rows)-1

def eth(rows):
    s=[rows[j:j+6] for j in range(0,36,6)]
    f=np.array([flow(w) for w in s])
    side=np.sign(f[3:])
    r=np.sign(rows[-1][3]-rows[18][2])
    arm=side[0] if np.all(side==side[0]) and side[0]==-r and r else 0
    return [arm*abs(f[3:]).mean(),arm,r,f[3:].mean(),(sum(f[:3])/3) if arm else 0.]

def pax(rows):
    a,b=flow(rows[:24]),flow(rows[24:])
    d=(b-a)/2
    return [d,b,a,np.sign(rows[-1][3]-rows[24][2]),np.sign(d)]

def mix(e,p):
    a,b,c=flow(e[24:]),flow(p[24:]),flow(p[:24])
    m=a*b<0
    return [(a-b)/2*m,(a-b)/2,np.sign(a-b)*m,(a-c)/2*m,a,b]

def counts(repair,harm,y):
    return [int((repair&~y).sum()),int((harm&~y).sum()),int((repair&y).sum()),int((harm&y).sum())]

def main(e,p,base,eth_metrics,pax_metrics,mix_metrics):
    E,P=[read(path,m) for path,m in zip((e,p),META)]
    assert sha(Path(base).read_bytes())=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(base,allow_pickle=False) as f:t,y,prior,pred=(f[k] for k in ('t','y','prior','additive'))
    assert np.array_equal(t,np.arange(y0(2017),y0(2022),24*H))
    y=y.astype(bool);up=pred>prior;good=up==y
    z=np.clip(np.log(pred/(1-pred))-np.log(prior/(1-prior)),-20,20)
    panels=[[],[],[]]
    for i,close in enumerate(t):
        if not y0(2020)<=close<y0(2022):continue
        origin=close-24*H
        dates=list(range(origin-48*H,origin,H))
        assert len(dates)==48 and dates[-1]==origin-H
        e48=[E.get(q) for q in dates];p48=[P.get(q) for q in dates]
        if all(e48[12:]):panels[0].append((i,eth(e48[12:])))
        if all(p48):panels[1].append((i,pax(p48)))
        if all(e48) and all(p48):panels[2].append((i,mix(e48,p48)))
    single=[]
    expected_n=(358,351,351)
    for j,(pan,f) in enumerate(zip(panels,(eth_metrics,pax_metrics,mix_metrics))):
        k=np.array([i for i,_ in pan]);X=np.array([r for _,r in pan])
        test=t[k]>=y0(2021)
        assert test.sum()==expected_n[j]
        ix=k[test]
        A=json.loads(Path(f).read_text())['arms'];assert len(A)==5
        for a,(name,v) in enumerate(A.items()):
            cols=[4,5] if j==2 and a==4 else [a]
            U=X[:,cols];b=np.atleast_1d(v['beta'])
            if j==2:U=U/U[~test].std(axis=0)
            d=U[test]@b
            correct=np.where((d!=0) if j==2 else (U[test,0]!=0),z[ix]+d>0,up[ix])==y[ix]
            repair=correct&~good[ix];harm=~correct&good[ix]
            verified=counts(repair,harm,y[ix]);assert verified==v['evaluation']['pooled']['repair_harm_by_negative_positive_class'],(name,verified)
            single.append((j,name,verified,set(ix[repair]),set(ix[harm])))
    ix=np.array([i for i,_ in panels[2] if t[i]>=y0(2021)])
    Y=y[ix];G=good[ix];W=np.where(Y,50/Y.sum(),50/(~Y).sum())
    baseline=float(W@G)
    # A vote means opposition to TWIN whether it would repair or harm.
    V=np.stack([np.isin(ix,sorted(s[3]|s[4])) for s in single],axis=1)
    votes=V.reshape(len(ix),3,5).sum(axis=2)
    F=(votes>=3).sum(axis=1)
    _,m=np.unique(t[ix].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    assert m.max()==11
    sample=np.random.default_rng(171).integers(0,12,size=(9999,12))
    out={}
    for name,R in {'family_2':F>=2,'family_1':F>=1,'family_3':F==3,'arm_majority':V.sum(axis=1)>=8}.items():
        fix=R&~G;harm=R&G
        D=np.column_stack(((fix&~Y),(harm&~Y),(fix&Y),(harm&Y),~Y,Y))
        C=np.stack([np.bincount(m,weights=q,minlength=12) for q in D.T],axis=1)
        S=C[sample].sum(axis=1)
        ci=50*((S[:,0]-S[:,1])/S[:,4]+(S[:,2]-S[:,3])/S[:,5])
        ha=m<6
        out[name]=dict(counts=counts(fix,harm,Y),ba=float(W@(G^R)),delta_pp=float(W@(fix.astype(int)-harm)),
            ci95=np.quantile(ci,[.025,.975]).tolist(),half_first=counts(fix[ha],harm[ha],Y[ha]),half_second=counts(fix[~ha],harm[~ha],Y[~ha]))
    print(json.dumps(dict(n=len(ix),base=baseline,class_counts=[int((~Y).sum()),int(Y.sum())],rules=out),indent=2))
if __name__=='__main__':main(*sys.argv[1:])
