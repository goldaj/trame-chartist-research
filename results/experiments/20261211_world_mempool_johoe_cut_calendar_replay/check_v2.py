import datetime,hashlib,json,re,sys
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PINS={"2017-04-03":"d9921ea91aec69c85848d6450bf9b664db9e880f7f4cea717d0f1c1c70f5d955","2018-10-01":"e482ea7704ca48bcf38b1a4f1722588743149cb5435b171df49f7d888b743f8d","2019-01-03":"02ac16d549c44816b42aa0b8a7360a55e61fc70c0253032fe30d0876c1cfb805","2021-07-05":"570573f49cb12a56ee4560305ce4ae754ab00d44c16bc3c2dc07af5c5e999b8e","2019-04-01":"e19518f7f009e696826a6e83c125556748693251cf9b0c4a00edb9f90aaa74bb","2019-10-07":"21af616a91768baba3505deba304bf5dac6ed930163feb299adc9552a89b6316","2020-04-06":"349e2bc77d7a2944f0571e763475bf699bdb61f3979955cec1d19732c5a458c0","2021-10-04":"d8567b562fd8d89157cfc852b18fbe707c407c53ab5915d17ab43999510cc064"}
EXTRA=["2019-04-01","2019-10-07","2020-04-06","2021-10-04"]
def week_data(path,d):
 b=path.read_bytes();assert hashlib.sha256(b).hexdigest()==PINS[d]
 z=json.loads(re.fullmatch(r'call\((.*)\);?\s*',b.decode(),re.S)[1])
 ts=np.array([p[0] for p in z]);v=np.array([p[2] for p in z])
 assert v.shape[1:]==(58,) and len(v) in (1007,1008) and np.all(ts[:-1]<ts[1:])
 start=int(datetime.datetime.fromisoformat(d+'T00:00:00+00:00').timestamp())
 hours=np.arange(start+3600,start+604801,3600)
 k=np.searchsorted(ts,hours-60,side="right")-1
 assert np.all(k>=0)
 age=hours-ts[k];s=v[k].sum(1); assert np.all(s>0)
 f=v[k,28:].sum(1)/s
 nums=[]
 for i in range(25,len(hours)-3):
    ii=[i,i-1,i-24,i-25]
    if np.max(age[ii])>900:continue
    nums.append((hours[i]+3*3600,age[i]/600,np.log1p(s[i]),np.log1p(s[i])-np.log1p(s[i-1]),f[i],f[i]-f[i-1],f[i-24],f[i-24]-f[i-25]))
 return np.array(nums)
def draw():
 root=Path("."); p=Path(sys.argv[1])
 assert hashlib.sha256(tr.files(root/"input","H1")[0].read_bytes()).hexdigest()==tr.SOURCE
 dt,ref=tr.hourly(root,54);t,y,prior,cut=(dt[n] for n in ("t","y","prior","cut"))
 X=np.concatenate([week_data(p/(d+".jsonp"),d) for d in PINS]);xt=X[:,0].astype(int)
 pos=np.searchsorted(t,xt);assert np.array_equal(t[pos],xt) and t[pos].max()<tr.END
 y=y[pos].astype(bool);base=cut[pos];pr=prior[pos]
 train=xt<int(np.datetime64("2019-01-01","s").astype(int));mon=~train;x=X[:,1:]
 assert train.sum()==280 and mon.sum()==840
 xsets={"age":x[:,:1],"size":x[:,:3],"composition":x[:,:5],"delayed":np.c_[x[:,:3],x[:,5:]]}
 out={"base":base.copy()}
 for name,f in xsets.items():
    mu=f[train].mean(0);sd=f[train].std(0);sd[sd==0]=1
    ff=np.c_[np.ones(len(f)),(f-mu)/sd]
    ft=ff[train];coef=np.linalg.solve(ft.T@ft+50*np.eye(ft.shape[1]),ft.T@(y[train]-base[train]))
    out[name]=np.clip(base+.5*(ff@coef),0,1)
 new=np.zeros(len(y),bool)
 for key in EXTRA:
    start=int(np.datetime64(key,"s").astype(int));new|=(xt>=start)&(xt<=start+604800)
 assert np.sum(new)==560 and np.all(mon[new])
 report={}
 for name,v in out.items():
    def metrics(keep):
       tab=tr.confusion(y[keep],v[keep],pr[keep])
       diff=((v[keep]>pr[keep])==y[keep]).astype(int)-((base[keep]>pr[keep])==y[keep])
       return dict(n=int(keep.sum()),ba=float(tr.ba(tab.sum(0))),brier=float(np.mean((v[keep]-y[keep])**2)),fixes=int((diff>0).sum()),spoils=int((diff<0).sum()))
    report[name]={"all_comparison":metrics(mon),"extra_only":metrics(new),"original_weeks":metrics(mon&~new)}
    for d in list(PINS)[2:]:
       start=int(np.datetime64(d,"s").astype(int));report[name][d]=metrics(mon&(xt>=start)&(xt<=start+604800))
 return dict(weeks=PINS,reference_sha256=ref,h1_sha256=tr.SOURCE,n_train=int(train.sum()),n_monitor=int(mon.sum()),scores=report)
print(json.dumps(draw(),sort_keys=True,indent=2))
