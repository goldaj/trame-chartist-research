import os,hashlib,json,sys,subprocess
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
from collections import Counter
import fcntl
HOST='https://api-pub.bitfinex.com/v2/trades/tBTCUSD/hist'
def origins():
    return [datetime(y,m,d,h,tzinfo=timezone.utc) for m in range(1,13) for d in (4,14,24)
        for h in (1,7,13,19) for y in (2019,2020,2021)]
def qualify(raw,s,e):
    a=json.loads(raw,parse_float=Decimal)
    assert isinstance(a,list) and 0<len(a)<10000
    seen=set(); prev=s-1;mins=set()
    for i,t,v,p in a:
        assert isinstance(i,int) and isinstance(t,int) and i not in seen and s<=t<=e and prev<=t and v and p>0
        seen.add(i);mins.add(t//60000);prev=t
    return dict(valid=True,rows=len(a),observed_minutes=len(mins),sha256=hashlib.sha256(raw).hexdigest())
assert len(set(origins()))==432
assert qualify(b'[[1,60000,0.12,35000],[2,60000,-0.01,35000]]',60000,120000)['observed_minutes']==1
def run(folder):
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    with (folder/'lock').open('w') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        journal=folder/'manifest.json'
        R=json.loads(journal.read_text()) if journal.exists() else {}
        if any(v.get('http') in (403,429) for v in R.values()):
            print(json.dumps(dict(paused_rate_or_access=True,attempts=len(R))))
            return
        if len(R)>=12 and sum(v.get('valid',False) for v in list(R.values())[:12])<6:
            print(json.dumps(dict(paused_first12_failure=True,attempts=len(R))))
            return
        new={}
        for o in origins():
            if len(new)==3:break
            key=o.strftime('%Y%m%dT%H')
            if key in R:continue
            s=int(o.timestamp()*1000)-17*60000;e=s+12*60000-1
            q=[('start',s),('end',e),('sort',1),('limit',10000)]
            dst=folder/(key+'.json')
            cmd=['curl','-sS','--max-time','10','--max-filesize','1048576','--get',HOST,'-o',str(dst),'-w','%{http_code} %{size_download}']
            for k,v in q:cmd.extend(['--data-urlencode',f'{k}={v}'])
            row={'valid':False,'state':'started','collected_utc':datetime.now(timezone.utc).isoformat()}
            # Journal first so a suspended run cannot double-fetch the same window.
            R[key]=row;tmp=journal.with_suffix('.tmp');tmp.write_text(json.dumps(R,indent=2));tmp.replace(journal)
            r=subprocess.run(cmd,capture_output=True,text=True,timeout=12);s0=r.stdout.split()
            row.update(dict(http=int(s0[0]) if s0 else 0,bytes=int(s0[1]) if len(s0)>1 else 0,curl=r.returncode,state='checked'))
            if row['http']==200 and r.returncode==0 and dst.exists():
                try:row.update(qualify(dst.read_bytes(),s,e))
                except (ValueError,TypeError,AssertionError,ArithmeticError):row['reason']='invalid_empty_cap_or_timestamp'
            if not row['valid'] and dst.exists():dst.unlink()
            R[key]=row;new[key]=row
            tmp=journal.with_suffix('.tmp');tmp.write_text(json.dumps(R,indent=2));tmp.replace(journal)
            if row['http'] in (403,429):break
            if len(R)==12 and sum(v.get('valid',False) for v in R.values())<6:break
        print(json.dumps(dict(total=len(R),valid=sum(v.get('valid',False) for v in R.values()),
            year_status=Counter(k[:4]+':'+str(v.get('valid')) for k,v in R.items()),lot=new),indent=2))
if __name__=='__main__':run(sys.argv[1])
