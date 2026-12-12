import csv
from datetime import datetime
from pathlib import Path
from decimal import Decimal
from hashlib import sha256
def read(p,size,h,col):
    b=Path(p).read_bytes()
    assert len(b)==size and sha256(b).hexdigest()==h
    out={}
    for r in csv.DictReader(b.decode('utf-8-sig').splitlines()):
        d=datetime.strptime(r.get('Date',r.get('date')),'%m/%d/%Y').date()
        if d.year!=2020:continue
        x=r[col]
        if x:
            v=Decimal(x)*100
            assert v==int(v) and d not in out
            out[d]=int(v)
    return out
def main():
    n=read('tmp-world-nominal-alias/2020.csv',17912,'edcf1c8be9622f3cd92eb7de1847aefc3977e2118e2ff9af67f46614a5c306a7','10 Yr')
    r=read('rate-treasury-pre2022/method.csv',47599,'d1111ffb985ea76a3291f0f006cca652c8f8126811e932182b507e2ce86f695d','real_hs_cmt_10yr')
    overlap={d for d in n if d.month>=10}
    same=sorted(overlap&r.keys())
    print('nominal 2020',len(n),'Q4 nominal',len(overlap),'Q4 real',len(r),
          'same',len(same),'unmatched',len(overlap^r.keys()),'gaps >4 d',sum((b-a).days>4 for a,b in zip(same,same[1:])))
if __name__=='__main__':main()
