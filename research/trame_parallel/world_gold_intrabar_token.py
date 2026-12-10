"""Use observed or previous OHLC to forecast a common next-gold target."""
import csv,io,json,sys,zipfile
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.goldnumeraire_803_719 import load
from research.trame_parallel.world_failure_budget import PINS

def run(path):
    assert sha256(path.read_bytes()).hexdigest()==PINS[0][3]
    with np.load(path,allow_pickle=False) as d:
        t=d['t'].astype('datetime64[s]')
        upd=d['PAXGUSDT_mask']==2
        yclose=(d['PAXGUSDT_payload']%3).astype(int)
    assert t.max()<np.datetime64('2022-01-01')
    src=Path('gold803/source');labels,pins,_,_,_=load(src)
    z={}
    for month,h in pins.items():
        assert month<'2022'
        fn='PAXGUSDT-1h-'+month
        raw=(src/(fn+'.zip')).read_bytes();assert sha256(raw).hexdigest()==h
        with zipfile.ZipFile(io.BytesIO(raw)) as f:
            for a in csv.reader(io.StringIO(f.read(fn+'.csv').decode('ascii'))):
                stamp=int(a[6])//1000+1
                if stamp not in labels:continue
                q=np.rint(np.array(a[1:5],float)*10**8).astype(np.int64)
                z[stamp]=q
    now=[];codes=[];targets=[]
    for i in np.flatnonzero(upd):
        stamp=int(t[i].astype(int))-3*3600
        if not (stamp-3600 in z and stamp-7200 in z):continue
        cur=z[stamp];prior=z[stamp-3600];old=z[stamp-7200]
        tri=lambda f:int(np.sign(f)+1)
        assert yclose[i]==tri(cur[3]-prior[3])
        codes.append([tri(prior[3]-old[3]),tri(prior[3]-prior[0]),tri(2*prior[3]-prior[1]-prior[2])])
        targets.append([int(yclose[i]),tri(cur[3]-cur[0])])
        now.append(t[i])
    t=np.array(now);x=np.array(codes);ys=np.array(targets)
    # Detecting the historical shift used this same evaluation period; exploratory only.
    cut=np.datetime64('2021-07-01')
    tr=t+np.timedelta64(1,'h')<cut
    te=t>=np.datetime64('2021-09-01')
    pre=(t>=cut)&(t<np.datetime64('2021-08-28'))
    arms={"uncond":np.zeros(len(t),int),"old_close": x[:,0],"old_body":x[:,1],
          "tail":x[:,2],"close_tail":3*x[:,0]+x[:,2],"body_tail":3*x[:,1]+x[:,2]}
    scores={}
    for key,y in zip(('close','body'),ys.T):
        counts=np.bincount(y[tr],minlength=3)+.5
        pri=counts/counts.sum()
        v={}
        for tag,g in arms.items():
            f=np.zeros((9,3));np.add.at(f,(g[tr],y[tr]),1)
            p=(f+12*pri)/(f.sum(1,keepdims=True)+12)
            w=p[g]
            def score(m):
                return dict(n=int(m.sum()),hits=int((w[m].argmax(1)==y[m]).sum()),bits=float(-np.log2(w[m,y[m]]).mean()))
            v[tag]=dict(fine=score(pre),coarse=score(te))
        scores[key]=v
    return dict(train=int(tr.sum()),fields=scores)

if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
