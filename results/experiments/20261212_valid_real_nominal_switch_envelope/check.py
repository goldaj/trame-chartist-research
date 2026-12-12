import numpy as np
import nominal_check as model

def envelope(y,q,prior,t,P):
    h=(np.asarray(P)>prior)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    assert np.array_equal(np.asarray(P)[0],q)
    print('n',len(t),'base',100*float(w@h[0]))
    for stop in (5,7):
        switched=np.any(h[1:stop]!=h[0],axis=0)
        fixed=np.any(h[:stop],axis=0)&~h[0]
        score=100*float(w@(h[0]|fixed))
        print('arms',stop-1,'switch',int(switched.sum()),'fixes',[(int(sum(fixed&(y==i))),int(sum(switched&(y==i)))) for i in (0,1)],
              'oracle',score,'gap',60-score)
    # The published runner expects the base aggregate shape afterwards.
    return original(y,q,prior,t,P)
original=model.p.calc
model.p.calc=envelope
if __name__=='__main__':model.run()
