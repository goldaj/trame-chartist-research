import collections, decimal, json, pathlib, re, sys
p=pathlib.Path(sys.argv[1])
raw=json.loads((p/'fiscal-raw.json').read_text())
data=raw['data']; assert len(data)==raw['meta']['total-count']
assert all('2012-01-01'<=r['auction_date']<='2021-12-30' for r in data)
x=[r for r in data if r['original_security_term']=='10-Year']
assert len(x)==len({(r['auction_date'],r['cusip']) for r in x})
fields='auction_date cusip original_security_term security_term reopening high_yield avg_med_yield comp_accepted primary_dealer_accepted indirect_bidder_accepted bid_to_cover_ratio pdf_filenm_comp_results pdf_filenm_announcemt closing_time_comp'.split()
assert all(r[f] not in (None,'','null') for r in x for f in fields)
num=decimal.Decimal
matches=[]
for r in x:
 f=(p/r['pdf_filenm_comp_results']).with_suffix('.txt')
 if not f.exists():continue
 s=f.read_text()
 assert r['cusip'] in s
 for field, regex in [('high_yield',r'High Yield[^%\n]*?([+-]?\d+\.\d+)%'),('avg_med_yield',r'Median Yield[^%\n]*?([+-]?\d+\.\d+)%'),('bid_to_cover_ratio',r'Bid.to.Cover Ratio:[^\n]*?=\s*(\d+\.\d+)')]:
  assert num(re.search(regex,s,re.I).group(1))==num(r[field]),(r['auction_date'],field)
 for field,label in [('primary_dealer_accepted','Primary Dealer'),('indirect_bidder_accepted','Indirect Bidder'),('comp_accepted','Total Competitive')]:
  line=re.search(r'^\s*'+label+r'(?:[ \t]*\d{1,2})?[ \t]+\$([\d,]+)[ \t]+\$([\d,]+)',s,re.M)
  assert num(line.group(2).replace(',',''))==num(r[field]),(r['auction_date'],field)
 matches.append(r['auction_date'])
print(json.dumps(dict(results=matches,term_totals=collections.Counter(r['original_security_term'] for r in data),closing_schedule=collections.Counter(r['closing_time_comp'] for r in x),first_dates=collections.Counter(r['auction_date'][:4] for r in x))))
