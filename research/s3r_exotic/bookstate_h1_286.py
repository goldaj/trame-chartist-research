"""Reconstruct one cached minute in receive order without publishing book levels."""
import argparse
from collections import Counter
from decimal import Decimal
import gzip
from hashlib import sha256
import json
from pathlib import Path
from research.s3r_exotic.booktick_h1_285 import MINUTE,ns

PROTOCOL="ae40a579f7e1dcb51cd74464cec00378be7d86bc"
PIN="a2dbf2dc50350d0d582cb2b44942c36d1d499c288a142368e2dbcd09b44119d7"
CHANNEL="diff_order_book_btcusd"


def unpack(blob):
    assert sha256(blob).hexdigest()==PIN
    for line in gzip.decompress(blob).decode().splitlines():
        if line.strip().lower()=="disconnect":
            yield None,{"event":"disconnect"}
        elif line.strip():
            t,_,v=line.partition(" ")
            yield ns(t),json.loads(v)


def replay(rows):
    counts=Counter()
    sides=None
    last=None
    prev_time=None
    for t,msg in rows:
        evt=msg.get("event")
        if evt in ("disconnect","bts:request_reconnect"):
            sides=last=None;counts["disconnect"]+=1;continue
        if prev_time is not None and t<prev_time:
            sides=last=None;counts["capture_inversion"]+=1;continue
        prev_time=t
        if msg.get("channel")!=CHANNEL:
            sides=last=None;counts["invalid_message"]+=1;continue
        if evt=="bts:subscription_succeeded":
            counts["subscriptions"]+=1;continue
        snap=evt=="snapshot" and msg.get("generated") is True
        if not (snap or evt=="data"):
            sides=last=None;counts["invalid_message"]+=1;continue
        if snap:
            sides=({},{});last=None;counts["explicit_snapshots"]+=1
        else:
            counts["deltas"]+=1
            if sides is None:
                counts["deltas_without_state"]+=1
                continue
        try:
            d=msg["data"]
            parsed=[]
            for key in ("bids","asks"):
                assert isinstance(d[key],list)
                levels={}
                for a in d[key]:
                    assert isinstance(a,list) and len(a)==2
                    p,n=map(Decimal,a)
                    assert p.is_finite() and n.is_finite() and p>0 and n>=0
                    assert p not in levels or levels[p]==n
                    levels[p]=n
                parsed.append(levels)
            for updates,live in zip(parsed,sides):
                for p,n in updates.items():
                    if n==0:
                        counts["zero_updates"]+=1
                        if p in live: counts["existing_levels_removed"]+=1
                        live.pop(p,None)
                    else:
                        live[p]=n
            bid,ask=max(sides[0]),min(sides[1])
            assert bid<ask
        except (ValueError,TypeError,KeyError,AssertionError,ArithmeticError):
            sides=last=None;counts["invalid_book"]+=1;continue
        top=bid,ask,sides[0][bid],sides[1][ask]
        if last is not None:
            counts["best_prices_changed"]+=int(top[:2]!=last[:2])
            counts["best_sizes_changed_at_same_prices"]+=int(top[:2]==last[:2] and top[2:]!=last[2:])
        last=top
        counts["valid_book_states"]+=1
    return counts,last,sides


def slices(rows,cut):
    a=[];b=[]
    for t,msg in rows:
        if t is None:
            a.append((t,msg));b.append((t,msg));break
        if t<=cut: a.append((t,msg))
        recv_selected=t<=cut
        if msg.get("event")=="data":
            micro=msg.get("data",{}).get("microtimestamp")
            if isinstance(micro,(str,int)) and str(micro).isdigit():
                recv_selected=int(micro)*1000<=cut
        if recv_selected:b.append((t,msg))
    return a,b


def check():
    def m(e,b,a,us):
        return dict(channel=CHANNEL,event=e,generated=e=="snapshot",data=dict(bids=b,asks=a,microtimestamp=str(us)))
    snap=m("snapshot",[["9","4"],["8","6"]],[["11","4"]],1)
    delta=m("data",[["9","0"]],[],2)
    future=m("data",[],[["11","7"]],3)
    a,b=slices([(1000,snap),(2000,delta),(4000,future)],3500)
    ca,va,sa=replay(a);cb,vb,sb=replay(b)
    assert ca["existing_levels_removed"]==1 and va[0]==8 and va[:2]==vb[:2] and va[3]!=vb[3]
    counts,v,_=replay([(1000,snap),(2000,{"event":"disconnect"}),(3000,delta)])
    assert counts["deltas_without_state"]==1 and v is None
    assert replay([(1000,snap),(2000,{"event":"disconnect"}),(3000,snap)])[1][0]==9


def run(p,out):
    check()
    rows=list(unpack(p.read_bytes()))
    counts,top,_=replay(rows)
    a,b=slices(rows,ns(MINUTE+"30Z"))
    ca,va,sa=replay(a);cb,vb,sb=replay(b)
    sane=va is not None and vb is not None
    matched=sum(1 for x in a if x in b)
    r=dict(protocol=PROTOCOL,source_sha256=PIN,source_count=len(rows),counts=dict(counts),
      state_at_end_valid=top is not None,received_rows_at_cut=len(a),native_time_rows_at_cut=len(b),
      native_time_only_at_cut=len(b)-matched,receive_only_at_cut=len(a)-matched,
      both_states_valid_at_cut=sane,whether_best_prices_differ=va[:2]!=vb[:2] if sane else None,
      whether_best_sizes_differ=va[2:]!=vb[2:] if sane else None,
      whether_any_book_level_differs=sa!=sb if sane else None,trained=False,
      implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(json.dumps(r,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cache",type=Path,default=Path("booktick_sources/bitstamp-2019-07-01-m0.gz"))
    a=p.parse_args()
    run(a.cache,a.out)
