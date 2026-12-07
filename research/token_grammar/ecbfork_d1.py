"""Small fixed cohort of ECB decision pages; never infer effective timing."""
from datetime import date, timedelta
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import unicodedata

PROTOCOL="1afcd3119ca9946853a55731578aff5f8c173316"
SOURCES={
    "unchanged":("2019/html/ecb.mp190307~7d8a9d2665.en.html","7 March 2019",["-0.40%","TLTRO-III","remain unchanged"]),
    "cut":("2019/html/ecb.mp190912~08de50b4d2.en.html","12 September 2019",["10 basis points","-0.50%","€20 billion","monthly pace","1 November"]),
    "pepp":("2020/html/ecb.pr200318_1~3949d6f266.en.html","18 March 2020",["€750 billion","overall envelope","Pandemic Emergency Purchase Programme"]),
    "extension":("2020/html/ecb.mp200604~a307d3429c.en.html","4 June 2020",["€600 billion","€1,350 billion","increased"]),
}
BULLETIN="https://www.ecb.europa.eu/press/economic-bulletin/focus/2019/html/ecb.ebbox201908_03~d90c7a4cbe.en.html"
BASE="https://www.ecb.europa.eu/press/pr/date/"

class Plain(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts=[]
        self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag in ("script","style"): self.skip+=1
    def handle_endtag(self,tag):
        if tag in ("script","style"): self.skip=max(0,self.skip-1)
    def handle_data(self,data):
        if self.skip==0: self.parts.append(data)

def body(raw):
    if not 0<len(raw)<=393216: raise ValueError("unexpected page size")
    p=Plain(); p.feed(raw.decode("utf-8"))
    return " ".join(unicodedata.normalize("NFKC"," ".join(p.parts)).replace("−","-").split())

def validated(s,d,w):
    if not re.search(r"(?<![0-9])"+re.escape(d)+r"(?![0-9])",s) or not all(x.casefold() in s.casefold() for x in w):
        raise ValueError(f"edition or unit differs: {d}")

def check():
    validated("4 June 2020 €600 billion","4 June 2020",["€600 billion"])
    for s in ("14 June 2020 €600 billion","4 June 2020 €600"):
        try: validated(s,"4 June 2020",["€600 billion"])
        except ValueError: pass
        else: raise AssertionError("incorrectly valid")

def run(out):
    check()
    root=out.parent/"private"
    sha={}
    for key,(url,d,w) in SOURCES.items():
        raw=(root/f"{key}.html").read_bytes()
        validated(body(raw),d,w)
        sha[key]=dict(url=BASE+url,sha256=sha256(raw).hexdigest(),bytes=len(raw))
    raw=(root/"bulletin.html").read_bytes()
    s=body(raw)
    validated(s,"12 September 2019",["effective from 18 September","-0.50%"])
    sha["bulletin"]=dict(url=BULLETIN,sha256=sha256(raw).hexdigest(),bytes=len(raw))
    dates=[date.fromisoformat(d) for d in ("2019-03-07","2019-09-12","2020-03-18","2020-06-04")]
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                sources=sha,first_simulated_origin_utc=[str(d+timedelta(days=2))+"T00:00Z" for d in dates],
                deposit_cut_bp=-10,deposit_effect_calendar_days=6,app_start_calendar_days=(date(2019,11,1)-dates[1]).days,
                app_annualization_not_used=True,app_rate_eur_bn_per_month=20,pepp_initial_eur_bn=750,
                pepp_extension_eur_bn=600,pepp_new_eur_bn=1350,market_fit=False)
if __name__=="__main__":
    if sys.argv[1]=="urls":
        for key,(url,_,_) in SOURCES.items(): print(key,BASE+url)
        print("bulletin",BULLETIN)
    else:
        o=Path(sys.argv[1]); o.write_text(json.dumps(run(o),sort_keys=True,indent=2)+"\n")
