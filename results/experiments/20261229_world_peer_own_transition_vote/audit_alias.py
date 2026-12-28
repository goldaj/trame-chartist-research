import runpy,sys,numpy as np,datetime as dt,json
m=runpy.run_path(str(__import__('pathlib').Path(__file__).with_name('check.py')));ts,d,_=m['read'](sys.argv[1:]);c=d[:,:,0];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int);prob=np.array([m['peer_state'](s)[0] for s in S]);ix=np.arange(38,len(ts)-1);t=ts[ix+1];stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
out=[]
for g in range(4):
 peers=[i for i in range(4) if i!=g];bits=S[peers][:,ix];b=bits.sum(axis=0);q=(prob[peers][:,ix]>.5).sum(axis=0)
 for lo,hi in [(2019,2020),(2020,2022)]:
  tr=t<stamp(lo);te=(t>=stamp(lo))&(t<stamp(hi));out.append(dict(asset=['BTC','ETH','XRP','LTC'][g],lo=lo,n=int(te.sum()),train_n=int(tr.sum()),train_complement=int((q[tr]==3-b[tr]).sum()),complement=int((q[te]==3-b[te]).sum()),all_opposite=int(((prob[peers][:,ix][:,te]>.5)==(1-bits[:,te])).all(axis=0).sum())))
print(json.dumps(out))
