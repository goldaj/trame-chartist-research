import re,sys,tarfile,json,itertools
from pathlib import Path
roots=Path(sys.argv[1])
ps=sorted(roots.glob('results/experiments/*/REPORT.md'));assert len(ps)==4163
rx=re.compile(r'^\s*(?:[-|#]+\s*)?\*{0,2}\[?(\d{1,4})(?=[.:|\s*\]])')
covered=set(); indexed={}; missing_literal=[]
def record(s):
 lines=s.splitlines()
 for n,line in enumerate(lines):
  z=rx.match(line)
  if z:
   i=int(z.group(1))
   if 1<=i<=len(ps) and ps[i-1].parent.name+'/REPORT.md' in (line + '\n'.join(lines[n+1:n+4]) if line.lstrip().startswith('## ') else line):
    covered.add(i)
with tarfile.open(sys.argv[2]) as t:
 for m in t:
  if re.search(r'/research/plateau_audit/reading/(?:\d{4}|RECONCILIATION_R\d+)\.md$',m.name):
   s=t.extractfile(m).read().decode();record(s)
for p in sys.argv[3:]:
 record(Path(p).read_text())
missing=sorted(set(range(1,len(ps)+1))-covered)
ranges=[(a[0],a[-1]) for _,g in itertools.groupby(enumerate(missing),lambda z:z[1]-z[0]) if (a:=[j for _,j in g])]
print(json.dumps(dict(total=len(ps),qualified=len(covered),unmatched=len(missing),ranges=ranges),indent=2))

