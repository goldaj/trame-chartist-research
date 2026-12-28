"""Inventory REPORT.md metadata only from GitHub's immutable recursive experiment tree.
Input 1: JSON tree returned by GET /repos/goldaj/trame-chartist-research/git/trees/a69e47f3cdce7afbce079fa99cb85be6d40352f7?recursive=1
Input 2: one exact path per line, historical index from historical_report_review_20261227/queue.json.
Output: unindexed dated historical path, blob SHA and size only.
No report content, no market data or prices are accessed.
"""
import json,re,sys,collections
tree=json.load(open(sys.argv[1]));assert tree['truncated'] is False
idx=set(open(sys.argv[2]).read().splitlines());by=collections.defaultdict(lambda:[0,0]);un=[]
r=[dict(path='results/experiments/'+v['path'],sha=v['sha'],size=v.get('size')) for v in tree['tree'] if v['type']=='blob' and v['path'].split('/')[-1].lower()=='report.md']
for v in r:
    d=v['path'].split('/')[2][:8];by[d][0]+=1
    if v['path'] in idx:by[d][1]+=1
    elif re.fullmatch(r'202612(?:0[6-9]|1[0-9])',d):un.append(v)
print(json.dumps(dict(indexed_matches=len(idx&{v['path'] for v in r}),missing_indexed=len(idx-{v['path'] for v in r}),unindexed_historic_reports=len(un),by_date=dict(sorted(by.items()))),sort_keys=True))
json.dump(un,open(sys.argv[3],'w'))
