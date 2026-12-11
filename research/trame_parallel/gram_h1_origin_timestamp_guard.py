"""Reusable UTC close/availability guard for target-indexed H+1 data."""
import json,numpy as np
HOUR=3600
END_2021=1640995200
def clock(target_close,step=60,n=180,publication_guard=300,stop=END_2021):
    t=np.asarray(target_close)
    if t.ndim!=1 or t.dtype.kind not in "iu" or not len(t):raise ValueError("integer UTC closed-target vector")
    if step<=0 or n<=0 or publication_guard<=0 or np.any(t%HOUR) or np.any(t>=stop) or np.any(np.diff(t)<=0):raise ValueError("clock gate")
    origin=t-HOUR
    end=(origin-publication_guard)//step*step
    want=end[:,None]-np.arange(n,-1,-1)*step
    audit(target_close,want,publication_guard)
    return origin,want
def audit(target_close,close_times,publication_guard):
    t=np.asarray(target_close);a=np.asarray(close_times)
    if a.ndim!=2 or len(t)!=len(a) or not a.shape[1] or publication_guard<=0:raise ValueError("shape or guard")
    if np.any(np.diff(a,axis=1)<=0) or np.any(a+publication_guard>t[:,None]-HOUR):
        raise ValueError("feature not proven available at origin")
def gather_exact(source_close,source_value,want):
    t,x=np.asarray(source_close),np.asarray(source_value)
    if not len(t) or np.any(np.diff(t)<=0) or len(t)!=len(x):raise ValueError("source timestamps")
    i=np.minimum(np.searchsorted(t,want),len(t)-1)
    ok=(t[i]==want).all(1)&np.isfinite(x[i]).all(1)
    return np.where(ok[:,None],x[i],np.nan),ok
def check():
    t=np.arange(3600,12*3600,60);x=t.astype(float)
    target=np.array([9*HOUR,10*HOUR]);origin,w=clock(target,n=20,publication_guard=305)
    assert np.all(w[:,-1]==origin-360)
    a,ok=gather_exact(t,x,w);assert ok.all()
    y=x.copy(); y[t>w[-1,-1]]*=100
    b,k=gather_exact(t,y,w);assert k.all() and np.array_equal(a,b)
    sel=t!=w[0,10];_,ok=gather_exact(t[sel],x[sel],w);assert ok.tolist()==[False,True]
    caught=False
    try:audit(target,w+3600,305)
    except ValueError:caught=True
    assert caught
    print(json.dumps({"origins":2,"guard_seconds":305,"last_close_lead_seconds":360,"future_rejected":caught,
     "gap_rejected":True,"future_perturbation_changes_features":False},sort_keys=True))
if __name__=="__main__":check()
