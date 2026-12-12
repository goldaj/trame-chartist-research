from datetime import date
from pathlib import Path
from hashlib import sha256
import xml.etree.ElementTree as ET
import numpy as np
import sys
def stamp(s):return int(np.datetime64(s,'s').astype(int))
def get(path,prefix,hashval):
    b=path.read_bytes();assert sha256(b).hexdigest()==hashval
    ans={}
    for e in ET.fromstring(b).iter('{http://www.w3.org/2005/Atom}entry'):
        x=next(v for v in e.iter() if v.tag.endswith('}properties'))
        a={v.tag.split('}')[-1]:v.text for v in x}
        day=a['NEW_DATE'][:10];assert day.startswith('2021') and day not in ans
        ans[day]=[round(100*float(a[prefix+str(n)+'YEAR'])) for n in (5,10,30)]
    return ans
def rank(label,a):
    a=(a-a.mean(0))/a.std(0)
    _,s,_=np.linalg.svd(a,full_matrices=False)
    eig=s**2/len(a);ee=eig[eig>1e-14];p=ee/ee.sum()
    print(label,len(a),np.linalg.matrix_rank(a),np.exp(-(p*np.log(p)).sum()),np.round(eig,6))
def main(path):
    n=get(path/'nominal.xml','BC_','879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef')
    r=get(path/'real.xml','TC_','ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004')
    d=sorted(n.keys()&r.keys());assert len(d)==251
    dd=np.array(d[1:])
    a=np.diff([n[u] for u in d],axis=0);b=np.diff([r[u] for u in d],axis=0)
    x=np.c_[a,b,a-b];assert np.array_equal(x[:,:3],x[:,3:6]+x[:,6:])
    active=dd!='2021-12-06';assert active.sum()==249
    t=np.arange(stamp('2021'),stamp('2022'),3600)
    avail=np.array([stamp(v)+30*3600 for v in dd]);idx=np.searchsorted(avail,t,side='right')-1
    k=np.maximum(idx,0);hours=(idx>=0)&active[k]&(t-avail[k]<=96*3600)
    j=idx[hours];ct=np.bincount(j,minlength=len(dd));p=ct/ct.sum()
    print('covered',len(j),len(t),'editions',int((ct>0).sum()),'counts',np.quantile(ct[ct>0],[0,.25,.5,.75,1]))
    print('Kish weighting only',1/(p*p).sum())
    for z,label in ((x[active],'uniform'),(x[j],'hourly')):
        rank(label+' NR',z[:,:6]);rank(label+' NRB',z)
    quarters=(np.array([date.fromisoformat(v).month for v in dd])-1)//3+1
    for q in range(1,5):rank('Q'+str(q),x[active&(quarters==q)])
if __name__=='__main__':main(Path(sys.argv[1]))
