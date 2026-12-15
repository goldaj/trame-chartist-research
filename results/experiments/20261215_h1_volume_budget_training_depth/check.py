import sys,hashlib,time
from pathlib import Path
src=Path(sys.argv.pop(4)).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='dc05530cff59f1e8ac1bb7751eee87382791bddb3d971bbe022dca33da03a4cd'
s=src.decode().replace("PINS={2019:","PINS={2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',2019:")
exec(compile(s.split("\na=a[a.index",1)[0],"carry/pinned","exec"))
a=a[a.index('\nb,pins=read()'):]
exec(compile(a[:a.index('for k,i in')].replace('if z>=2019','if z>=2018').replace('np.zeros(10)','np.zeros(17)'),"base/pinned","exec"))
from sklearn.ensemble import HistGradientBoostingClassifier
starts={}
a0=a
Z=X[:,range(8)]
for lower,upper in [(2018,2018),(2019,2019),(2018,2019)]:
    first=int(np.datetime64(f'{lower}-01-01','s').astype(int))
    end=int(np.datetime64(f'{upper+1}-01-01','s').astype(int))
    train=ok&(o>=first)&(t<end)
    assert max(t[train])<end and min(o[train])>=first and int(train.sum())>=8000
    for itr in (0,20,80):
        k=f'{lower}-{upper}_{itr}'
        start=time.process_time()
        sc=StandardScaler().fit(Z[train]);W=sc.transform(Z)
        model=(LogisticRegression(C=.1,max_iter=500,tol=1e-10) if not itr else
               HistGradientBoostingClassifier(max_iter=itr,max_leaf_nodes=5,l2_regularization=1,learning_rate=.05,min_samples_leaf=20,early_stopping=False,random_state=20261215))
        model.fit(W[train],y[train]);q=base.copy();a=model.predict_proba(W[ok])[:,1]
        q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a,1e-9,1-1e-9))-logit(y[train].mean())))
        starts[k]={'n':int(train.sum()),'cpu_sec':time.process_time()-start}
        arms[k]=q
s=a0[a0.index("out={'n_train'"):].replace("'n_train':int(sum(tr))","'train':starts")
exec(compile(s,"volume-clock/post-fit","exec"))
