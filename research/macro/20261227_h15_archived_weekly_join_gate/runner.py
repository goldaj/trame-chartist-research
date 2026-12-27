from html.parser import HTMLParser
class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.rows=[];self.row=None;self.cell=None;self.title_text="";self.title=False
    def handle_starttag(self,tag,attrs):
        if tag=="title":self.title=True
        if tag=="tr":self.row=[]
        if tag in ("td","th") and self.row is not None:self.cell=[]
    def handle_data(self,data):
        if self.title:self.title_text+=data
        if self.cell is not None:self.cell.append(data)
    def handle_endtag(self,tag):
        if tag=="title":self.title=False
        if tag in ("td","th") and self.cell is not None and self.row is not None:
            self.row.append(" ".join(" ".join(self.cell).split()));self.cell=None
        if tag=="tr" and self.row is not None:
            self.rows.append(self.row);self.cell=None;self.row=None

import hashlib,json,sys,xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime,date
from decimal import Decimal
DATES=["20150105","20150406","20150706","20151005","20160104","20160404","20160705","20161003"]
NH={"2014":"61e61a0224de926642eceedfba541c91e3b8fbad8c13a3e9263948d9e9ab5ef3","2015":"ad46fbd9535e09927775e6cdfe6dc9e871fe911a21e5ba4549a272e9beec0f6b","2016":"a642d27190edc3300d129e7d438f89aaadb8e710b2f19f5a67d4f41be7af81f1"}
RH={"2014":"b0f8294ba44b960432cc24f12dc3a4de5da641a7afc10f6aceb2ac6c7c85e344","2015":"64cf48685d41c5ebc8292862cb6b291f9da19bbe497ff13f878c61e4823194e1","2016":"88dc26cb5fe76e60ff2c53ab2b0f06621e5c0f079f1e4b3bbe8f205c7ba56a29"}
def xml(root,field,expected):
    out={}
    for year,h in expected.items():
        raw=(Path(root)/(year+".xml")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h
        for e in ET.fromstring(raw).iter():
            if not e.tag.endswith("}properties"):continue
            d={x.tag.split("}")[-1]:x.text for x in e}
            day=date.fromisoformat(d["NEW_DATE"][:10]);assert day not in out
            out[day]=Decimal(d[field])*100
    return out
def run(root,nom,real):
    n=xml(nom,"BC_10YEAR",NH);r=xml(real,"TC_10YEAR",RH);result=[]
    for stamp in DATES:
        f=Path(root)/(stamp+".html")
        if not f.exists():result.append({"release":stamp,"status":"unavailable"});continue
        raw=f.read_bytes();p=Parser();p.feed(raw.decode("utf-8",errors="replace"));day=datetime.strptime(stamp,"%Y%m%d").date()
        assert datetime.strptime(p.title_text.strip().split("--")[-1].strip(),"%B %d, %Y").date()==day
        header=next(a for a in p.rows if a and a[0]=="Instruments");assert header[6]=="Week Ending"
        dates=[datetime.strptime(v.rstrip("*"),"%Y %b %d").date() for v in header[1:6]]
        assert len(dates)==5 and all(0<(day-d).days<=14 and d.weekday()<5 for d in dates)
        i=next(i for i,a in enumerate(p.rows) if a and a[0]=="Treasury constant maturities");j=next(i for i,a in enumerate(p.rows) if a and a[0].startswith("Inflation indexed"))
        assert i<j
        a=next(v for v in p.rows[i:j] if v and v[0]=="10-year");b=next(v for v in p.rows[j:] if v and v[0]=="10-year");assert len(a)==9 and len(b)==9
        counts={"nominal":{"matched":0,"same":0,"different":0,"missing_release":0,"missing_xml":0},"real":{"matched":0,"same":0,"different":0,"missing_release":0,"missing_xml":0},"joint":{"matched":0,"same":0,"different":0},"missing_both_dates":[],"delays_days":[]}
        for d,aa,bb in zip(dates,a[1:6],b[1:6]):
            vals=[]
            for key,v,ref in [("nominal",aa,n),("real",bb,r)]:
                c=counts[key]
                if v.lower() in ["","n.a.","na","n/a"]:
                    c["missing_release"]+=1;vals.append(None);continue
                out=Decimal(v)*100;assert out==int(out)
                if d not in ref:c["missing_xml"]+=1;vals.append(None);continue
                c["matched"]+=1;c["same" if out==ref[d] else "different"]+=1;vals.append((out,ref[d]))
            if all(v is not None for v in vals):
                u,w=vals;counts["joint"]["matched"]+=1;counts["joint"]["same" if u[0]-w[0]==u[1]-w[1] else "different"]+=1;counts["delays_days"].append((day-d).days)
            elif aa=="" and bb=="":counts["missing_both_dates"].append(d.isoformat())
        result.append({"release":stamp,"status":"read","sha256":hashlib.sha256(raw).hexdigest(),**counts})
    return {"results":result,"nominal_xml_hashes":NH,"real_xml_hashes":RH,"first_actual_receipt_proven":False}
if __name__=="__main__":print(json.dumps(run(*sys.argv[1:]),sort_keys=True,indent=2))
