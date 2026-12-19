from itertools import product
from collections import Counter
import json

def joint(bits):
 a=next((i for i,x in enumerate(bits) if x&1),len(bits))
 b=next((i for i,x in enumerate(bits) if x&2),len(bits))
 if a==b:return 0 if a==len(bits) else 5
 if a==len(bits):return 2
 if b==len(bits):return 1
 return 3 if a<b else 4

projection=({0},{1},{2},{1},{2},{1,2})
def first(bits):
 f=next((x for x in bits if x),0)
 return {1,2} if f==3 else {f}

def union(bits):
 v=0
 for a in bits:v|=a
 return v

def alternatives(observed,mask,parent=None):
 rich=set(); plain=set();bits=list(observed)
 for values in product(range(4),repeat=len(mask)):
  for k,v in zip(mask,values): bits[k]=v
  if parent is not None and union(bits)!=parent:continue
  rich.add(joint(bits));plain |= first(bits)
 return rich,plain

def masked(bits,mask):
 return tuple(None if j in mask else x for j,x in enumerate(bits))

counts={}
prefix={}
for label,masks in (("adjacent",[(i,i+1) for i in range(5)]),("apart",[(i,i+3) for i in range(3)])):
 k=counts[label]=Counter()
 for bits in product(range(4),repeat=6):
  truth=joint(bits);parent=union(bits)
  for m in masks:
   o=masked(bits,m)
   a,b=alternatives(o,m)
   c,d=alternatives(o,m,parent)
   k["cases"]+=1
   k["rich_ambiguous"]+=len(a)>1
   k["plain_ambiguous"]+=len(b)>1
   k["rich_states"]+=len(a)
   k["plain_states"]+=len(b)
   k["parent_rich_ambiguous"]+=len(c)>1
   k["parent_plain_ambiguous"]+=len(d)>1
   k["parent_rich_states"]+=len(c)
   k["parent_plain_states"]+=len(d)
   k["rich_shrink"]+=c<a
   k["plain_shrink"]+=d<b
   k["truth_lost"]+=truth not in a or truth not in c
   k["projection_mismatch"]+=(set().union(*(projection[z] for z in a))!=b or set().union(*(projection[z] for z in c))!=d)
   k["plain_fixed_rich_ambiguous"]+=len(b)==1 and len(a)>1
   k["parent_plain_fixed_rich_ambiguous"]+=len(d)==1 and len(c)>1
   for cutoff in (2,4):
    pm=tuple(i for i in m if i<cutoff)
    x=o[:cutoff]
    rich,plain=alternatives(x,pm)
    key=(label,cutoff,x,pm)
    old=prefix.setdefault(key,(rich,plain))
    k["prefix_checks"]+=1
    k["prefix_truth_lost"]+=joint(bits[:cutoff]) not in rich
    k["prefix_mismatch"]+=old!=(rich,plain)
print(json.dumps(counts,sort_keys=True))
