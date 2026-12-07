"""Pack equal-precision factor and vocabulary encodings, with real round trips."""
from collections import Counter
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import struct
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.factortoken_h1 import scan
from research.token_grammar.factorphrase_d1 import join

PROTOCOL="e1b64b5e37b36244ea8f55e396ea28804cb9b42f"
WIDTH=(2,2,3,3,3,3)

def ratios(w):
    z=w.copy()
    z[...,0]+=1
    z[...,1]=4*z[...,1]-2
    z[...,2]=(z[...,2]+1)/2
    assert (z[...,0:2]>=0).all() and (z[...,0:2]<=2).all()
    assert (z[...,2:]>=-1e-10).all() and (z[...,2:]<=1+1e-10).all()
    z[...,2:]*=7
    enc=np.rint(z).astype(int)
    q=enc.copy().astype(float)
    q[...,0]-=1
    q[...,1]=(q[...,1]+2)/4
    q[...,2:]/=7
    q[...,2]=2*q[...,2]-1
    code=np.zeros(enc.shape[:-1],dtype=int)
    for i,b in enumerate(WIDTH): code=(code<<b)|enc[...,i]
    return code,np.abs(q-w)

def top(c):
    m=Counter(c.ravel().tolist())
    return sorted(m,key=lambda k:(-m[k],k))[:64]

def pack(c,age,ok,start,vocab=None):
    n=len(age); rows=iter(c)
    assert c.shape==(int(ok.sum()),8) and np.all((age>=0)&(age<=3))
    head=struct.pack(">II",start,n)
    prefix=[]
    lookup={}
    if vocab is not None:
        head+=struct.pack(">H",len(vocab))+(struct.pack(">"+"H"*len(vocab),*vocab) if vocab else b"")
        lookup={k:i for i,k in enumerate(vocab)}
    for j in range(n):
        prefix.append(str(int(ok[j])))
        if not ok[j]: continue
        prefix.append(format(age[j],"02b"))
        for k in next(rows):
            if vocab is None: prefix.append(format(k,"016b"))
            elif k in lookup: prefix.append("0"+format(lookup[k],"06b"))
            else: prefix.append("1"+format(k,"016b"))
    seq="".join(prefix)
    seq+="0"*((-len(seq))%8)
    return head+bytes(int(seq[i:i+8],2) for i in range(0,len(seq),8))

def unpack(raw,coded=False):
    a,n=struct.unpack_from(">II",raw)
    j=8; vocab=()
    if coded:
        k=struct.unpack_from(">H",raw,j)[0];j+=2
        vocab=struct.unpack_from(">"+"H"*k,raw,j);j+=2*k
    s="".join(format(b,"08b") for b in raw[j:])
    j=0
    def take(k):
        nonlocal j
        z=int(s[j:j+k],2);j+=k
        return z
    codes=[];age=[];ok=[]
    for i in range(n):
        present=bool(take(1));ok.append(present)
        if present:
            age.append(take(2))
            codes.append([(take(16) if take(1) else vocab[take(6)]) if coded else take(16) for _ in range(8)])
        else: age.append(0)
    assert len(s)-j<8 and "1" not in s[j:]
    return np.array(codes),np.array(age),np.array(ok),a

def check():
    w=np.tile([1,.75,.9,.95,1.,.51],(1,8,1))
    w2=w.copy();w2[...,5]+=.001
    c,_=ratios(w)
    np.testing.assert_array_equal(c,ratios(w2)[0])
    for v in (None,[int(c[0,0])+1],[int(c[0,0])]):
        a,age,ok,origin=unpack(pack(c,np.array([2,0]),np.array([True,False]),17,v),v is not None)
        assert origin==17
        np.testing.assert_array_equal(age,[2,0]);np.testing.assert_array_equal(ok,[True,False]);np.testing.assert_array_equal(a,c)

def days(year):
    e=date(1970,1,1)
    return np.arange((date(year,1,1)-e).days,(date(year,4,1)-e).days)

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1)
    fit,ev=days(2017),days(2021)
    keep=ht<=ev[-1]*tr.DAY
    ht,hx=ht[keep],hx[keep]
    r=np.round(np.log(hx[:,3]/hx[:,0]),12)
    model={}
    packs={key:scan(ht,r,hx[:,4],on) for key,on in (("fixed",False),("adaptive",True))}
    train={name:join(ht,p,fit*tr.DAY) for name,p in packs.items()}
    tests={name:join(ht,p,ev*tr.DAY) for name,p in packs.items()}
    tr_ok=np.logical_and.reduce([k for _,_,k in train.values()])
    ok=np.logical_and.reduce([k for _,_,k in tests.values()])
    for name in packs:
        w,age,_=tests[name]
        c,err=ratios(w[ok]); v=top(ratios(train[name][0][tr_ok])[0])
        age=np.where(ok,age,0).astype(int)
        amounts={}
        for key,d in (("factor",None),("dictionary",v)):
            b=pack(c,age,ok,int(ev[0]),d)
            dc,da,dk,do=unpack(b,d is not None)
            assert do==ev[0]
            for u,z in zip((dc,da,dk),(c,age,ok)): np.testing.assert_array_equal(u,z)
            amounts[key]=dict(bits_per_calendar_day=len(b)*8/len(ev),bytes_including_table_mask_header=len(b),
                               private_stream_sha256=sha256(b).hexdigest())
        model[name]=dict(encodings=amounts,table_entries=len(v),table_coverage=float(np.isin(c,v).mean()),
                         field_mean_absolute_error=err.mean((0,1)).tolist(),
                         field_max_absolute_error=np.max(err,axis=(0,1)).tolist())
    out.write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        source_h1_sha256=tr.SOURCE,eligible_train=int(tr_ok.sum()),calendar_train=len(fit),
        eligible_test=int(ok.sum()),calendar_test=len(ev),cutters=model,market_fit=False),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
