import sys,hashlib,time
from pathlib import Path
src=Path(sys.argv.pop(4)).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='e76cb1f15f4233d3f4c0dd8ccb146d1fd8f6bfe7c6488f293b2b9dbd06fe5405'
s=src.decode()
sr=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(sr).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
a=s.index('exec(compile(');b=s.index('\nD=',a)
s=s[:a]+s[b:]
exec(compile(sr.decode().split('\ndef token(',1)[0].replace('for y in (2019,2020,2021)','for y in (2018,2019,2020,2021)'),sys.argv[3],'exec'))
b=s.index("for k,i in")
exec(compile(s[:b].replace('if z>=2019','if z>=2018'),"volume-clock/pre-fit","exec"))
from sklearn.ensemble import HistGradientBoostingClassifier
starts={}
Z=X[:,range(12)]
for lower,upper in [(2018,2018),(2019,2019),(2018,2019)]:
    first=int(np.datetime64(f'{lower}-01-01','s').astype(int))
    end=int(np.datetime64(f'{upper+1}-01-01','s').astype(int))
    train=ok&(o>=first)&(t<end)
    assert max(t[train])<end and min(o[train])>=first and int(train.sum())>=300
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
s=s[s.index("out={'n_train'"):].replace("'n_train':int(sum(tr))","'train':starts")
exec(compile(s,"volume-clock/post-fit","exec"))
