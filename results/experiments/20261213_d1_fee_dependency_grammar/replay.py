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
 Q=[];Y=[]
 for i in t:
    i=int(i);keys=range(i-18*D,i-5*D+1,D)
    if not all(q in N for q in keys):continue
    M=np.array([N[q] for q in keys]).reshape(2,7,3).sum(axis=1)
    f,x,b=M.T
    z=np.log(np.column_stack((f/x,x/b,f/b)))
    a,c,d=z[1]-z[0]
    assert abs(a+c-d)<2e-14
    Q.append([a,c,d]);Y.append(int(np.datetime64(i,'s').astype('datetime64[Y]').astype(int))+1970)
 Q=np.array(Q); Y=np.array(Y);sg=lambda x:np.where(x>1e-14,1,np.where(x< -1e-14,-1,0))
 sign=sg(Q);same=(sign[:,0]==sign[:,1])&(sign[:,0]!=0);opp=sign[:,0]*sign[:,1]==-1
 assert np.all(sign[same,0]==sign[same,2])
 dominant=np.argmax(abs(Q[opp][:,:2]),axis=1)
 guess=sign[opp][:,:2][np.arange(sum(opp)),dominant]
 assert np.all((guess==sign[opp,2])|(sign[opp,2]==0))
 def report(k):
    V=sign[k];small=abs(np.expm1(Q[k,2]))<.01
    tab={}
    for i,j,z in V:
        code=f'{i},{j},{z}';tab[code]=tab.get(code,0)+1
    return dict(n=len(V),same=int(same[k].sum()),opposite=int(opp[k].sum()),opposite_small=int((opp[k]&small).sum()),zero_input=int(len(V)-same[k].sum()-opp[k].sum()),mismatches_fee_per_tx=int(np.sum(V[:,0]!=V[:,2])),mismatches_fee_per_tx_ge1=int(np.sum((V[:,0]!=V[:,2])&~small)),mismatches_txs_per_block=int(np.sum(V[:,1]!=V[:,2])),mismatches_txs_per_block_ge1=int(np.sum((V[:,1]!=V[:,2])&~small)),sign_table=tab)
 print(json.dumps(dict(total=len(t),source_sha=sha(path),all=report(np.ones(len(Y),bool)),by_target_year={int(y):report(Y==y) for y in np.unique(Y)}),indent=2))
if __name__=="__main__":main(*sys.argv[1:])