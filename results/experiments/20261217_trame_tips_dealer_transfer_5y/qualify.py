import concurrent.futures,csv,decimal,hashlib,json,pathlib,re,subprocess,time,urllib.request
p=pathlib.Path('tmp-trame-tips-5y')
raw=(p/'fiscal-raw.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='ecfe9878ffe2b276c0f83947e3f8f8a849b35a2f1fa6a3d74e292b193a1aa776'
data=json.loads(raw)['data']
a=[r for r in data if r['original_security_term']=='5-Year']; b={r['auction_date'] for r in data if r['original_security_term']=='10-Year'}
t=[i for i,r in enumerate(a) if i>=6 and r['auction_date']>='2018-01-01' and r['auction_date'] not in b]
required=sorted({j for i in t for j in range(i-6,i+1)})
num=decimal.Decimal
def fetch(j):
 r=a[j]; date=r['auction_date']; fn=r['pdf_filenm_comp_results']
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
with (p/'results.csv').open('w',newline='') as f, concurrent.futures.ThreadPoolExecutor(2) as e:
 w=csv.writer(f,lineterminator='\n');w.writerow(['date','pdf','status','sha_or_error'])
 for v in e.map(fetch,required):w.writerow(v);f.flush();print(v[:3],flush=True)
