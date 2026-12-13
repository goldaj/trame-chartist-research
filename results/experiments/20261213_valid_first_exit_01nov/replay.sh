#!/bin/sh
set -eu
[ "$#" -eq 3 ]
archive=$1
gram=$2
valid=$3
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
i=0
for checker in "$gram" "$valid"; do
  i=$((i+1))
  grep -q '5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455' "$checker"
  grep -q 'datetime(2021,11,15,' "$checker"
  sed 's/5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455/730fa05fe2abb736601bdd634c13752a63d4d7b3b6756d713ba37adf65a51145/;s/datetime(2021,11,15,/datetime(2021,11,1,/' "$checker" >"$tmp/$i.py"
  python "$tmp/$i.py" "$archive" >"$tmp/$i.json"
done
python - "$tmp" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])
g,v=(json.loads((p/f"{i}.json").read_text()) for i in [1,2])
assert g["qualified_windows"]==v["admitted"]==287
for k in g["results"]:
    for u in ["1","60000"]:
        assert g["results"][k]["clocks"][u]["ambiguous"]==v["results"][k][u]["fixed_ambiguous"]
print(json.dumps({"fixed":g,"anchor":v},indent=2))
PY
