"""Typed USD parity fixture. No venue orders, or raw price publication."""
from datetime import date
from decimal import Decimal as D
from math import log
def venue_state(venue,day):
    if venue=="bitfinex" and day<date(2018,11,27):return "structurally_missing"
    if venue=="kraken" and day<date(2017,3,29):return "structurally_missing"
    return "potentially_observable"
def convert(usdt_per_btc,usd_per_usdt):
    if usd_per_usdt is None:return None
    assert usdt_per_btc>0 and usd_per_usdt>0
    return usdt_per_btc*usd_per_usdt
def agreement(a,b):
    if a is None or b is None:return "not_comparable"
    s=lambda x:(x>1)-(x<1)
    x,y=s(a),s(b)
    if x==y:return "both_below" if x<0 else "both_above" if x>0 else "both_at_par"
    return "opposing" if x*y<0 else "one_at_par"
def check():
    u=D(".98");b=D("20000");p=b/u
    assert abs(convert(p,u)-b)<D("1e-20")
    assert convert(p,None) is None
    assert agreement(u,u)=="both_below"
    assert agreement(u,D("1.02"))=="opposing"
    assert agreement(u,None)=="not_comparable"
    assert venue_state("bitfinex",date(2018,10,15))=="structurally_missing"
    assert venue_state("kraken",date(2018,10,15))=="potentially_observable"
    print(round(log(float(p/b))*100,6))
if __name__=="__main__":check()
