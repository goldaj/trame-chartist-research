import re,struct
from hashlib import sha256
from collections import Counter
from urllib.error import URLError
from previous_input import read,entry,CHUNK
N=14008241
def probe():
    def classify(s):
        k=s.lower()
        known={b'btc_usd',b'xbt_usd',b'btc_eur',b'xbt_eur',b'btc_jpy',b'btc/usd',b'xbt/usd',b'btcusdt',b'ethusdt',b'eth_usd',
               b'bitfinx',b'binance',b'bitmexx',b'coinbas',b'bitstmp',b'bittrex',b'kraken',b'bitstamp',b'bitfinex'}
        if k in known:return k.decode()
        if re.fullmatch(rb'[A-Za-z]{3}[-_/][A-Za-z]{3}',s):return '3-separator-3'
        if re.fullmatch(rb'[A-Za-z0-9._:/-]+',s):return 'other identifier'
        return 'other'
    dest=30+N*15
    for name,start,head,count in (('prefix',0,30,1090),('middle',30+(N//2)*15,0,100),('boundary',dest-16*15,0,16)):
        try:
            x=read(start);o=head; values=[];lengths=Counter()
            for _ in range(count):
                n,b,o=entry(x,o);values.append(b);lengths[n]+=1
            q=Counter(map(classify,values))
            print(name,'bytes',len(x),'digest',sha256(x).hexdigest(),'lengths',lengths,'classes',q,'unique',len(set(values)))
            if name=='boundary':
                tag,n=struct.unpack_from('>2I',x,o)
                print('candidate next position',start+o,'type',tag&255,'length field',n)
        except (URLError,TimeoutError,EOFError,AssertionError,ValueError) as e:
            print(name,'not verified',type(e).__name__,str(e))
if __name__=='__main__':probe()
