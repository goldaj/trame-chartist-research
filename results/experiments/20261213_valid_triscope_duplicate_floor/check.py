import json
import numpy as np
from research.token_grammar.triscope import fit

def run(X,V,x,y,alpha):
    A=X-X.mean(0);Z=V-X.mean(0)
    w=np.linalg.solve(A.T@A/len(x)+alpha*np.eye(X.shape[1]),A.T@(y-.5)/len(x))
    return np.clip(.5+.5*(Z@w),0,1)

def main():
    vals=np.array([-3,-2,-1,0,1,2,3],float)
    vals/=vals.std()
    train=np.arange(len(vals));ev=np.arange(len(vals),len(vals)+3)
    y=np.r_[vals>.4,[False]*3];q=np.full(len(y),.5)
    out={}
    for s in (.5,1,1.25,2,4):
        x=(s*np.r_[vals,[-1.2,.35,1.2]])[:,None]
        z=(x-x[train].mean(0))/max(1,s)
        a=fit(x,q,y,train,ev)
        for k in (2,4,9):
            c=fit(np.tile(x/np.sqrt(k),k),q,y,train,ev)
            w=np.tile(z/np.sqrt(k),k)
            d=run(w[train],w[ev],train,y[train],.1)
            multiplier=(max(1,s/np.sqrt(k))/max(1,s))**2
            e=run(z[train],z[ev],train,y[train],.1*multiplier)
            np.testing.assert_allclose(e,c,rtol=0,atol=1e-12)
            np.testing.assert_allclose(d,a,rtol=0,atol=1e-12)
            u=float(np.max(abs(a-c)))
            assert (u<1e-12)==(s<=1)
            out[f"{s}/{k}"]=dict(effective_penalty_multiplier=multiplier,max_pre_delta=u,
                                max_post_delta=float(np.max(abs(a-d))))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
