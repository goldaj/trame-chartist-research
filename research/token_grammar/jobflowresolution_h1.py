"""H1-652: qualify release resolution in JOLTS rate- and count-based tokens."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from collections import Counter
from research.token_grammar.jobflowfull_h1 import DATA,utc,gate,H,D
P="undefined"
LEVELS=[[[717,3519,3407],[774,1761,1769]],[[725,3494,3482],[782,1753,1697]],[[933,3391,3490],[991,1751,1723]],[[716,3483,3480],[773,1695,1742]],[[710,3447,3409],[767,1784,1700]],[[708,3461,3482],[765,1693,1752]],[[714,3516,3425],[771,1830,1760]],[[711,3478,3433],[768,1773,1702]],[[709,3462,3592],[766,1711,1799]],[[708,3668,3526],[765,1788,1787]],[[714,3601,3498],[771,1812,1964]],[[714,3471,3512],[771,1971,1769]],[[711,3497,3536],[768,1795,1749]],[[715,3568,3488],[772,1768,1895]],[[863,3528,3532],[921,1893,1684]],[[645,3574,3497],[702,1741,1755]],[[682,3436,2782],[739,1846,11372]],[[689,2789,1786],[746,11489,7716]],[[693,1877,2067],[751,7708,1796]],[[682,2067,2598],[739,1903,1885]],[[680,2605,2949],[737,1995,1721]],[[711,2932,2793],[768,1745,1473]],[[704,2839,3018],[761,1533,1333]],[[701,3074,3092],[758,1437,1680]],[[697,3150,3156],[754,1676,1971]],[[712,3180,3286],[769,2055,1812]],[[922,3407,3311],[979,1823,1687]],[[667,3306,3357],[723,1724,1775]],[[666,3383,3508],[722,1723,1480]],[[664,3568,3952],[720,1525,1444]],[[659,3992,3604],[715,1450,1368]],[[660,3630,3869],[716,1353,1310]],[[649,3870,3977],[705,1354,1459]],[[655,4028,4270],[711,1423,1343]],[[653,4270,4434],[709,1385,1375]],[[660,4362,4157],[716,1396,1361]]]
def interval(a,b):
    return Fraction(2*a-1,2*b+1),Fraction(2*a+1,2*b-1)
def order(a,b):
    return 1 if b[0]>a[1] else -1 if b[1]<a[0] else 0
def midpoint_order(a,b):
    return (b>a)-(b<a)
def nums(x):
    return tuple(int(round(u*10)) for u in x[2:])
def main():
    assert len(LEVELS)==len(DATA)==36
    assert order(interval(23,12),interval(23,11))==0
    assert order(interval(23,12),interval(18,75))==-1
    assert LEVELS[33][0][2]==4270 and LEVELS[34][1][1]==1385
    rows=[];trans=[];revs=[];violations=[]
    for i,((d,_,m,z,rr,prev),((qx,bq,q),(lx,bl,l))) in enumerate(zip(DATA,LEVELS,strict=True)):
        stamp=utc(d,10,0);rl=nums(rr);ri=interval(*rl);li=interval(q,l)
        availability=dict(announced_at=stamp.isoformat(),h1_gate=gate(stamp,H).isoformat(),d1_gate=gate(stamp,D).isoformat())
        source=f"https://www.bls.gov/news.release/archives/jolts_{d}.htm"
        if li[1]<ri[0] or li[0]>ri[1]:violations.append(m)
        rows.append(dict(month=m,source=source,table_lines=[qx,lx],first_counts_thousands=[q,l],previous_reprinted_counts_thousands=[bq,bl],
                         first_interval_from_rates=list(map(float,ri)),first_interval_from_counts=list(map(float,li)),**availability))
        if i:
            pm=DATA[i-1][2];pr=nums(DATA[i-1][4]);expected=nums(prev)
            origq,origl=(k[2] for k in LEVELS[i-1])
            r0=Fraction(*pr);r1=Fraction(*rl);c0=Fraction(origq,origl);c1=Fraction(q,l);y=Fraction(bq,bl)
            trans.append(dict(month=m,displayed_rate_sign=midpoint_order(r0,r1),certified_rate_sign=order(interval(*pr),ri),
                              count_sign=midpoint_order(c0,c1),certified_count_sign=order(interval(origq,origl),li)))
            if pr==expected and order(interval(origq,origl),interval(bq,bl)):
                revs.append(dict(reference_month=pm,change_pct=float((y/c0-1)*100),original=[origq,origl],reprinted=[bq,bl],
                                 unchanged_rates=True,revision_url=source,**availability))
    count=Counter((str(i["displayed_rate_sign"]),str(i["certified_rate_sign"]),str(i["certified_count_sign"])) for i in trans)
    assert sum(count.values())==35
    print(json.dumps(dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      transitions=trans,cross_counts={"/".join(k):v for k,v in sorted(count.items())},rows=rows,
      disjoint_rate_count_intervals=violations,invisible_certified_revisions=revs,
      trained=False,market_data_read=False,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
