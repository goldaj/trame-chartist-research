import os,re,shutil,time
from pathlib import Path
from hashlib import sha256,md5
from urllib.request import build_opener,Request
from urllib.error import URLError
from previous_input import SameHost,URL,TOTAL
STEP=32*1024**2
PRE='c2777837bc5c9eda4f4746ccfb412baf58f1bc1c6723a1f2ca57b8537bb825a3'
MD='1caff41f82fb18f07826144b9d3f2dee'
def run(folder='quote-cache'):
    path=Path(folder);path.mkdir(mode=0o700,parents=True,exist_ok=True)
    t0=time.monotonic();parts=[]
    for a in range(0,TOTAL,STEP):
        b=min(TOTAL,a+STEP)-1
        f=path/f'{a}-{b}.part';s=f.with_suffix('.sha256')
        if f.exists() and s.exists():
            assert f.stat().st_size==b-a+1 and re.fullmatch('[a-f0-9]{64}',s.read_text().strip())
            parts.append(f);continue
        if time.monotonic()-t0>=40:break
        assert shutil.disk_usage(path).free>(TOTAL-a)+1024**3
        req=Request(URL,headers={'Range':f'bytes={a}-{b}','Accept-Encoding':'identity'})
        tmp=f.with_suffix('.pending'); d=sha256(); off=a
        try:
            with build_opener(SameHost()).open(req,timeout=8) as resp:
                cr=resp.headers.get('Content-Range')
                if resp.status!=206 or cr!=f'bytes {a}-{b}/{TOTAL}':
                    raise ValueError(f'wrong response {resp.status} {cr}')
                with tmp.open('wb') as out:
                    while off<=b:
                        if time.monotonic()-t0>=43:raise TimeoutError('cycle cap')
                        x=resp.read(min(1024**2,b-off+1))
                        if not x:raise EOFError('truncated range')
                        if off==0:
                            assert len(x)==1024**2 and sha256(x).hexdigest()==PRE
                        off+=len(x);d.update(x);out.write(x)
                assert off==b+1
            os.replace(tmp,f);s.write_text(d.hexdigest()+'\n')
            parts.append(f);print('completed',a,b,d.hexdigest())
        except (URLError,TimeoutError,EOFError,AssertionError,ValueError) as e:
            tmp.unlink(missing_ok=True)
            print('not complete',a,b,'bytes received before stop',off-a,type(e).__name__,str(e));break
    received=sum(f.stat().st_size for f in parts)
    print('cached fully received exact ranges',len(parts),'bytes',received,'of',TOTAL)
    if received==TOTAL and time.monotonic()-t0<40:
        total=md5(usedforsecurity=False)
        for f in parts:
            d=sha256()
            with f.open('rb') as stream:
                for x in iter(lambda:stream.read(1024**2),b''):
                    total.update(x);d.update(x)
                    if time.monotonic()-t0>=43:print('checksum paused');return
            assert d.hexdigest()==f.with_suffix('.sha256').read_text().strip()
        assert total.hexdigest()==MD
        print('publisher digest verified',total.hexdigest())
if __name__=='__main__':run()
