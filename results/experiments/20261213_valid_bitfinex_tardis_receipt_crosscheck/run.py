import re,sys,json,hashlib,statistics
from pathlib import Path
from datetime import datetime
from collections import Counter,defaultdict
from decimal import Decimal
def ld(f,sha):
    b=Path(f).read_bytes();assert hashlib.sha256(b).hexdigest()==sha
    return b.decode()
def stamp(x):
    m=re.fullmatch(r'(.*)\.(\d{1,9})Z',x)
    return int(datetime.fromisoformat(m[1]+'+00:00').timestamp())*10**9+int(m[2].ljust(9,'0'))
def stats(x):
    return [min(x),statistics.median(x),max(x)] if x else None
def run(a,b):
    A=json.loads(ld(a,'185755df63afdbd0e7ec338f5f013a3134c1e9dc0813b157344ed1ce4dd8e41e'),parse_float=Decimal)
    F=ld(b,'5d2873674d4288024c00c8560e351a66f45a9134d4d94b069b8371f2713f48d1')
    start=stamp('2021-07-01T00:43:00.0Z')
    stop=start+600*10**9
    M=60000
    rest={i:(t,q,p) for i,t,q,p in A if start//10**6<=t<stop//10**6}
    content=defaultdict(list)
    for i,k in rest.items():content[k].append(i)
    payload=defaultdict(list);counts=Counter();seen=defaultdict(Counter); differences=defaultdict(Counter)
    for line in F.splitlines():
        if not line:counts['disconnect']+=1;continue
        s,j=line.split(' ',1);x=json.loads(j,parse_float=Decimal);r=stamp(s)
        assert start<=r<stop
        if not isinstance(x,list) or len(x)<5 or x[1] not in ('te','tu'):
            counts['other']+=1;continue
        assert x[-2:]==['trades','BTCUSD']
        k=x[1];i,t,q,p=x[2];val=t,q,p
        if not start//10**6<=t<stop//10**6:
            counts[f'{k}_market_outside']+=1; continue
        counts[k]+=1
        if i in rest and rest[i]==val:
            j=i;counts[f'{k}_exact_id_payload']+=1
        elif k=='te' and i not in rest and len(content[val])==1:
            j=content[val][0];counts['te_unique_content_provisional']+=1
        else:
            counts[f'{k}_unmatched']+=1
            if i not in rest:counts[f'{k}_unmatched_id']+=1
            else:
                changed=''.join(c for c,l,r0 in zip(('T','Q','P'),val,rest[i]) if l!=r0)
                counts[f'{k}_unmatched_fields_{changed}']+=1
                if changed=='T':differences[k][t-rest[i][0]]+=1
            continue
        payload[j,k].append((r,t))
        seen[j][k]+=1
    # Fallback only if exactly one TE candidate for that REST ID.
    dup=sum(c>1 for z in seen.values() for c in z.values())
    match={k:min(v) for k,v in payload.items() if len(v)==1}
    out={};ids={}
    for k in ('te','tu'):
        ids[k]={i for i,typ in match if typ==k}
        q=[(r,t) for (i,typ),(r,t) in match.items() if typ==k]
        out[k]=dict(match=len(q),receipt_minus_market_ns=stats([r-t*10**6 for r,t in q]),
            minute_changes=sum(r//(M*10**6)!=t//M for r,t in q),negative=sum(r<t*10**6 for r,t in q))
    common=ids['te']&ids['tu']; cnt=[match[i,'tu'][0]-match[i,'te'][0] for i in common]
    print(json.dumps(dict(rest=len(rest),messages=dict(counts),time_only_delta_ws_minus_rest_ms=differences,unique_matches=out,both=len(common),
        network_update_delay_ns=stats(cnt),update_earlier=sum(c<0 for c in cnt),same_receive=sum(c==0 for c in cnt),
        matched_unique_union=len(ids['te']|ids['tu']),missing=len(rest)-(len(ids['te']|ids['tu'])),duplicate_trade_type_keys=dup),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
