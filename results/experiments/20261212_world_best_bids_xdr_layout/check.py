from urllib.request import Request,urlopen
import struct
URL='https://zenodo.org/records/10215364/files/best_bids_n_asks.rds?download=1'
SIZE=533936591
def run():
    cache={}; calls=0; pos=0
    def read(n):
        nonlocal calls,pos
        if n<0 or n>1024 or not 0<=pos<=SIZE-n:
            raise ValueError('invalid range')
        end=pos+n
        result=b''
        while pos<end:
            base=pos//16384*16384
            if base not in cache:
                assert calls<8,'range budget'
                last=min(base+16383,SIZE-1)
                # Reuse the canonical source URL without changing the selected resource.
                rq=Request(URL,headers={'Range':f'bytes={base}-{last}','Accept-Encoding':'identity'})
                calls+=1
                with urlopen(rq,timeout=7) as r:
                    got=r.headers.get('Content-Range')
                    print('request',calls,'expected',base,last,'received',r.status,got)
                    assert r.status==206 and got==f'bytes {base}-{last}/{SIZE}', 'wrong response; no body read'
                    body=r.read(last-base+1)
                    assert len(body)==last-base+1
                    cache[base]=body
            nxt=min(end,base+len(cache[base]))
            result+=cache[base][pos-base:nxt-base];pos=nxt
        return result
    def u():return struct.unpack('>I',read(4))[0]
    def s():return struct.unpack('>i',read(4))[0]
    def obj(lvl=0):
        nonlocal pos
        assert lvl<12
        start=pos; flags=u(); kind=flags&255; has_attr=bool(flags&512); tag=bool(flags&1024)
        if lvl<=1:print('object',lvl,start,kind,has_attr)
        if kind in (254,253,252,251,250,249,242):return
        if kind==255:
            if flags>>8==0:u()
            return
        if kind==1:
            obj(lvl+1);return
        if kind in (2,6,17):
            if has_attr:obj(lvl+1)
            if tag:obj(lvl+1)
            obj(lvl+1);obj(lvl+1);return
        if kind==9:
            n=s()
            if n>=0:read(n)
            return
        if kind in (10,13,14,15,16,19,20,24):
            n=s()
            if n==-1:n=(u()<<32)+u()
            assert 0<=n<=SIZE
            if lvl<=1:print('vector length',n)
            if kind in (16,19,20):
                assert n<=256, 'object-vector too large to walk in schema probe'
                for _ in range(n):obj(lvl+1)
            else:
                pos+={10:4,13:4,14:8,15:16,24:1}[kind]*n
                assert pos<=SIZE
            if has_attr:obj(lvl+1)
            return
        raise ValueError('unsupported XDR type '+str(kind))
    try:
        assert read(2)==b'X\n'; v,writer,minimum=u(),u(),u()
        assert v in [2,3]
        enc=read(u()).decode('ascii') if v==3 else None
        print('header',v,writer,minimum,enc)
        obj()
        print('finished',pos,'archive length',SIZE)
    except Exception as e:
        print('probe stopped',type(e).__name__,str(e))
    print('ranges',calls,'bytes read',sum(map(len,cache.values())))
if __name__=='__main__':run()
