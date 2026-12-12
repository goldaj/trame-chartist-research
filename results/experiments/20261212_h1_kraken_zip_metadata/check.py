from urllib.request import Request,urlopen
import struct,re,zipfile,io,json
from hashlib import sha256
from pathlib import PurePosixPath
U="https://assets.kraken.com/marketing/institutions/Kraken_Trades_Full.zip.part13"
def get(spec,limit,etag=None):
    h={"Range":spec,"Accept-Encoding":"identity"}
    if etag:h["If-Range"]=etag
    with urlopen(Request(U,headers=h),timeout=14) as r:
        if r.status!=206:raise ValueError("range not honored; status "+str(r.status))
        m=re.fullmatch(r"bytes (\d+)-(\d+)/(\d+)",r.headers.get("Content-Range",""))
        if not m:raise ValueError("no content-range")
        a,b,n=map(int,m.groups())
        c=r.headers.get("ETag")
        if etag is not None and c!=etag:raise ValueError("etag different")
        if b-a+1!=limit or not 0<=a<=b<n:raise ValueError("wrong bytes")
        data=r.read(limit+1)
        if len(data)!=limit:raise ValueError("range mismatch")
        return a,b,n,c,data
def run():
    a,b,n,etag,tail=get("bytes=-98",98)
    end=struct.unpack("<4s4H2LH",tail[-22:])
    if end[0]!=b"PK\x05\x06" or end[-1] or b+1!=n:raise ValueError("unexpected eocd")
    a64=tail[:56]
    loc=struct.unpack("<4sLQL",tail[56:76])
    z=struct.unpack("<4sQ2H2L4Q",a64)
    if loc[0]!=b"PK\x06\x07" or loc[1]!=0 or loc[3]!=1 or z[0]!=b"PK\x06\x06" or z[1]!=44:
        raise ValueError("expected exact single-zip64 tail")
    _,_,_,_,disk,centerdisk,k,kall,size,offset=z
    if disk or centerdisk or not (0<k==kall<65535 and 0<size<=512*1024 and size<=a) or offset+size!=loc[2]:
        raise ValueError("central directory not independently bounded")
    p,q,n2,_,cd=get(f"bytes={a-size}-{a-1}",size,etag)
    if p!=a-size or q!=a-1 or n2!=n or cd[:4]!=b"PK\x01\x02":raise ValueError("unexpected directory")
    placeholder=struct.pack("<4s4H2LH",b"PK\x05\x06",0,0,k,k,size,0,0)
    with zipfile.ZipFile(io.BytesIO(cd+placeholder)) as f: entries=f.infolist()
    assert len(entries)==k
    selected=[dict(name=x.filename,size=x.file_size,compressed=x.compress_size,method=x.compress_type)
              for x in entries if re.sub("[_/-]","",PurePosixPath(x.filename).stem.upper())
              in {"XBTUSD","BTCUSD","XXBTZUSD"}]
    print(json.dumps(dict(metadata_bytes=len(tail)+len(cd),part_bytes=n,count=k,zip64=True,
                          etag_stable=bool(etag),directory_sha256=sha256(cd).hexdigest(),
                          matches=selected),indent=2))
if __name__=="__main__":
    try: run()
    except Exception as e: print(type(e).__name__,repr(e),flush=True)
