"""Diagnose a single historical replay invalidation without outputting price levels."""
import argparse
from hashlib import sha256
import inspect
import json
from pathlib import Path
import sys
from research.s3r_exotic.booktick_h1_285 import ns
from research.s3r_exotic import bookstate_h1_286 as state
from research.s3r_exotic.bookreplay_h1_288 import records

PROTOCOL="1851b7f5ac8c44bf68066719f9b783a45e19f472"
PIN="e8c4c770b803684093c44a62861c7950e96a6493620697f76cc3676d181115e9"
UPSTREAM="ca3276f497d02d1c0635bebd8b507ce274975afbfca5d1200f995a9cca79aa97"
START=ns("2021-07-01T00:00:00Z")


def audit(rows,start):
    fn=state.replay
    source,num=inspect.getsourcelines(fn)
    faults=[]
    def trace(f,event,val):
        if f.f_code is not fn.__code__:
            return None
        if event=="exception":
            statement=source[f.f_lineno-num].strip()
            loc=f.f_locals
            if statement=="assert bid<ask":
                label="locked_best_price" if loc["bid"]==loc["ask"] else "crossed_best_prices"
            elif "assert p not in levels" in statement:
                label="conflicting_same_side_level"
            elif statement=="bid,ask=max(sides[0]),min(sides[1])":
                label="empty_side" if not all(loc["sides"]) else "unexpected_best_lookup"
            elif val[0] in (TypeError,KeyError,ValueError,AssertionError,ArithmeticError) or issubclass(val[0],ArithmeticError):
                label="schema_or_decimal"
            else:
                label="other"
            t=loc.get("t")
            bucket=int((t-start)//(10*10**9)) if t is not None else None
            faults.append(dict(cause=label,bucket_seconds=None if bucket is None else [10*bucket,10*(bucket+1)]))
        return trace
    old=sys.gettrace()
    try:
        sys.settrace(trace)
        counts,top,_=fn(rows)
    finally:
        sys.settrace(old)
    assert len(faults)==counts["invalid_book"]
    return dict(counts=dict(counts),faults=faults,end_valid=top is not None)


def check():
    def m(e,b,a): return dict(channel=state.CHANNEL,event=e,generated=e=="snapshot",data=dict(bids=b,asks=a))
    snap=m("snapshot",[["9","4"]],[["11","4"]])
    for cause,e in (
       ("crossed_best_prices",m("data",[["12","4"]],[])),
       ("locked_best_price",m("data",[["11","4"]],[])),
       ("conflicting_same_side_level",m("data",[["10","4"],["10","7"]],[])),
       ("empty_side",m("data",[["9","0"]],[])),
    ):
        r=audit([(0,snap),(11*10**9,e)],0)
        assert r["faults"]==[dict(cause=cause,bucket_seconds=[10,20])] and not r["end_valid"]


def run(cache,out):
    assert sha256(Path(state.__file__).read_bytes()).hexdigest()==UPSTREAM
    check()
    raw=cache.read_bytes()
    assert sha256(raw).hexdigest()==PIN
    rows,_=records(raw,START)
    result=audit(rows,START)
    result.update(protocol=PROTOCOL,source_sha256=PIN,parser_sha256=UPSTREAM,trained=False,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps(result,sort_keys=True))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--cache",type=Path,default=Path("booktick_sources/bitstamp-2021-07-01-m0.gz"))
    a=p.parse_args()
    run(a.cache,a.out)
