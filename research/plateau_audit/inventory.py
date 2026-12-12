"""Enumerate the pinned public TRAME tree; do not read reserved case-level data."""
from pathlib import Path
import argparse, csv, hashlib, json, re
from collections import Counter

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("snapshot", type=Path)
    ap.add_argument("out", type=Path)
    a = ap.parse_args()
    root = a.snapshot
    a.out.mkdir(parents=True, exist_ok=True)
    stats, keys, numbered = Counter(), Counter(), {"H1": set(), "D1": set()}
    reports = root / "results/experiments"
    years = Counter()
    seen = set()
    with (a.out / "packages.tsv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(["package", "document", "sha256", "protocol", "metrics_format", "index_tags"])
        for d in sorted(p for p in reports.iterdir() if p.is_dir()):
            stats["packages"] += 1
            r = d / "REPORT.md"
            protocol = (d / "PROTOCOL.md").is_file()
            mp = sorted(p for p in d.iterdir() if p.name.lower() == "metrics.json")
            blob = r.read_bytes() if r.is_file() else b""
            txt = blob.decode("utf-8", errors="replace")
            ids = set(re.findall(r"(?<![A-Z0-9])(H1|D1)[–-](\d{1,4})\b", "\n".join(txt.splitlines()[:3])))
            for h,z in ids: numbered[h].add(int(z))
            tags = sorted(set(k for k,pat in {
                "clock": r"(?i)\b(horloge|publication|vintage|reception|réception|as.of)\b",
                "synthetic": r"(?i)\b(fixtures?|synthétique|synthétiques|synthetic)\b",
                "gains": r"(?i)\b(CUT|TWIN)\b",
                "interval": r"(?i)\b(bootstrap|IC95|IC 95|intervalle)\b"
            }.items() if re.search(pat,txt)))
            stats.update("tag_"+k for k in tags)
            for p in mp:
                try:
                    value = json.loads(p.read_bytes())
                    stats["metrics_json_parse_ok"] += 1
                    if isinstance(value,dict):
                        keys.update(value.keys())
                        seen.add(tuple(sorted(value)))
                except (ValueError, UnicodeError):
                    stats["metrics_json_invalid"] += 1
            stats["reports"] += r.is_file()
            stats["protocols"] += protocol
            stats["packages_with_metrics"] += bool(mp)
            stats["report_protocol_metrics"] += bool(r.is_file() and protocol and mp)
            stats["missing_all_three"] += not (r.is_file() or protocol or mp)
            stats["reports_with_metrics"] += bool(r.is_file() and mp)
            stats["reports_without_protocol"] += bool(r.is_file() and not protocol)
            stats["alternate_metric_basename"] += any(p.name.casefold() in {"results.json", "timing.json", "evidence.json"} for p in d.iterdir())
            years[d.name[:8] if re.match(r"^\d{8}_",d.name) else "undated"] += 1
            writer.writerow([d.name,int(r.is_file()),hashlib.sha256(blob).hexdigest() if r.is_file() else "",int(protocol),",".join(p.name for p in mp),",".join(tags)])
    outside = Counter(p.relative_to(root).parts[0] for p in root.rglob("*.md") if reports not in p.parents)
    out = dict(counts=dict(stats), days=dict(sorted(years.items())), outside_markdown=dict(outside),
               top_level_json_key_sets=len(seen), most_common_metric_keys=keys.most_common(25),
               numbered_heading_mentions={k:len(v) for k,v in numbered.items()})
    print(json.dumps(out, indent=2, ensure_ascii=False))
if __name__ == "__main__":
    main()
