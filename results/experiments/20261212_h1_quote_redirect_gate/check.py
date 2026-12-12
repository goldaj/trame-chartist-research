import json
from urllib.request import build_opener,Request,HTTPRedirectHandler
from urllib.error import HTTPError,URLError
from urllib.parse import urljoin,urlsplit,unquote
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*a,**k):return None
def check(d):
    u=f"https://datasets.tardis.dev/v1/bitstamp/quotes/{d}/BTCUSD.csv.gz"
    try:
        try:
            r=build_opener(NoRedirect()).open(Request(u,method="HEAD",headers={"Accept-Encoding":"identity"}),timeout=7)
        except HTTPError as e:r=e
        with r:
            loc=r.headers.get("location")
            v=urlsplit(urljoin(u,loc)) if loc else None
            return dict(code=r.code,host=v.hostname if v else None,https=(v.scheme=="https") if v else None,query=bool(v.query) if v else None, path_looks_right=all(x in unquote(v.path).lower() for x in ("bitstamp","quotes",d,"btcusd")) if v else None)
    except URLError as e:return {"error":type(e.reason).__name__}
    except TimeoutError:return {"error":"TimeoutError"}
if __name__=="__main__":print(json.dumps({d:check(d) for d in ("2019/07/01","2021/07/01")}))
