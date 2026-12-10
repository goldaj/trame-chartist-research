"""Read only pinned pre-2022 captures, emit schema and coverage, never values."""
import csv,datetime as dt,hashlib,io,json,re,urllib.request as req,urllib.error as err
TARGETS={"20191206232737":"http://www.cboe.com:80/publish/scheduledtask/mktdata/datahouse/skewdailyprices.csv","20201106075056":"https://www.cboe.com/publish/scheduledtask/mktdata/datahouse/skewdailyprices.csv"}
def one(pin,url):
    target=f"https://web.archive.org/web/{pin}/{url}"
    class NoRedirect(req.HTTPRedirectHandler):
        def redirect_request(self,request,fp,code,msg,headers,newurl):return None
    try:
        with req.build_opener(NoRedirect).open(target,timeout=12) as res:
            typ=res.headers.get("Content-Type","")
            if res.geturl()!=target:return {"status":"refused_replay_change"}
            raw=res.read(2_000_001)
    except err.HTTPError as ex:return {"url":target,"http_error":ex.code}
    except (TimeoutError,err.URLError) as ex:return {"url":target,"error_type":type(ex).__name__}
    if len(raw)>2_000_000:return {"status":"too_large"}
    body=raw.decode("utf-8-sig",errors="strict")
    if "<html" in body[:512].lower():return {"url":target,"content_type":typ,"status":"html_not_csv"}
    values=list(csv.reader(io.StringIO(body)))
    dates=[]
    for row in values:
        if not row or not re.fullmatch(r"[0-9]{1,2}/[0-9]{1,2}/(?:[0-9]{2}|[0-9]{4})",row[0].strip()):continue
        z=row[0].strip();d=dt.datetime.strptime(z,"%m/%d/%Y" if len(z.split("/")[-1])==4 else "%m/%d/%y").date()
        if d>=dt.date(2022,1,1) or d.isoformat()[:10]>f"{pin[:4]}-{pin[4:6]}-{pin[6:8]}":return {"url":target,"status":"inadmissible_date"}
        dates.append(d)
    if not dates:return {"url":target,"content_type":typ,"status":"unrecognized_schema"}
    return {"url":target,"content_type":typ,"sha256":hashlib.sha256(raw).hexdigest(),"rows":len(dates),"unique_dates":len(set(dates)),"first":min(dates).isoformat(),"last":max(dates).isoformat()}
if __name__=="__main__":print(json.dumps({k:one(k,v) for k,v in TARGETS.items()},indent=2,sort_keys=True))
