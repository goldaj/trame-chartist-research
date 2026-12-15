from pathlib import Path
import sys,hashlib,json
import numpy as np
p=Path(sys.argv[1]);pin="6f6ab009d4898900a3728764ab6fd1d4098042d4cee73ab523d4ccda42b18f49"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
A=[]
for r in json.loads(p.read_bytes()):
    assert r['cftc_contract_market_code']=='088691' and r['report_date_as_yyyy_mm_dd'][:10]<'2022-01-01'
    g=lambda k:int(r[k])
    L=np.array(list(map(g,['prod_merc_positions_long','swap_positions_long_all','m_money_positions_long_all','other_rept_positions_long','nonrept_positions_long_all'])))
    S=np.array(list(map(g,['prod_merc_positions_short','swap__positions_short_all','m_money_positions_short_all','other_rept_positions_short','nonrept_positions_short_all'])))
    spread=sum(map(g,['swap__positions_spread_all','m_money_positions_spread','other_rept_positions_spread']))
    tl,ts,oi=map(g,['tot_rept_positions_long_all','tot_rept_positions_short','open_interest_all'])
    net=L-S; rounded=np.rint(100*net/oi)
    assert np.all(L>=0) and np.all(S>=0) and spread>=0 and oi>0
    A.append([L[:4].sum()+spread-tl,S[:4].sum()+spread-ts,tl+L[4]-oi,ts+S[4]-oi,
              net.sum(),net[4]+net[:4].sum(),rounded.sum(),net[3]+net[4]])
A=np.array(A)
cols=['reportable_long','reportable_short','all_long','all_short','net_all','reconstruct_last','rounded_reconstruction_error_pp','last_two_sum']
print(json.dumps(dict(pin=pin,n=len(A),columns={k:dict(nonzero=int(np.count_nonzero(A[:,i])),max_abs=float(abs(A[:,i]).max())) for i,k in enumerate(cols[:-1])},
   sum_remaining_nonzero=int(np.count_nonzero(A[:,-1]))),indent=2))
