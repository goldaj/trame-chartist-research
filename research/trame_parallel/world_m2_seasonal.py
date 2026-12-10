"""Audit seasonal-adjustment aliases across original 2021 H.6 editions."""
from collections import Counter
import json,re,sys
from hashlib import sha256
from pathlib import Path
from lxml import html
from research.token_grammar.m2vintagepanel_h1_908 import DATES,MONTHS,parse

def xyz(w,k,lag):
    z=(w[k]/w[k-lag]-1)*100
    return int(z>.05)-int(z<-.05)
def accel(w,k):
    z=(w[k]/w[k-1]-w[k-1]/w[k-2])*100
    return int(z>.05)-int(z<-.05)

def run(folder):
    c=Counter();pins={};data={}
    p=json.loads((folder/"attempts.json").read_text())
    for d in DATES:
        f=folder/(d+".html")
        if not f.exists() or p[d].get("status")!=200:continue
        raw=f.read_bytes();a,k,t,ex=parse(raw,d)
        tbl=html.fromstring(raw).xpath("//table[@id='t1tg1']")[0]
        b={}
        for row in tbl.xpath(".//tr"):
            cell=[' '.join(x.text_content().split()) for x in row.xpath('./th|./td')]
            if len(cell)!=11:continue
            z=re.fullmatch(r'([A-Za-z]+)\.?\s+(20\d\d)',cell[0])
            if not z:continue
            j=int(z[2])*12+MONTHS.index(z[1].lower()[:3])
            assert float(cell[2].replace(",",""))==a[j]
            n=float(cell[7].replace(",",""));assert n>1000;b[j]=n
        assert set(b)==set(a)
        pins[d]=sha256(raw).hexdigest()
        c["editions"]+=1
        for label,g in (("monthly",lambda w:xyz(w,k,1)),("acceleration",lambda w:accel(w,k)),("annual",lambda w:xyz(w,k,12))):
            a0,b0=g(a),g(b)
            c[label+"_different"]+=a0!=b0;c[label+"_opposite"]+=a0*b0<0
        data[d]={"gate_utc":t.isoformat(),"reference_month":f"{k//12}-{1+k%12:02d}"}
    assert c["editions"]>0
    return dict(counts=c,pins=pins,data=data)
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),sort_keys=True,indent=2))
