from pathlib import Path
import sys,hashlib,json
import numpy as np
a,b=map(Path,sys.argv[1:3])
pins=["6f6ab009d4898900a3728764ab6fd1d4098042d4cee73ab523d4ccda42b18f49","090aaf2a9bae42e2521ce16f41dccec3635e91407f5c2917a38b59725b98ae78"]
assert [hashlib.sha256(x.read_bytes()).hexdigest() for x in (a,b)]==pins
codes=['088691','084691','085692'];label=['GOLD','SILVER','COPPER-GRADE #1']
S={c:{} for c in codes}
for x in json.loads(a.read_bytes())+json.loads(b.read_bytes()):
 c=x['cftc_contract_market_code'];d=x['report_date_as_yyyy_mm_dd'][:10]
 assert c in codes and label[codes.index(c)] in x['market_and_exchange_names'] and "COMMODITY EXCHANGE" in x['market_and_exchange_names']
 assert '2017-01-01'<=d<'2022-01-01' and d not in S[c]
 g=lambda k:int(x[k]);oi=g('open_interest_all')
 n=[g('m_money_positions_long_all'),g('m_money_positions_short_all'),g('prod_merc_positions_long'),g('prod_merc_positions_short')]
 assert oi>0 and all(0<=v<=oi for v in n)
 S[c][d]=(oi,n[0]-n[1],n[2]-n[3])
D=sorted(set.intersection(*(set(S[c]) for c in codes)))
t=np.array(D,dtype='datetime64[D]');delta=np.diff(t).astype(int);M=np.array([[S[c][d] for c in codes] for d in D])
base=delta<=9;u=(t>=np.datetime64('2018-12-24'))&(t<=np.datetime64('2019-03-08'))
out={}
for l,m in [('all',base),('exclude_shutdown',base&~u[:-1]&~u[1:])]:
 out[l]={}
 for i,n in [(1,'managed'),(2,'producer')]:
    raw=np.diff(M[:,:,i],axis=0)[m];x=np.diff(M[:,:,i]/M[:,:,0],axis=0)[m]
    W=np.array([v==max(v) for v in x]);R=np.array([v==max(v) for v in raw])
    d=np.sign(x);q=np.sign(raw)
    out[l][n]=dict(n=len(x),strict_all_same=int(np.sum(np.all(d>0,axis=1)|np.all(d<0,axis=1))),
       all_agree_or_flat=int(np.sum((d==d[:,:1]).all(1))),
       normalized_winner_change=int(np.any(W!=R,axis=1).sum()),raw_vs_normalized_sign=(d!=q).sum(0).tolist(),
       normalized_leaders=W.sum(0).tolist(),
       corr=np.corrcoef(x.T).tolist())
print(json.dumps(dict(pins=pins,common=len(D),n_by_contract=[len(S[c]) for c in codes],result=out),indent=2))
