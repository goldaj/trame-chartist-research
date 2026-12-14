import numpy as np,sys,json
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
f,z=[np.load(p) for p in sys.argv[1:]]
assert f['origin'].max()<z['origin'].min() and z['origin'].max()+86400<1640995200
D=f['ordinary']!=f['crossed'];T=z['ordinary']!=z['crossed'];B=z['base'];y=z['y'];w=y!=B
YT=f['y']==f['ordinary'];M=z['origin'].astype('datetime64[s]').astype('datetime64[M]')
def ba(a):return sum(float(np.mean(a[y==v]==y[y==v])) for v in (0,1))/2
def clock(origin):
 a=(origin//86400%7)*2*np.pi/7
 return np.c_[np.sin(a),np.cos(a)]
def m(p):
 d=p!=B
 rows=np.array([[sum(j&d&w&(y==c))-sum(j&d&~w&(y==c)) for c in (0,1)]+[sum(j&(y==c)) for c in (0,1)] for day in np.unique(M) for j in [M==day]])
 b=rows[np.random.default_rng(42).integers(0,len(rows),(4096,len(rows)))].sum(1)
 return {'ba':ba(p),'p05_pp':float(np.quantile(50*(b[:,:2]/b[:,2:]).sum(1),.05)),'repairs':int(sum(d&w)),'harms':int(sum(d&~w))}
out=dict(train_different=int(sum(D)),monitor_different=int(sum(T)),monitor_n=len(T),base=ba(B),arms={})
for n in ('ordinary','crossed'):
 out['arms'][n]=m(np.where(T,z[n],B))
 out['arms'][n+'_unfiltered']=m(z[n])
out['arms']['oracle']=m(np.where(T,y,B))
out['presume_normal_train_differences']=float(YT[D].mean())
for name,a,b in [('clock',clock(f['origin']),clock(z['origin'])),('synchrony',f['features'],z['features'])]:
 sc=StandardScaler().fit(a[D]);lr=LogisticRegression(C=.1,max_iter=500,class_weight='balanced').fit(sc.transform(a[D]),YT[D])
 normal=lr.predict_proba(sc.transform(b[T]))[:,1]>.5
 p=B.copy();p[T]=np.where(normal,z['ordinary'][T],z['crossed'][T])
 full=z['ordinary'].copy();full[T]=p[T]
 out['arms'][name]=m(p)|{'choose_normal':int(sum(normal)),'choose_correct':int(sum(p[T]==y[T]))}
 out['arms'][name+'_unfiltered']=m(full)
print(json.dumps(out))
