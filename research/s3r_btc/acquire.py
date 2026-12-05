"""Populate a private local cache from the repository's pinned public Bitstamp source."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
import argparse
import json
from pathlib import Path
from urllib.request import urlopen


def load(path,directory):
    manifest=json.loads(path.read_text())
    directory.mkdir(parents=True,exist_ok=True)
    def get(entry):
        dest=directory/Path(entry["relative_path"]).name
        if dest.exists():
            raw=dest.read_bytes()
        else:
            with urlopen(manifest["base_url"]+entry["relative_path"],timeout=60) as response:
                raw=response.read(entry["size_bytes"]+1)
        if (len(raw),sha1(f"blob {len(raw)}\x00".encode()+raw).hexdigest()) != (
                entry["size_bytes"],entry["git_blob_sha1"]):
            raise ValueError(f"{dest.name}: wrong size or Git ID, do not use or overwrite")
        if not dest.exists():dest.write_bytes(raw)
        return dest.name,sha256(raw).hexdigest()
    files=[f for f in manifest["files"] if f.get("year",2012)<=2021]
    with ThreadPoolExecutor(max_workers=5) as pool:
        return dict(pool.map(get,files))


def daily(src,dst):
    with src.open("rb") as file:
        header=file.readline()
        assert header.startswith(b"datetime_utc,")
        lines=[header]
        for row in file:
            if row[:4]>=b"2022":break
            lines.append(row)
    if len(lines)!=3654 or not lines[-1].startswith(b"2021-12-31"):
        raise ValueError("unexpected daily pre-2022 prefix")
    # Canonical LF, equals the bounded GitHub lines 1–3654 used in the original run.
    normalized=b"".join(row.rstrip(b"\r\n")+b"\n" for row in lines)
    dst.write_bytes(normalized)
    return sha256(normalized).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--reference",type=Path,default=Path("research/data/reference"))
    x=p.parse_args()
    hashes=load(x.reference/"bitstamp_source_manifest.json",x.out)
    hashes["daily_prefix.csv"]=daily(x.reference/"btcusd-bitstamp-d1-2012-2026H1.csv",x.out/"daily_prefix.csv")
    print(json.dumps(hashes,indent=2))


if __name__=="__main__":
    main()
