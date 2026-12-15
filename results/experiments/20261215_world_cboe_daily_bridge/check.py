from pathlib import Path
import sys,json,hashlib
import numpy as np
p=Path(sys.argv[1])
pins=dict(zip(('2019-10-07','2020-03-16','2021-06-18','2021-12-30'),
('9d47c18088fd971cb92785117b08efba5595589c2a7baee057cf13aa4e7e98d3','5da473dd779480f31dc2b91839fa18f04acc839a1d61367d9a80569819f509b4','11290f9a007a559893c53768e8e844b29916a099778011675438bb27a4c4f219','fea57efddeb6faae5884b9c406ebf237b1b0f90a0a70f207bf9457971e912107')))
names=('SUM OF ALL PRODUCTS','INDEX OPTIONS','EQUITY OPTIONS','EXCHANGE TRADED PRODUCTS')
ratio=('TOTAL PUT/CALL RATIO','INDEX PUT/CALL RATIO','EQUITY PUT/CALL RATIO','EXCHANGE TRADED PRODUCTS PUT/CALL RATIO')
V=[];pts=[]
for d,pin in pins.items():
    raw=(p/(d+'.json')).read_bytes();assert hashlib.sha256(raw).hexdigest()==pin
    j=json.loads(raw);v=np.array([[[int(x[k]) for k in ('call','put','total')] for x in j[n]] for n in names])
    assert all([x['name'] for x in j[n]]==['VOLUME','OPEN INTEREST'] for n in names)
    assert np.all(v>0);V.append(v)
    u={x['name']:float(x['value']) for x in j['ratios']}
    m=v[:,0,:]
    pts.append(dict(vol_sum=sum(m[:,0]+m[:,1]==m[:,2]).item(),
        row_OI_sum=int(sum(v[:,1,0]+v[:,1,1]==v[:,1,2])),
        volume_group_match=(v[0,0]==v[1:,0].sum(0)).tolist(),
        oi_group_match=(v[0,1]==v[1:,1].sum(0)).tolist(),
        ratio_matches=int(sum(abs(m[:,1]/m[:,0]-np.array([u[k] for k in ratio]))<=.0050000001)),
        has_timestamp=any('date' in k.lower() or 'time' in k.lower() for k in j)))
print(json.dumps(dict(pins=pins,different_panels=len({a.tobytes() for a in V}),n=len(V),checks=pts),indent=2))
