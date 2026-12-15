from pathlib import Path
import hashlib,sys
src=Path(sys.argv.pop(1))
assert hashlib.sha256(src.read_bytes()).hexdigest()=="88552022d6e7291802c24ae7b43325e25e320d41c021a53e3fab0cdc1d2e6d21"
s=src.read_text()
needle="exec(compile(s,str(src),'exec'))"
assert s.count(needle)==1
s=s.replace(needle,'''pivot="for yr in (2020,2021):"
assert s.count(pivot)==1
s=s.replace(pivot,"for yr in (2018,2019):")
needle="different_common=int(sum(h!=H['common_units' if k.endswith('_units') else 'common'])),"
assert s.count(needle)==1
s=s.replace(needle,needle+"different_clock=int(sum(h!=H['rolled_units' if k.endswith('_units') else 'rolled'])),")
'''+needle)
exec(compile(s,str(src),'exec'))
