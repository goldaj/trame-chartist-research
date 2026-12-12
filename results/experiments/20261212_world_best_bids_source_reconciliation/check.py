from hashlib import sha256
from pathlib import Path
from struct import Struct
from collections import Counter
import sys
STEP=32*1024**2
NUMBER=14008241
H=Struct('>Ii')
KNOWN=set(b'binance bitstamp bitfinex coinbase kraken bitflyer gemini poloniex bittrex bitmex bitso bitpanda cexio cex hitbtc exmo okex okcoin huobi itbit coinsbank gdax wex yobit bitcoincentral btc-e independentreserve liquid quoine gateio'.split())
def parts(folder):
    expected=0
    for p in sorted(Path(folder).glob('*.part'),key=lambda f:int(f.stem.split('-')[0])):
        a,b=map(int,p.stem.split('-'))
        assert a==expected and p.stat().st_size==b-a+1 and b-a+1<=STEP
        with p.open('rb') as f:
            d=sha256()
            for chunk in iter(lambda:f.read(1024**2),b''):d.update(chunk)
        assert d.hexdigest()==p.with_suffix('.sha256').read_text().strip()
        yield p
        expected=b+1
class Logical:
    def __init__(self,paths):
        self.items=iter(paths);self.f=None;self.off=0
    def read(self,n):
        if self.f is None:self.f=next(self.items).open('rb')
        s=self.f.read(n)
        while len(s)<n:
            self.f.close()
            try:self.f=next(self.items).open('rb')
            except StopIteration:raise EOFError('contiguous cache incomplete') from None
            s+=self.f.read(n-len(s))
        self.off+=n;return s
def go(folder):
    pp=list(parts(folder));print('verified parts and bytes',len(pp),sum(x.stat().st_size for x in pp))
    q=Logical(pp);read=q.read
    assert read(2)==b'X\n';assert int.from_bytes(read(4),'big')==2
    read(8)
    f,n=H.unpack(read(8));assert f&255==19 and n==4
    f,n=H.unpack(read(8));assert f&255==16 and n==NUMBER
    labels=Counter();lengths=Counter()
    for _ in range(n):
        f,k=H.unpack(read(8))
        assert f&255==9 and -1<=k<=64
        labels[read(k) if k>=0 else None]+=1
        lengths[k]+=1
        assert len(labels)<=128
    spec={b'binance':(941399,'USDT'),b'bitfinex':(938703,'USD'),b'bitflyer':(919182,'USD'),
          b'bitstamp':(938483,'USD'),b'bittrex':(940523,'USDT'),b'cex':(936378,'USD'),b'gate':(907874,'USDT'),
          b'gatecoin':(560111,'USD'),b'gdax':(941539,'USD'),b'gemini':(912944,'USD'),b'hitbtc':(919686,'USDT'),
          b'kraken':(936970,'USD'),b'liqui':(491516,'USDT'),b'lykke':(918768,'USD'),b'poloniex':(916876,'USDT'),b'xbtce':(887289,'USD')}
    normalized=Counter()
    for x,count in labels.items():
        assert x is not None
        normalized[x.lower()]+=count
    matched={}
    for x,(expected,ccy) in spec.items():
        k=x if x in normalized else {'gate':b'gateio','cex':b'cexio','gdax':b'coinbase'}.get(x.decode(),x)
        matched[x]=(normalized[k],expected,ccy)
    print('matches',sum(got==expected for got,expected,_ in matched.values()),'unique place labels',len(labels))
    print("counts match individually",[(k.decode(),a,b,ccy) for k,(a,b,ccy) in sorted(matched.items())])
    print("unmatched label lengths",[(len(x),z) for x,z in normalized.items() if z not in {a for a,ccy in spec.values()}])
    assert sum(a for a,ccy in spec.values())==NUMBER
    assert all(a==b for a,b,ccy in matched.values())
    print('first column end offset',q.off,'lengths',dict(sorted(lengths.items())))
    print('public places',{x.decode():labels[x] for x in sorted(KNOWN) if labels[x]})
    print('non-whitelist distinct and rows',sum(x not in KNOWN for x in labels),sum(z for x,z in labels.items() if x not in KNOWN),'missing',labels[None])
    f,k=H.unpack(read(8))
    print('next column',f&255,'length',k,'attributes',bool(f&512),'matches',k==n)
if __name__=='__main__':go(sys.argv[1] if len(sys.argv)>1 else 'quote-cache')
