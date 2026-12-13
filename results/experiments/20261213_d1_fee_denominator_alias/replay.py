from pathlib import Path
import numpy as np,hashlib,sys,json
D=86400
def sha(x):return hashlib.sha256(Path(x).read_bytes()).hexdigest()
def main(path,base):
 assert sha(path)=="d0f9aee7dd93223712a6800768f82b4eed24b716adcce0ac00421b47f4742d43"
 assert sha(base)=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
 data=json.loads(Path(path).read_bytes())['data'];N={}
 for a in data:
    assert a['asset']=='btc'
    t=int(np.datetime64(a['time'][:10],'s').astype(int));assert t not in N and t<int(np.datetime64('2022-01-01','s').astype(int))
    z=[float(a[k]) for k in ('FeeTotNtv','TxCnt','BlkCnt')];assert min(z)>0
    N[t]=z
 with np.load(base,allow_pickle=False) as g:t=g['t']
 assert len(t)==1826 and np.all(np.diff(t)==D)
 A=[];Y=[]
 for i in t:
    i=int(i);tmax=i-5*D;keys=range(tmax-13*D,tmax+1,D)
    if not all(q in N for q in keys):continue
    M=np.array([N[q] for q in keys]).reshape(2,7,3)
    fee,den=M[:,:,:1],M[:,:,1:];r=fee/den
    R=r.mean(axis=1);Q=fee.sum(axis=1)/den.sum(axis=1)
    cov=((r-R[:,None,:])*(den-den.mean(axis=1,keepdims=True))).mean(axis=1)/den.mean(axis=1)
    np.testing.assert_allclose(Q-R,cov,rtol=0,atol=2e-15)
    A.append(np.stack((R[1]/R[0]-1,Q[1]/Q[0]-1),axis=1));Y.append(int(np.datetime64(i,'s').astype('datetime64[Y]').astype(int))+1970)
 A=np.array(A);Y=np.array(Y)
 def report(k):
    V=A[k];d=(np.sign(V[:,:,0])!=np.sign(V[:,:,1]));small=abs(V[:,:,1])<.01
    return dict(n=len(V),both=int(d.all(axis=1).sum()),by_unit={name:dict(disagree=int(d[:,j].sum()),
       small=int(small[:,j].sum()),disagree_small=int((d[:,j]&small[:,j]).sum()),
       a_up_b_down=int(((V[:,j,0]>0)&(V[:,j,1]<0)).sum()),
       a_down_b_up=int(((V[:,j,0]<0)&(V[:,j,1]>0)).sum())) for j,name in enumerate(('per_tx','per_block'))})
 print(json.dumps(dict(total=len(t),source_sha=sha(path),all=report(np.ones(len(Y),bool)),by_target_year={int(y):report(Y==y) for y in np.unique(Y)}),indent=2))
if __name__=="__main__":main(*sys.argv[1:])