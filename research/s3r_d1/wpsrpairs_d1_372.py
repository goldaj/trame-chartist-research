"""Audit adjacent release vintages, not current EIA series."""
import argparse,json,re,subprocess
from datetime import datetime,timedelta
from pathlib import Path
from research.s3r_d1.wpsrfirst_d1_369 import parse,clean,digest
P="00778572f7669a8220f76182a0fa096c240e9e17"
HOL=("2017_09_07","2018_09_06","2019_09_05","2020_09_10")

def inspect(root,fetch=False):
    pairs={}
    for hol in HOL:
        h=datetime.strptime(hol,"%Y_%m_%d")
        entries=[];values=[]
        for p,lag in ((h-timedelta(days=8),5),(h,6)):
            o=p-timedelta(days=lag);k=p.strftime("%Y_%m_%d")
            stem=f"https://www.eia.gov/petroleum/supply/weekly/archive/{p.year}/{k}/"
            urls=(stem+f"wpsr_{k}.php",stem+"csv/table1.csv")
            e=dict(publication=p.date().isoformat(),week_end=o.date().isoformat(),verified=False)
            try:
                content=[]
                for ext,url in zip(("html","csv"),urls):
                    b=root/(k+"."+ext);meta=root/(k+"."+ext+".http")
                    if fetch and not (b.exists() and meta.exists()):
                        if lag==6 and ext=="html":
                            src=Path("exotic455/private");b.write_bytes((src/(k+".html")).read_bytes())
                            meta.write_bytes((src/(k+".http")).read_bytes())
                        else:
                            res=subprocess.run(["curl","-sSL","--max-filesize","524288","--max-time","8",
                                "-w","%{http_code} %{content_type} %{url_effective}\n","-o",str(b),url],
                                capture_output=True,check=True)
                            meta.write_bytes(res.stdout)
                    status=meta.read_text().split()
                    if not(status and status[0]=="200" and status[-1]==url):
                        raise ValueError(f"{ext} HTTP/URL: {status[:1]}")
                    a=b.read_bytes();assert 0<len(a)<=524288
                    content.append(a)
                raw,csv=content;text=clean(raw.decode(errors="replace"))
                def fmt(d):return f"{d:%B} {d.day}, {d:%Y}"
                assert f"Data for week ending {fmt(o)}" in text and f"Release Date: {fmt(p)}" in text
                assert re.search(r'href=["\']csv/table1\.csv["\']',raw.decode(errors="replace"),re.I)
                vals,pa,di=parse(csv,o)
                e.update(verified=True,page=urls[0],table=urls[1],page_sha256=digest(raw),
                         table_sha256=digest(csv),partition_error_max=pa,printed_difference_error_max=di,
                         conservative_utc_gate=(p+timedelta(days=2)).date().isoformat()+"T00:00:00Z",
                         commercial_change_sign=int(vals[2]>0)-int(vals[2]<0))
                values.append(vals)
            except (OSError,ValueError,AssertionError,subprocess.SubprocessError) as exc:
                e["rejection"]=type(exc).__name__+": "+str(exc).splitlines()[0] if str(exc).splitlines() else type(exc).__name__
                values.append(None)
            entries.append(e)
        match=values[0][0]==values[1][1] if all(v is not None for v in values) else None
        pairs[hol]=dict(editions=entries,commercial_previous_matches=match)
    return dict(cycle="D1-372",protocol=P,fit=False,first_hour_verified=False,pairs=pairs,
          implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument("--fetch",action="store_true")
    print(json.dumps(inspect(Path("daily372/private"),arg.parse_args().fetch),sort_keys=True,indent=2))
