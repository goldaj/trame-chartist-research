"""Isotropic Ridge sees rotations as aliases; XOR not reducible to these rotations."""
import json,numpy as np
def fit(a,y,v):
    mean=a.mean(0);u=a-mean;z=v-mean
    c=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y-y.mean())/len(u))
    return y.mean()+z@c
def run():
    r=np.random.default_rng(20261211)
    x=r.normal(size=(512,3));v=r.normal(size=(128,3))
    y=np.tanh(x[:,0]*x[:,1]+.5*x[:,2])>0
    q=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
    a=fit(x,y,v);b=fit(x@q,y,v@q)
    z=np.tile(np.array([[1,1],[1,-1],[-1,1],[-1,-1]]),(32,1));label=z[:,0]!=z[:,1]
    plain=fit(z[:64],label[:64],z[64:]);u=np.c_[z,np.prod(z,axis=1)<0]
    rich=fit(u[:64],label[:64],u[64:])
    assert np.max(np.abs(a-b))<1e-12
    assert (plain==.5).all() and np.array_equal(rich>.5,label[64:])
    return dict(rotation_max_probability_diff=float(np.max(np.abs(a-b))),xor_linear=float(np.mean((plain>.5)==label[64:])),
                xor_nonlinear=float(np.mean((rich>.5)==label[64:])),fit_market=False)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
