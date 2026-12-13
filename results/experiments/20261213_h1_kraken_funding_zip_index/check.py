import json,re,struct,urllib.request

URL='https://assets-cms.kraken.com/files/51n36hrp/facade/4b70936c1227e4ae5514cba8bf41a5561cf13bd7.zip?dl='
def span(spec,length):
    req=urllib.request.Request(URL,headers={'Range':'bytes='+spec,'Accept-Encoding':'identity'})
    with urllib.request.urlopen(req,timeout=12) as res:
        cr=res.headers.get('Content-Range','')
        print('HTTP',res.status,'Content-Range',cr,flush=True)
        if res.status!=206: raise SystemExit('range not honored; no body read')
        m=re.fullmatch(r'bytes (\d+)-(\d+)/(\d+)',cr)
        if not m: raise SystemExit('range not verifiable')
        a,b,n=map(int,m.groups())
        assert (a,b)==((n-length,n-1) if spec.startswith('-') else tuple(map(int,spec.split('-'))))
        assert b-a+1==length
        d=res.read(length+1); assert len(d)==length
    return d,n
d,n=span('-22',22)
sig,disk,start,local,count,size,offset,comment=struct.unpack('<4s4H2IH',d)
assert sig==b'PK\x05\x06' and disk==start==comment==0 and 0<local==count<65535
assert 0<size<=262144 and offset+size==n-22
cd,N=span(f'{offset}-{offset+size-1}',size)
assert n==N
target=[]; pos=0
for _ in range(count):
    h=struct.unpack_from('<4s6H3I5H2I',cd,pos)
    assert h[0]==b'PK\x01\x02'
    name=cd[pos+46:pos+46+h[10]].decode('utf-8')
    if re.search(r'pi_(?:xbt|btc)usd',name,re.I):
        target.append(dict(name=name,method=h[4],compressed=h[8],uncompressed=h[9],offset=h[16]))
    pos+=46+h[10]+h[11]+h[12]
assert pos==len(cd)
print(json.dumps(dict(bytes=n,items=count,index_size=size,target=target)))

