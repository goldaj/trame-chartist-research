"""Audit page metadata and compute scheduled, not observed, release clocks."""
from datetime import date, datetime, time, timedelta, timezone
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from zoneinfo import ZoneInfo
from research.token_grammar.ecbfork_d1 import SOURCES, body

PROTOCOL="013135a0527ee1fb5160a12d2303aba8f5213a69"
LOCAL=ZoneInfo("Europe/Berlin")
ISO_TIME=r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}"

class Metadata(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.fields=[]
    def handle_starttag(self,tag,attrs):
        p=dict(attrs)
        ident=" ".join(p.get(k,"") or "" for k in ("property","name","itemprop"))
        if tag in ("meta","time") and (tag=="time" or re.search(r"publ|creat|modifi",ident,re.I)):
            val=p.get("content") or p.get("datetime")
            if val: self.fields.append((ident.strip() or "time",val))

def scheduled(d,h=13,m=45,guard=60):
    utc=datetime.combine(d,time(h,m),LOCAL).astimezone(timezone.utc)
    ready=utc+timedelta(minutes=guard)
    if ready.minute or ready.second:
        ready=ready.replace(minute=0,second=0)+timedelta(hours=1)
    return utc,ready

def check():
    w=date(2019,3,7); s=date(2019,9,12)
    assert [scheduled(w)[0].hour,scheduled(w)[1].hour]==[12,14]
    assert [scheduled(s)[0].hour,scheduled(s)[1].hour]==[11,13]
    p=Metadata();p.feed('<meta property="article:published_time" content="2019-03-07"><time datetime="2019-03-07T12:45Z"></time>')
    assert not re.search(ISO_TIME,p.fields[0][1]) and re.search(ISO_TIME,p.fields[1][1])

def main(out):
    check()
    root=Path("daily325/private")
    rows={}
    for key,(_,d,_) in SOURCES.items():
        raw=(root/f"{key}.html").read_bytes()
        doc=raw.decode("utf-8")
        parser=Metadata(); parser.feed(doc)
        fields=parser.fields
        fields+=re.findall(r'"(datePublished|dateCreated|dateModified)"\s*:\s*"([^"]+)"',doc)
        day=datetime.strptime(d,"%d %B %Y").date()
        assert ("article:published_time",str(day)) in fields
        s=body(raw)
        visible=set(re.findall(r"\b(?:[01]?[0-9]|2[0-3]):[0-5][0-9]\s*(?:CET|CEST|UTC)\b",s))
        nominal=None if key=="pepp" else [x.isoformat() for x in scheduled(day)]
        rows[key]=dict(sha256=sha256(raw).hexdigest(),
                       fields=fields,visible_local_clock_mentions=sorted(visible),
                       exact_publication_clock_candidates=[v for k,v in fields if re.search(r"publ|creat",k,re.I)
                                                           and re.search(ISO_TIME,v)],
                       hypothetical_nominal_then_first_hour_with_60min_guard_utc=nominal)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                rows=rows,fit=False)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    main(Path(sys.argv[1]))
