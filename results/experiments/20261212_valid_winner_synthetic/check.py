import numpy as np
rng=np.random.default_rng(20261212)
def half():
    p=.55+.06*rng.choice([-1,1],(1000,6,1,1))
    u=rng.random((1000,6,30,1))<p
    a=np.where(rng.random((1000,6,30,128))<.7,u,rng.random((1000,6,30,128))<p)
    return a.sum(2).transpose(0,2,1)
a,b=half(),half()
r=np.arange(len(a))
boot=rng.integers(6,size=(1000,6))
def summary(k,data):
    ba=data.sum(1)
    lo=np.quantile(data[:,boot].sum(2),.05,axis=1)
    return k,round(100*ba.mean()/180,3),int((ba>=108).sum()),int((lo>=108).sum())
print('models mean (percent) nBA60 nLower60')
for n in (1,16,128):
    best=a[:,:n].sum(2).argmax(1)
    print(summary(str(n)+' monitor',a[r,best,:]),summary(str(n)+' replica',b[r,best,:]))
