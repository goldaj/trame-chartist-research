"""Conservatively qualify only unaffected Table 1 fields of annotated BLS reissues."""
import json,re,sys
from pathlib import Path
from datetime import datetime,timedelta
from decimal import Decimal
from hashlib import sha256
from zoneinfo import ZoneInfo
import numpy as np
from research.trame_parallel.world_cpi_leader import read,adjacent,models,CATS,PIN,extract,glyph
STEMS=(
 ("02132019","2019-02-13","JANUARY 2019","2019-02-13","19-0241","0","following sentence","b0aaa0bbdc1584addd6e2034496bbb630da596f4124c8dc281ccb5b3f52606bb"),
 ("01132021","2021-01-13","DECEMBER 2020","2021-01-19","21-0024",".4","tables 2 and 6","028f285f262d6cbaaa85cb5e4cadab1ed041ab45eab9cef0ba23a3d2fefbc159"),
 ("02102021","2021-02-10","JANUARY 2021","2021-02-11","21-0226",".3","tables 2 and 6","a8e4adb6534f2932f8d5c99d69f0270e634d332d296386b53f624032909a2f4d"),
 ("12102021","2021-12-10","NOVEMBER 2021","2021-12-10","21-2101",".8","following sentence","00a8592e86aaa8dce0e4d8d01a35526e1cb2a47e465a8b4cbe24cce328e0756d"),
)

def evaluate(data):
    rows=[(c[0].year,c[2],b[1],b[2],a[2]) for a,b,c in zip(data,data[1:],data[2:])
          if adjacent(a[0],b[0]) and adjacent(b[0],c[0])]
    t,y,h,z,z0=np.array(rows).T
    train,test=t<2021,t==2021
    assert train.sum()==46 and test.sum()==12
    p=models(y,h,z,z0,train)
    alt=y.copy();alt[test]=(y[test]+1)%4
    for k,m in models(alt,h,z,z0,train).items():
        np.testing.assert_array_equal(m,p[k])
    return {"train":int(train.sum()),"test":int(test.sum()),
            "scores":{k:{"bits":float(-np.log2(v[test][np.arange(test.sum()),y[test]]).mean()),
                         "exact":int((v[test].argmax(1)==y[test]).sum())} for k,v in p.items()}}

def run(folder):
    data=read(Path("printtime_sources"));meta=[]
    for stem,initial,obs,reissue,id_,headline,scope,pin in STEMS:
        b=(folder/(stem+".htm")).read_bytes();assert sha256(b).hexdigest()==pin
        x=b.decode("utf-8","replace")
        a=x.index("Transmission of material")
        header=re.sub(r"\s+"," ",x[a:a+1800])
        date=lambda s:datetime.fromisoformat(s).strftime("%B %d, %Y").replace(" 0"," ")
        assert date(initial) in header and obs in header and id_ in header and '8:30 a.m.' in header
        note=re.search(r"\(NOTE: This news release was reissued (.*?)\)\s+The Consumer Price Index",header)
        assert note and date(reissue) in note[1] and scope in note[1]
        assert "table 1" not in note[1].lower()
        h=Decimal(headline)
        v=glyph(extract(x,h));assert v["dominant"] in CATS
        release=datetime.fromisoformat(initial).replace(tzinfo=ZoneInfo("America/New_York"),hour=10)
        gate0=(datetime.fromisoformat(reissue)+timedelta(days=1)).replace(tzinfo=ZoneInfo("America/New_York"))
        assert gate0>release
        g=gate0.astimezone(ZoneInfo("UTC"))
        data.append((g,int(h>0)-int(h<0)+1,CATS.index(v["dominant"])))
        meta.append({"url":f"https://www.bls.gov/news.release/archives/cpi_{stem}.htm","sha256":pin,
                     "observed_month":obs,"initial_date":initial,"reissue_date":reissue,
                     "reissue_scope":scope,"release_id":id_,"admissible_UTC":g.isoformat()})
    data.sort();assert len(data)==60 and len({(x.year,x.month) for x,_,_ in data})==60 and data[-1][0].year<2022
    print(json.dumps({"editions":len(data),"reissues":meta,**evaluate(data),"previous_manifest_sha256":PIN},sort_keys=True,indent=2))
if __name__=="__main__":run(Path(sys.argv[1]))
