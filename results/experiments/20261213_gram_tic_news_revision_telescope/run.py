from fractions import Fraction as Q
import json
E={
"2020-05-15":{"2020-03":("-133.3","5.8","477.4","349.9")},
"2020-06-15":{"2020-03":("-138.8","5.8","488.3","355.3"),"2020-04":("-155.1","207.5","72.8","125.3")},
"2020-07-16":{"2020-04":("-162.1","210.9","72.8","121.7"),"2020-05":("93.8","83.2","-181.5","-4.5")},
"2020-08-17":{"2020-05":("82.4","83.5","-181.7","-15.9"),"2020-06":("70.6","55.9","-194.4","-67.9")}}
def sign(x):return (x>0)-(x<0)
def run():
    ready={};out={}
    for rel,raw in E.items():
        rows={k:tuple(map(Q,v)) for k,v in raw.items()}
        for z in rows.values():assert abs(sum(z[:3])-z[3])<=Q('.15')
        new=max(rows)
        if len(rows)>1:
            prev=min(rows);before=ready[prev];fresh=rows[new];revise=rows[prev];terms={}
            for i,k in enumerate(('long','short','bank','total')):
                r=revise[i]-before[i];n=fresh[i]-revise[i];s=fresh[i]-before[i]
                assert r+n==s
                terms[k]=dict(previous=float(before[i]),revised=float(revise[i]),current=float(fresh[i]),news=float(n),revision=float(r),combined=float(s),
                    revision_share_pct=float(100*abs(r)/(abs(r)+abs(n))) if r or n else None,
                    strict_sign_flip=n*s<0,zero_vs_direction=sign(n)!=sign(s) and not(n*s<0))
            out[rel]=dict(previous_month=prev,new_month=new,terms=terms)
        ready.update(rows)
    print(json.dumps(dict(data=E,comparisons=out),indent=2))
if __name__=='__main__':run()
