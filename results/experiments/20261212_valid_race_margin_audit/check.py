import runpy,sys,json
import numpy as np
_,daily,hour=sys.argv
sys.argv=[daily,hour]
d=runpy.run_path(daily)
sys.argv=[hour]
h=runpy.run_path(hour)
def audit(a,k):
    ev=a["ev"];p=a["p"][ev];w=a["arms"]["hit"][ev];v=a["arms"][k][ev]
    use=(w!=v);p,w,v=p[use],w[use],v[use]
    margin=w-p;delta=v-w
    crossed=(w>p)!=(v>p)
    return dict(n=int(ev.sum()),changed=int(use.sum()),crossed=int(crossed.sum()),toward=int(sum(margin*delta<0)),
        larger=int(sum(abs(delta)>abs(margin))),med_margin=float(np.median(abs(margin))),med_delta=float(np.median(abs(delta))))
print(json.dumps(dict(H1=audit(h,"race"),D1=audit(d,"M1")),sort_keys=True))
