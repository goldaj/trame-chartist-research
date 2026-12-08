"""Audit archival Bitcoin header clocks around height 630000, not network arrival."""
import argparse,json,re,subprocess
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
P="ca713655e72e8b70c9f841faaa7119a109bb3ba8"
BASE="https://blockstream.info/api/blocks/"
def digest(x):return sha256(x).hexdigest()
def utc(x):return datetime.fromtimestamp(x,timezone.utc).isoformat()
def run(root,fetch):
    blocks={};pins={};http={}
    for end in (630004,630014):
        f=root/(str(end)+".json");m=root/(str(end)+".http");url=BASE+str(end)
        if fetch:
            p=subprocess.run(["curl","-sSL","--max-filesize","262144","--max-time","8",
                "-o",str(f),"-w","%{http_code} %{content_type} %{url_effective}\n",url],capture_output=True,check=True)
            m.write_bytes(p.stdout)
        meta=m.read_text().split();status,ct,final=meta[0],meta[1],meta[-1];raw=f.read_bytes()
        http[str(end)]=dict(code=status,type=ct,url=final)
        pins[str(end)]=digest(raw)
        if status!="200":continue
        assert ct.startswith("application/json") and final==url and 0<len(raw)<262144
        rows=json.loads(raw);assert [v["height"] for v in rows]==list(range(end,end-10,-1))
        for b in rows:
            h=b["height"];assert h not in blocks
            assert all(re.fullmatch(r"[a-f0-9]{64}",b[k]) for k in ("id","previousblockhash"))
            assert all(isinstance(b[k],int) and 1577836800<b[k]<1609459200 for k in ("timestamp","mediantime"))
            blocks[h]=b
    base=dict(protocol=P,implementation_sha256=digest(Path(__file__).read_bytes()),capture_sha256=pins,
              http=http,fit=False,first_seen_measured=False,blocks=len(blocks))
    if len(blocks)!=20:return {**base,"complete":False}
    assert sorted(blocks)==list(range(629995,630015))
    assert all(blocks[i]["previousblockhash"]==blocks[i-1]["id"] for i in range(629996,630015))
    res={}
    for clock in ("timestamp","mediantime"):
        v=[blocks[k][clock] for k in sorted(blocks)]
        res[clock]=dict(backward_steps=sum(y<x for x,y in zip(v,v[1:])),
          equal_steps=sum(y==x for x,y in zip(v,v[1:])),crossing_630000=utc(blocks[630000][clock]),
          six_heights_later=utc(blocks[630006][clock]),
          delta_seconds=blocks[630006][clock]-blocks[630000][clock])
    return {**base,"complete":True,"linked_pairs":19,"clocks":res}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    root=Path("daily406/private");root.mkdir(exist_ok=True,parents=True)
    print(json.dumps(run(root,a.fetch),sort_keys=True,indent=2))
