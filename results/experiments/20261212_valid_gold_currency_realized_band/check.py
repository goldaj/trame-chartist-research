import csv,io,json,zipfile
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import numpy as np
from research.token_grammar.wickchoir import read
from grammar_check import classify,sign

H=3600
LO,HI=1639353600,1639612800
END=1640995200
def run():
    p=Path('../tmp-valid-usdt/usdtusd.json')
    b=p.read_bytes()
    assert sha256(b).hexdigest()=='6f79005b9ad6579f4f5aad9806047176f4331979e866449ab46bac88e206ba60'
    j=json.loads(b)['data']; assert j['pair'].lower().replace('/','')=='usdtusd'
    fx={}
    for r in j['ohlc']:
        o=int(r['timestamp']);assert LO-H<=o<HI and o%H==0
        if LO<=o and F(r['volume'])>0:
            assert o+H not in fx
            fx[o+H]=tuple(F(r[k]) for k in ('low','high','close'))
    p=Path('gold803/source/PAXGUSDT-1h-2021-12.zip')
    c=p.read_bytes();pin=Path(str(p)+'.CHECKSUM').read_text().split()[0]
    assert sha256(c).hexdigest()==pin
    print('PAXG sha',pin)
    gold={}
    with zipfile.ZipFile(io.BytesIO(c)) as z:
        assert len(z.namelist())==1
        for row in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())):
            if row[0].lower() in ('open_time','opentime'):continue
            u,v=int(row[0]),int(row[6]);t=(v+1)//1000
            if LO<t<=HI and v+1==u+H*1000 and F(row[5])>0:
                assert t not in gold
                gold[t]=F(row[4])
    t,a=read('H1',Path('input'),H);k=t<END;t,a=t[k],a[k]
    assert sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    btc={int(tm):F(str(p)) for tm,p in zip(t,a[:,3]) if LO<tm<=HI}
    present=btc.keys()&gold.keys()&fx.keys()
    print('support',list(map(len,(btc,gold,fx,present))))
    n=diff=flip=cert=conflict=unt=0
    for o in sorted(present):
        prev=o-H
        if prev not in present:continue
        x=btc[o]*gold[prev]/(btc[prev]*gold[o])
        l0,h0,c0=fx[prev];l1,h1,c1=fx[o]
        assert l0<=c0<=h0 and l1<=c1<=h1
        a=sign(x);b=sign(x*c0/c1);u=classify(x,l0,h0,l1,h1)
        n+=1;diff+=a!=b;flip+=a*b==-1;cert+=u!=0
        conflict+=u*a==-1;unt+=u==0 and b!=0
        assert not u or u==b
    print('pairs',n,'sign changes',diff,'reversals',flip,'guaranteed',cert,
          'guaranteed vs raw contradictions',conflict,'nonzero close uncertain',unt)
if __name__=='__main__':run()
