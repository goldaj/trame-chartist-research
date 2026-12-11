"""Predict the next real-M2 token gate and its contents, not BTC direction."""
from collections import Counter
import json,numpy as np
from pathlib import Path
from datetime import datetime,timezone,timedelta
from research.trame_parallel.world_tri_m2_vintage_2020_join import source,new_books,classify,real
def run():
    m,c,pins=source(Path("."));B,a,fixture,pin=new_books(c)
    z=[(max(v[0],c[k][0]),classify(real(v[1],c[k][1]))+1,k) for k,v in {**B,**m}.items() if k in c]
    z.sort()
    assert len({k for _,_,k in z})==len(z)
    start=datetime(2021,1,1,tzinfo=timezone.utc);end=datetime(2022,1,1,tzinfo=timezone.utc)
    year=z[0][0].year
    train=[q for t,q,k in z if t<start]
    assert year==2020 and len(train)>=5
    p=np.bincount(train,minlength=3)+1;p=p/p.sum()
    model={"constant_clock_frequency":[],"age_clock_frequency":[],"age_clock_last_symbol":[],"constant_clock_last_symbol":[]}
    day=timedelta(days=1)
    t=start
    while t+day<=end:
        history=[(v,q,k) for v,q,k in z if v<=t]
        next_=[(v,q,k) for v,q,k in z if t<v<=t+day and v<end]
        assert history and len(next_)<=1
        gv,last,k=history[-1]
        age=(t-gv)/day
        sym=np.full(3,.1);sym[last]=.8
        gate=bool(next_);y=next_[0][1] if gate else 0
        # The comparison is not told whether the next release occurs.
        for name,pg,pw in (("constant_clock_frequency",1/30,p),("age_clock_frequency",.10 if age>=22 else .005,p),
                           ("age_clock_last_symbol",.10 if age>=22 else .005,sym),("constant_clock_last_symbol",1/30,sym)):
            G=-np.log2(pg if gate else 1-pg)
            C=-np.log2(pw[y]) if gate else 0.
            J=-np.log2(pg*pw[y] if gate else 1-pg)
            assert abs(J-G-C)<1e-12
            M=np.r_[1-pg,pg*pw]
            model[name].append((G,C,J,int(M.argmax()==(y+1 if gate else 0)),int(gate),int(gate and pw.argmax()==y)))
        t+=day
    result={}
    for k,v in model.items():
        w=np.asarray(v);M=w[:,4].sum()
        result[k]=dict(daily_origins=len(w),editions=int(M),gate_bits_per_day=float(w[:,0].mean()),joint_bits_per_day=float(w[:,2].mean()),
             content_bits_per_edition=float(w[:,1].sum()/M),joint_accuracy=float(w[:,3].mean()),content_accuracy=float(w[:,5].sum()/M))
    return dict(train_editions=len(train),category_counts_train=np.bincount(train,minlength=3).tolist(),
        test_category_counts=np.bincount([q for t,q,k in z if start<t<end],minlength=3).tolist(),scores=result,fit_to_btc=False)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
