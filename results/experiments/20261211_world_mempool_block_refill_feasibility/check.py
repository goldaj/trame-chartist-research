import datetime,hashlib,json,re,sys
from pathlib import Path
import numpy as np
from research.token_grammar.worldblock_h1_906 import PIN,parse
PINS={"2017-04-03":"d9921ea91aec69c85848d6450bf9b664db9e880f7f4cea717d0f1c1c70f5d955","2018-10-01":"e482ea7704ca48bcf38b1a4f1722588743149cb5435b171df49f7d888b743f8d","2019-01-03":"02ac16d549c44816b42aa0b8a7360a55e61fc70c0253032fe30d0876c1cfb805","2019-04-01":"e19518f7f009e696826a6e83c125556748693251cf9b0c4a00edb9f90aaa74bb","2019-10-07":"21af616a91768baba3505deba304bf5dac6ed930163feb299adc9552a89b6316","2020-04-06":"349e2bc77d7a2944f0571e763475bf699bdb61f3979955cec1d19732c5a458c0","2021-07-05":"570573f49cb12a56ee4560305ce4ae754ab00d44c16bc3c2dc07af5c5e999b8e","2021-10-04":"d8567b562fd8d89157cfc852b18fbe707c407c53ab5915d17ab43999510cc064"}
root=Path(sys.argv[1]);raw=(root/"exotic393/private/tape.csv").read_bytes()
assert hashlib.sha256(raw).hexdigest()==PIN
d,amb=parse(raw);assert not amb
hs=np.array(sorted(d));at=np.array([d[h] for h in hs])/1000
assert np.all(np.diff(at)>=0)
out={}
for week,pin in PINS.items():
 b=(root/"input-world/johoe-panel-20261211"/(week+".jsonp")).read_bytes();assert hashlib.sha256(b).hexdigest()==pin
 z=json.loads(re.fullmatch(r'call\((.*)\);?\s*',b.decode(),re.S)[1])
 ts=np.array([q[0] for q in z]);v=np.array([q[2] for q in z]);q0=v.sum(1);q1=v[:,28:].sum(1)
 cand=np.flatnonzero((at>=ts[0])&(at<=ts[-1]));single=0;refill=0;down=0;growth=[];clockReject=0
 for i in cand:
    if i==0 or i+1==len(at) or hs[i-1]+1!=hs[i] or hs[i]+1!=hs[i+1]:clockReject+=1;continue
    a=at[i];j=np.searchsorted(ts,a,side="left")-1;k=np.searchsorted(ts,a+60,side="left")
    if j<0 or k==len(ts) or a-ts[j]>720 or ts[k]-a>720 or at[i-1]>=ts[j] or at[i+1]<=ts[k]:continue
    single+=1;down+=q0[k]<q0[j]
    l=np.searchsorted(ts,a+1200,side="left")
    if l==len(ts) or ts[l]-a>1800 or at[i+1]<=ts[l] or q0[k]>=q0[j]:continue
    refill+=1;growth.append([q0[l]>q0[k],q1[l]>q1[k]])
 out[week]=dict(seen_blocks=int(len(cand)),neighbor_height_reject=clockReject,isolated_pre_post=single,total_queue_falls=int(down),clean_twenty_min=refill,total_refills=sum(int(x) for x,y in growth),high_refills=sum(int(y) for x,y in growth),opposite_refills=sum(int(x!=y) for x,y in growth))
print(json.dumps(dict(arrival_pin=PIN,coverage_epoch=[float(at[0]),float(at[-1])],weeks=out),sort_keys=True,indent=2))
