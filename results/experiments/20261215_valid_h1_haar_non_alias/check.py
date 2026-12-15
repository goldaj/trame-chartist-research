from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="dc3e41e332713323fd6ab567a3af16ef05457b6ad81b9250a1a0a4e47a901c7c"
s=src.read_text()
a="'shifted':np.c_[f,d],"
assert s.count(a)==1
s=s.replace(a,a+"""
            'plus1':np.c_[f,coefs(np.roll(r,1,axis=1))],'minus1':np.c_[f,coefs(np.roll(r,-1,axis=1))],""")
a="ci_shift=ci(h,M['shifted'])"
assert s.count(a)==1
s=s.replace(a,a+",ci_plus=ci(h,M['plus1']),ci_minus=ci(h,M['minus1'])")
exec(compile(s,str(src),'exec'))
