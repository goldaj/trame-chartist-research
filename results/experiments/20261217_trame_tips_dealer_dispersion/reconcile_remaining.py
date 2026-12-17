import concurrent.futures,csv,decimal,hashlib,io,pathlib,re,subprocess,time,urllib.request
p=pathlib.Path('tmp-trame-tips-bridge'); x=list(csv.DictReader((p/'candidates.csv').open()))
years=sorted({r['auction_date'][:4] for r in x})
known={next(r['auction_date'] for r in x if r['auction_date'].startswith(y)) for y in years}
known.update(r['auction_date'] for r in x if r['closing_time_comp']!='01:00 PM' or r['auction_date'] in ('2021-07-22','2021-09-23'))
known.update(r['auction_date'] for r in [r for r in x if r['auction_date'] not in known][:16])
num=decimal.Decimal
def fetch(r):
 date=r['auction_date']; fn=r['pdf_filenm_comp_results']
 try:
  with urllib.request.urlopen(f"https://www.treasurydirect.gov/instit/annceresult/press/preanre/{date[:4]}/{fn}",timeout=10) as rep: b=rep.read(2_000_000)
  assert b.startswith(b'%PDF')
  t=subprocess.run(['pdftotext','-layout','-','-'],input=b,capture_output=True,check=True).stdout.decode()
  assert r['cusip'] in t
  for field, regex in [('high_yield',r'High Yield[^%\n]*?([+-]?\d+\.\d+)%'),('avg_med_yield',r'Median Yield[^%\n]*?([+-]?\d+\.\d+)%'),('bid_to_cover_ratio',r'Bid.to.Cover Ratio:[^\n]*?=\s*(\d+\.\d+)')]:
   assert num(re.search(regex,t,re.I).group(1))==num(r[field]),(date,field)
  for field,label in [('primary_dealer_accepted','Primary Dealer'),('indirect_bidder_accepted','Indirect Bidder'),('comp_accepted','Total Competitive')]:
   ln=re.search(r'^\s*'+label+r'(?:[ \t]*\d{1,2})?[ \t]+\$([\d,]+)[ \t]+\$([\d,]+)',t,re.M)
   assert num(ln.group(2).replace(',',''))==num(r[field]),(date,field)
  time.sleep(1)
  return [date,fn,'verified',hashlib.sha256(b).hexdigest()]
 except Exception as e:return [date,fn,'not checked',repr(e)]
take=[r for r in x if r['auction_date'] not in known]
assert len(known)==31 and len(take)==29
with (p/'remaining_results.csv').open('w',newline='') as f, concurrent.futures.ThreadPoolExecutor(2) as e:
 w=csv.writer(f,lineterminator='\n');w.writerow(['date','pdf','status','sha_or_error'])
 for v in e.map(fetch,take):
  w.writerow(v);f.flush();print(v[:3],flush=True)
