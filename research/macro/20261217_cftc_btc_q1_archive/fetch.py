"""A bounded public CFTC-source audit, using standard library only."""
import datetime as dt, hashlib, json, re, sys, time
from html import unescape
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError

def qualify(raw, requested):
    source = unescape(raw.decode("latin-1")).replace("\r", "")
    blocks = re.findall(r"^\s*BITCOIN - CHICAGO MERCANTILE EXCHANGE\s+Code-133741\s*\n(.*?)(?=\n\s*\n\s*\n|\n\* \* \*)", source, re.M | re.S)
    assert len(blocks) == 1, "expected one standard, not micro or other exchange contract"
    b = blocks[0]
    asof = dt.datetime.strptime(re.search(r"FUTURES ONLY POSITIONS AS OF (\d\d/\d\d/\d\d)", b)[1], "%m/%d/%y").date()
    assert asof == requested
    assert re.search(r"\(5 Bitcoins\)", b)
    oi = int(re.search(r"OPEN INTEREST:\s*([\d,]+)", b)[1].replace(",", ""))
    assert oi>0 and "NON-COMMERCIAL" in b and "SPREADS" in b
    s = re.search(r"^\s*COMMITMENTS\s*\n\s*([0-9, \t]+)$", b, re.M)[1]
    L,S,P,CL,CS,RL,RS,NL,NS = [int(x.replace(",","")) for x in s.split()]
    assert L+P+CL==RL and S+P+CS==RS and RL+NL==oi and RS+NS==oi
    footer, = re.findall(r"\bUpdated ([A-Za-z]+ \d{1,2}, \d{4})", source)
    pub = dt.datetime.strptime(footer,"%B %d, %Y").date()
    assert pub >= asof and pub.year==2021
    return dict(observation=asof.isoformat(),archive_footer=pub.isoformat(),lag_days=(pub-asof).days,
                open_interest=oi,noncommercial_long=L,noncommercial_short=S,
                imbalance=(L-S)/oi,raw_sha256=hashlib.sha256(raw).hexdigest())

def run(folder):
    folder.mkdir(exist_ok=True,parents=True)
    records=[]
    for i in range(13):
        date=dt.date(2021,1,5)+dt.timedelta(days=i*7)
        url=f"https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/deacmesf{date:%m%d%y}.htm"
        dest=folder/(date.isoformat()+".html")
        row={"requested":date.isoformat(),"url":url}
        stop=False
        try:
            if not dest.exists():
                with urlopen(url,timeout=6) as response:
                    raw=response.read(100001)
                assert len(raw)<=100000
                dest.write_bytes(raw)
                time.sleep(.35)
            row.update(qualify(dest.read_bytes(),date))
        except HTTPError as e:
            row["issue"]="HTTP "+str(e.code)
            stop=e.code in (401,403,429)
        except (OSError,ValueError,TypeError,AssertionError) as e:
            row["issue"]=type(e).__name__+": "+str(e)
        records.append(row)
        (folder/"manifest.json").write_text(json.dumps(records,indent=2)+"\n")
        print(date,"OK" if "archive_footer" in row else row["issue"],flush=True)
        if stop: break

if __name__=="__main__":run(Path(sys.argv[1]))
