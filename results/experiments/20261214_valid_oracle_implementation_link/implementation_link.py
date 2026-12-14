from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

def inspect(root, manifest):
    source = defaultdict(list)
    for p in sorted((root / "research/token_grammar").glob("*.py")):
        source[sha256(p.read_bytes()).hexdigest()].append(p.name)
    out={"code_files":sum(map(len,source.values())), "unique_code_digests":len(source)}
    for h, prefix in (("H", "exotic"),("D", "daily")):
        counts=Counter()
        links=[]
        for item in manifest[h]["candidates"]:
            i=item["id"]
            p=root/f"{prefix}{i:02d}"/"a/metrics.json"
            if not p.is_file():
                counts["no_metrics"]+=1
                continue
            v=json.loads(p.read_bytes()).get("implementation_sha256")
            if not isinstance(v,str) or not re.fullmatch(r"[a-f0-9]{64}",v):
                counts["absent_or_invalid_id"]+=1
                continue
            names=source.get(v,[])
            counts[("unique_match" if len(names)==1 else "matching_copies") if names else "no_match"]+=1
            if names:
                links.append({"id":i,"implementation_sha256":v,"scripts":names})
        assert sum(counts.values())==len(manifest[h]["candidates"])
        out[h]={"counts":dict(counts), "matched":links}
    return out

if __name__=="__main__":
    print(json.dumps(inspect(Path(sys.argv[1]),json.loads(Path(sys.argv[2]).read_bytes())),indent=2))
