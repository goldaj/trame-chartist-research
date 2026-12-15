from pathlib import Path
import sys
import hashlib
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c593bf15068e62e9b4ae1721fcc585e2dbf48b8aeb8b9247982cbad1a5a64051"
s=src.read_text()
needle="lag_btc_bit=c,lag_bit=np.c_[c,d],lag_btc_bin=c1,lag_bin=np.c_[c1,d1],lag_proxy=np.c_[c,lag_proxy])"
assert s.count(needle)==1
s=s.replace(needle,needle[:-1]+''',
           bit_lageth=np.c_[b,d],bit_lagbtc=np.c_[c,e],bin_lageth=np.c_[b1,d1],bin_lagbtc=np.c_[c1,e1])''')
needle2="ci_lag_bin_btc=ci(h,H['lag_btc_bin'])"
assert s.count(needle2)==1
s=s.replace(needle2,needle2+",ci_bit_bothlag=ci(h,H['lag_bit']),ci_bin_bothlag=ci(h,H['lag_bin']),ci_bin_fresh=ci(h,H['bin_marginal'])")
exec(compile(s,str(src),'exec'))
