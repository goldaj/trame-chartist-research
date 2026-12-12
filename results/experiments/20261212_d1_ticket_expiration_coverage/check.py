import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
END=1640995200

def match(A,B,mode):
    pending=[]
    out=[]
    for t,(a,b) in enumerate(zip(A,B)):
        pending=[j for j in pending if j+A[j]>=t]
        if b and pending:
            j=min(pending,key=lambda j:(j+A[j],j)) if mode else pending[0]
            out.append((j,t));pending.remove(j)
        if a:pending.append(t)
    return out

def token(x):
    p=x[:,3];v=x[:,4]
    r=10000*np.abs(np.diff(np.log(p)))[23:]
    previous=np.array([np.median(v[k-24:k]) for k in range(24,48)])
    above=v[24:]>previous
    return np.where(r>=50,np.where(above,2,4),0).tolist(),((r<=25)&above).tolist()

def main():
    a=[4,2,0,0,0];b=[0,0,1,0,1]
    assert match(a,b,0)==[(0,2)] and match(a,b,1)==[(1,2),(0,4)]
    p=Path("daily39/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(p,allow_pickle=False) as f:o=f["t"]-86400
    assert (o%86400==0).all() and len(o)==1826 and len(np.unique(o))==len(o) and o.max()<END
    z,x=read("H1",Path("input"),H)
    use=z<END;z,x=z[use],x[use]
    assert sha256(z.astype("<i8").tobytes()+x.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    results=[]
    for t in o:
        q=t-H*np.arange(48,0,-1);i=np.searchsorted(z,q)
        if i[-1]>=len(z) or not np.array_equal(z[i],q):continue
        assert z[i[-1]]<t
        A,B=token(x[i]);a0=A.copy();f=np.flatnonzero(A)
        for j,k in zip(f,f[::-1]):a0[j]=A[k]
        g,e,c=match(A,B,0),match(A,B,1),match(a0,B,1)
        assert len(e)>=len(g) and sorted(a0)==sorted(A)
        for k in (6,12,18):
            assert match(A[:k],B[:k],1)==[(j,l) for j,l in e if l<k]
        results.append([len(g),len(e),len(c),e!=g,[k for j,k in e]!=[k for j,k in g],len(e)!=len(g),
                        e!=c,[k for j,k in e]!=[k for j,k in c],len(e)!=len(c),len(f),sum(B)])
    print(json.dumps(dict(n=len(results), columns=["closures_fifo","closures_expiry","closures_witness","identity_vs_fifo","clock_vs_fifo","count_vs_fifo","identity_vs_witness","clock_vs_witness","count_vs_witness","A","B"],sum=np.sum(results,axis=0).tolist(),source=sha256(Path(__file__).read_bytes()).hexdigest())))
if __name__=="__main__":main()
