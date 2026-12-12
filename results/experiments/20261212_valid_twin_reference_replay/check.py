import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_exotic.orbit import ridge
from research.token_grammar.wickchoir import read
from research.token_grammar import triscope as tr
H=3600

def fit(a,y):
    norm=np.maximum(1,a.std(axis=0))
    mean=a.mean(axis=0)
    x=np.c_[np.ones(len(a)),(a-mean)/norm]
    w=np.linalg.solve(x.T@x/len(y)+np.diag([0]+[.1]*a.shape[1]), x.T@y/len(y))
    return dict(mean=mean,norm=norm,weights=w,prior=float(y.mean()))
def predict(f,model):
    return np.clip(np.c_[np.ones(len(f)),(f-model['mean'])/model['norm']]@model['weights'],0,1)
def live_one(t,paths,vol,model):
    assert len(t)==21 and np.all(t%DAY==0) and np.all(np.diff(t)==DAY)
    f=encode(t,paths,np.array([20]),vol)['additive']
    return float(predict(f,model)[0])
if __name__=='__main__':
    end,a=read('H1',Path('input'),H)
    k=np.searchsorted(end,END)
    end,a=end[:k],a[:k]
    pin=sha256(end.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,a[:,3])
    tv,v=daily(end-H,a[:,4])
    np.testing.assert_array_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1]
    full=encode(t,p,i,v)['additive']
    assert full.shape[1]==14
    ref,sha=tr.daily_record(Path('.'),38)
    assert sha=='d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b'
    allp=[];allpr=[];allt=[];ally=[];row={};delta1=0
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),'s').astype(int))
        e=int(np.datetime64(str(yr+1),'s').astype(int))
        train=target<s-20*DAY
        mon=(target>=s)&(target<e)
        model=fit(full[train],y[train])
        out=predict(full[mon],model)
        np.testing.assert_allclose(out,ridge(full[train],full[mon],y[train]),atol=1e-14,rtol=0)
        allp.extend(out);allt.extend(target[mon]);ally.extend(y[mon]);allpr.extend([model['prior']]*len(out))
        row[yr]=dict(train=int(train.sum()),monitor=int(mon.sum()),last_training_label=int(target[train].max()))
        if yr==2021:
            individual=np.array([live_one(t[z-20:z+1],p[z-20:z+1],v[z-20:z+1],model) for z in i[mon]])
            delta1=float(abs(out-individual).max())
            np.testing.assert_allclose(out,individual,atol=1e-12,rtol=0)
            assert np.array_equal(out>model['prior'],individual>model['prior'])
    for k,data in [('t',allt),('y',ally),('prior',allpr)]:
        np.testing.assert_array_equal(ref[k],data)
    np.testing.assert_allclose(ref['additive'],allp,atol=1e-12,rtol=0)
    delta=float(np.max(abs(ref['additive']-allp)))
    assert np.array_equal(ref['additive']>ref['prior'],np.array(allp)>allpr)
    frozen={k:v.tolist() if isinstance(v,np.ndarray) else v for k,v in model.items()}
    frozen.update(penalty=.1,train_cutoff_year=2021,reference_sha=sha,train_input_sha=pin)
    raw=(json.dumps(frozen,sort_keys=True,separators=(',',':'))+'\n').encode()
    Path(__file__).with_name('twin_2021.private.json').write_bytes(raw)
    print(json.dumps(dict(folds=row,n=len(allp),delta=delta,delta_live_2021=delta1,sha_twin_2021=sha256(raw).hexdigest())))
