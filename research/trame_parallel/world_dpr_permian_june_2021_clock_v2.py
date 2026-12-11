"""Qualify the June 2021 archive text, PDF and clock separately."""
import json,re,subprocess,sys
from pathlib import Path
from hashlib import sha256
from research.trame_parallel import world_dpr_permian_2021_start as prev
D=Path("experiments-local/world_dpr_permian_june_2021_clock")
U="https://www.eia.gov/petroleum/drilling/archive/2021/06/pdf/dpr-full.pdf"
def main():
    D.mkdir(parents=True,exist_ok=True)
    file=D/"june.pdf";status=D/"june.http"
    if "--fetch" in sys.argv and not (file.exists() and status.exists()):
        a=subprocess.run(["curl","-sSL","--max-time","12","--max-filesize","5242880","-w","%{http_code} %{url_effective}","-o",str(file),U],capture_output=True,check=False)
        status.write_text(a.stdout.decode())
    may=(prev.DIR/"2021_05.html").read_bytes()
    jun=(prev.DIR/"2021_06.html").read_bytes()
    readable=prev.base.clean(jun.decode(errors="replace"))
    readable_may=prev.base.clean(may.decode(errors="replace"))
    mentions=re.findall(r"(?<!Next )Release Date:\s*([A-Za-z]+\s+\d{1,2},+ ?20\d{2})",readable,re.I)
    assert mentions==["June 14,, 2021"] and "Next Release Date: June 21, 2021" in readable_may
    values=prev.one("2021_06","June 14,, 2021","June 2021","July 2021",sha256(jun).hexdigest())
    link=dict(url=U,http=status.read_text().split() if status.exists() else [],verified=False)
    if link["http"]==["200",U] and file.is_file() and file.read_bytes().startswith(b"%PDF"):
        pdf=subprocess.check_output(["pdftotext","-layout",str(file),"-"],text=True)
        meta=subprocess.check_output(["pdfinfo",str(file)],text=True)
        matches=[z.strip() for page in pdf.split("\f") if re.search(r"^\s*Permian Region\s+June 2021\s*$",page,re.M) for z in page.splitlines() if re.search(r"\b4,607\b.*\b4,663\b",z)]
        link.update(verified=bool(matches),sha256=sha256(file.read_bytes()).hexdigest(),
                    matched_rows=matches[:2],
                    printed_june_dates=sorted(set(re.findall(r"June\s+\d{1,2},\s+2021",pdf))),
                    pdf_creation=[x.strip() for x in meta.splitlines() if x.startswith("CreationDate:")])
    return dict(html_sha=sha256(jun).hexdigest(),may_html_sha=sha256(may).hexdigest(),
                html_date_raw=mentions[0],may_next="2021-06-21",oil_values=values,pdf=link,fit=False)
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))

