import os,time,shutil
from pathlib import Path
from hashlib import sha256
from urllib.request import build_opener,Request
from urllib.error import URLError
from previous_input import SameHost,URL,TOTAL
from verify_input import Piece,assemble
START=234881024
STEP=8*1024**2
STOP=START+4*STEP
def run():
    target=Path('quote-cache');target.mkdir(mode=0o700,parents=True,exist_ok=True)
    split=target/'subranges';split.mkdir(mode=0o700,exist_ok=True)
    assert shutil.disk_usage(target).free>TOTAL-START+1024**3
    assert (target/f'{START-4*STEP}-{START-1}.part').stat().st_size==4*STEP
    if (target/f'{START}-{STOP-1}.part').exists():
        print('target range already present; do not overwrite');return
    keys=[];t0=time.monotonic()
    for a in range(START,STOP,STEP):
        b=a+STEP;f=split/f'{a}-{b-1}.sub';s=f.with_suffix('.sha256')
        if not (f.exists() and s.exists()):
            if time.monotonic()-t0>=40:break
            req=Request(URL,headers={'Range':f'bytes={a}-{b-1}','Accept-Encoding':'identity'})
            try:
                with build_opener(SameHost()).open(req,timeout=8) as resp:
                    cr=resp.headers.get('Content-Range')
                    assert resp.status==206 and cr==f'bytes {a}-{b-1}/{TOTAL}', (resp.status,cr)
                    data=bytearray()
                    while len(data)<STEP:
                        if time.monotonic()-t0>=43:raise TimeoutError('cycle cap')
                        buf=resp.read(min(1024**2,STEP-len(data)))
                        if not buf:raise EOFError('truncated')
                        data.extend(buf)
                assert len(data)==STEP
                p=f.with_suffix('.pending');p.write_bytes(data);os.replace(p,f)
                s.write_text(sha256(data).hexdigest()+'\n')
                print('subrange finished',a,b-1,s.read_text().strip())
            except (URLError,TimeoutError,EOFError,AssertionError,ValueError) as e:
                print('subrange stopped',a,b-1,type(e).__name__,str(e));break
        keys.append(Piece(a,b,206,f'bytes {a}-{b-1}/{TOTAL}',f.read_bytes(),s.read_text().strip()))
    print('complete subranges',len(keys),'verified local bytes',sum(len(p.body) for p in keys))
    if len(keys)==4:
        data,d=assemble(keys,START,STOP,TOTAL)
        f=target/f'{START}-{STOP-1}.part'
        p=f.with_suffix('.pending');p.write_bytes(data);os.replace(p,f)
        f.with_suffix('.sha256').write_text(d+'\n')
        for q in split.glob('*.sub'):
            q.unlink();q.with_suffix('.sha256').unlink()
        print('logical range fully verified',START,STOP-1,d)
if __name__=='__main__':run()
