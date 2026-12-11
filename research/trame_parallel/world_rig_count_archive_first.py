"""Qualify the official Baker Hughes archive through 2016, without testing returns."""
from pathlib import Path
from datetime import datetime
import subprocess,sys,json
from hashlib import sha256
import xlrd,openpyxl
URL="https://rigcount.bakerhughes.com/static-files/61a54cab-f19e-42c5-9596-d1823737aef7"
DIR=Path('experiments-local/world_rig_count_archive_first/sources')
def records(p):
    data=p.read_bytes()
    if data.startswith(bytes.fromhex("d0cf11e0")):
        w=xlrd.open_workbook(str(p),on_demand=True)
        for k in w.sheet_names():
            s=w.sheet_by_name(k)
            def value(r,c):
                z=s.cell(r,c)
                return xlrd.xldate_as_datetime(z.value,w.datemode) if z.ctype==xlrd.XL_CELL_DATE else z.value
            yield k,[[value(r,c) for c in range(min(10,s.ncols))] for r in range(min(80,s.nrows))]
    elif data.startswith(b"PK"):
        w=openpyxl.load_workbook(p.open("rb"),read_only=True,data_only=True)
        for k in w.sheetnames:yield k,list(w[k].iter_rows(min_row=1,max_row=80,min_col=1,max_col=10,values_only=True))
    else:raise ValueError("not a supported workbook")
def main():
    DIR.mkdir(parents=True,exist_ok=True)
    p=DIR/'workbook.bin';q=DIR/'request.http'
    if '--fetch' in sys.argv and not (p.exists() and q.exists()):
        r=subprocess.run(['curl','-sSL','--max-time','12','--max-filesize','6500000','-w','%{http_code} %{url_effective}','-o',str(p),URL],capture_output=True)
        q.write_text(r.stdout.decode())
    status=q.read_text().split() if q.exists() else [];out=dict(url=URL,status=status[0] if status else None,release_hours_in_archive=False,fit=False)
    if status==['200',URL] and p.exists():
        out.update(sha256=sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,sheets={})
        for name,rows in records(p):
            d=[x for r in rows for x in r if isinstance(x,datetime) and x.year<=2016]
            out['sheets'][name]=dict(header_text=sorted(set(x.strip() for r in rows[:8] for x in r if isinstance(x,str) and x.strip()))[:35],first_dates=[x.date().isoformat() for x in sorted(set(d))[:5]],
                weekday=dict((w,sum(x.strftime('%A')==w for x in d)) for w in sorted(set(x.strftime('%A') for x in d))),sample_dates=len(d))
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main()
