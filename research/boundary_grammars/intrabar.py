"""Two-resolution geometry on the frozen 2017–2021 BTC cohorts."""
import argparse
import json
from pathlib import Path
import platform
import subprocess

import numpy as np
import pandas as pd

from research.s3r_exotic.rift import validate_minute_sources
from . import grammar_geometry as geometry
from . import run
from .score import _bootstrap, _scores


FINE_SECONDS = {"h1": 300, "d1": 3600}
CONTROLS = ("native", "fine", "joint_fixed", "joint_delayed", "reference")
PROTOCOL_FILE = "research/boundary_grammars/PROTOCOL_INTRABAR.md"


def check_index(index):
    if not isinstance(index, pd.DatetimeIndex) or str(index.tz) != "UTC":
        raise ValueError("expected a UTC DatetimeIndex")
    if not index.is_unique or not index.is_monotonic_increasing:
        raise ValueError("bar timestamps must be unique and sorted")


def aggregate_five_minutes(minute):
    """Input minute opens; output only complete five-minute groups at their ends."""
    check_index(minute.index)
    if not minute.index.equals(minute.index.floor("min")):
        raise ValueError("minute starts are off the UTC minute grid")
    data = minute[run.COLUMNS]
    values = data.to_numpy(dtype=float)
    if not np.isfinite(values).all() or np.any(values[:, :4] <= 0) or np.any(values[:, 4] < 0):
        raise ValueError("invalid minute OHLCV")
    op, hi, lo, cl, _ = values.T
    if np.any(lo > np.minimum(op, cl)) or np.any(hi < np.maximum(op, cl)):
        raise ValueError("invalid minute high or low")
    grouped = data.groupby(minute.index.floor("5min"), sort=False)
    bars = grouped.agg(dict(open="first", high="max", low="min", close="last", volume="sum"))
    bars = bars.loc[grouped.size() == 5].copy()
    bars.index = bars.index + pd.Timedelta(minutes=5)
    return bars


def read_fine(track, folder, manifest):
    if track == "d1":
        end, values = run.wickchoir.read("H1", folder, run.dr8.H1)
        fine = pd.DataFrame(values, columns=run.COLUMNS, index=pd.to_datetime(end, unit="s", utc=True))
        return fine, {"pinned_h1_sha256": run.dr8.SOURCE}
    minute_hashes = validate_minute_sources(folder, manifest)
    frames = []
    for year, path in zip(range(2012, 2022), run.dr8.files(folder, "M1"), strict=True):
        minute = pd.read_csv(path, usecols=["datetime_utc", *run.COLUMNS], index_col="datetime_utc",
                             parse_dates=["datetime_utc"], date_format="ISO8601", float_precision="round_trip")
        if not (minute.index.year == year).all():
            raise ValueError(f"minute file outside pinned year {year}")
        frames.append(aggregate_five_minutes(minute))
    return pd.concat(frames), {"minute_sha256": minute_hashes, "manifest_sha256": run.digest_file(manifest)}


def fine_matrices(native, fine, step_seconds):
    """Align complete fine bars to native closing times, resetting grammar at each gap."""
    check_index(native.index)
    check_index(fine.index)
    out = {variant: np.full((len(native), 22), np.nan) for variant in ("dynamic", "fixed", "delayed")}
    coverage = np.zeros(len(native), dtype=bool)
    if not len(native) or not len(fine):
        return out, coverage
    fine = fine.loc[:native.index[-1]]
    if not len(fine):
        return out, coverage
    step = pd.Timedelta(seconds=step_seconds)
    if not fine.index.equals(fine.index.floor(step)):
        raise ValueError("fine close timestamps are off grid")
    # Match the exact close; accepting an earlier bar would cross a missing endpoint.
    positions = fine.index.get_indexer(native.index)
    matched = np.flatnonzero(positions >= 0)
    left = native["close"].to_numpy()[matched]
    right = fine["close"].to_numpy()[positions[matched]]
    matched = matched[np.abs(1e4 * np.log(right / left)) <= 1]
    fine_positions = positions[matched]
    gap = np.asarray(fine.index[1:] - fine.index[:-1] != step)
    breaks = np.r_[0, np.flatnonzero(gap) + 1, len(fine)]
    for start, stop in zip(breaks[:-1], breaks[1:]):
        # Inclusive run length of 64 makes the first usable index start+63.
        first, last = np.searchsorted(fine_positions, [start + 63, stop])
        if first >= last:
            continue
        rows = matched[first:last]
        coverage[rows] = True
        offsets = positions[rows] - start
        part = fine.iloc[start:stop]
        dynamic = geometry.encode(part)
        out["dynamic"][rows] = dynamic.to_numpy()[offsets]
        # Identical to geometry.encode_delayed(part), while reusing the two
        # natural break calendars that were just calculated on this gap-free run.
        schedules = tuple(
            dynamic[s + "_break_side"].fillna(0).ne(0).shift(31, fill_value=False).to_numpy()
            for s in ("fine", "coarse")
        )
        del dynamic
        out["fixed"][rows] = geometry.encode_fixed(part).to_numpy()[offsets]
        out["delayed"][rows] = geometry._encode(part, None, None, schedules).to_numpy()[offsets]
    for matrix in out.values():
        assert np.isfinite(matrix[coverage]).all()
    return out, coverage


def fit_arms(native_x, fine_x, coverage, y, train, test):
    """Fit on qualified TRAIN for fine arms; uncovered forecasts inherit native."""
    states = {"native": {}}
    native_p = geometry.predict(native_x[train], y[train], native_x[test], state=states["native"])
    pred = {"native": native_p}
    usable_train = train & coverage
    usable_test = test & coverage
    seen = coverage[test]
    for name, variant in (("fine", "dynamic"), ("joint_dynamic", "dynamic"),
                          ("joint_fixed", "fixed"), ("joint_delayed", "delayed")):
        pred[name] = native_p.copy()
        if not usable_train.any():
            states[name] = {"fallback": "empty_qualified_training", **states["native"]}
            continue
        tr, ev = fine_x[variant][usable_train], fine_x[variant][usable_test]
        if name != "fine":
            tr = np.column_stack((native_x[usable_train], tr))
            ev = np.column_stack((native_x[usable_test], ev))
        states[name] = {}
        pred[name][seen] = geometry.predict(tr, y[usable_train], ev, state=states[name])
    return pred, states


def summarize(t, y, prior, pred):
    dates = t.astype("datetime64[s]")
    years = dates.astype("datetime64[Y]").astype(int) + 1970
    months, month_ids = np.unique(dates.astype("datetime64[M]"), return_inverse=True)
    directions = {name: p > prior for name, p in pred.items()}
    names = list(pred)
    boot = _bootstrap(y, list(directions.values()), month_ids, len(months))
    scores = {}
    for j, (name, calls) in enumerate(directions.items()):
        scores[name] = dict(**_scores(y, calls), brier=float(np.mean((pred[name] - y) ** 2)),
                            ci95=np.quantile(boot[:, j], [.025, .975]).tolist(),
                            changed_vs_reference=int(np.sum(calls != directions["reference"])),
                            by_year={str(yr): _scores(y[years == yr], calls[years == yr])
                                     for yr in np.unique(years)})
    contrasts = {}
    for name in CONTROLS:
        difference = boot[:, names.index("joint_dynamic")] - boot[:, names.index(name)]
        a, b = scores["joint_dynamic"], scores[name]
        annual = {yr: a["by_year"][yr]["ba"] - b["by_year"][yr]["ba"]
                  for yr in a["by_year"] if a["by_year"][yr]["ba"] is not None}
        a_ok, b_ok = directions["joint_dynamic"] == y, directions[name] == y
        contrasts["joint_dynamic_vs_" + name] = dict(
            delta=a["ba"] - b["ba"], ci95=np.quantile(difference, [.025, .975]).tolist(),
            lower_corrected=float(np.quantile(difference, .05 / 10)), by_year_delta=annual,
            years_positive=sum(delta > 0 for delta in annual.values()),
            corrections=int(np.sum(a_ok & ~b_ok)), degradations=int(np.sum(~a_ok & b_ok)),
        )
    qualified = all(s["lower_corrected"] > 0 for s in contrasts.values()) and (
        contrasts["joint_dynamic_vs_reference"]["years_positive"] >= 4
    )
    return dict(n=len(t), months=len(months), scores=scores, contrasts=contrasts, qualified=qualified,
                dates=[str(dates.min()), str(dates.max())],
                bootstrap=dict(unit="target_calendar_month_UTC", seed=20261207, replicates=20_000,
                               valid=len(boot), family_size=10, lower_quantile=.05 / 10))


def run_track(track, folder, archives, first_run, manifest, output, code_sha, protocol_commit):
    ref, reference_digest = run.reference_arrays(track, archives)
    obs, ix, when, y = run.native_data(track, folder)
    eligible = when >= np.datetime64("2017", "s").astype(int)
    np.testing.assert_array_equal(when[eligible], ref["t"])
    np.testing.assert_array_equal(y[eligible], ref["y"])
    assert eligible.sum() == {"h1": 43_800, "d1": 1_826}[track]
    native = geometry.encode(obs).to_numpy()[ix]
    assert np.isfinite(native).all()
    fine, sources = read_fine(track, folder, manifest)
    matrices, coverage = fine_matrices(obs.iloc[ix], fine, FINE_SECONDS[track])
    folds, outputs = {}, {}
    all_rows = []
    for year in range(2017, 2022):
        start, stop = (np.datetime64(str(yr), "s").astype(int) for yr in (year, year + 1))
        train = when < start - 20 * run.BARS[track]
        test = (when >= start) & (when < stop)
        assert when[train].max() + 20 * run.BARS[track] < when[test].min()
        ref_pos = np.searchsorted(ref["t"], when[test])
        prior = float(y[train].mean())
        np.testing.assert_array_equal(prior, ref["prior"][ref_pos])
        pred, states = fit_arms(native, matrices, coverage, y, train, test)
        pred["reference"] = ref[run.REFERENCE[track][2]][ref_pos]
        pred["blend"] = .5 * (pred["joint_dynamic"] + pred["reference"])
        run.append_predictions(outputs, pred, int(test.sum()))
        for state in states.values():
            assert len(state["initial_sha256"]) == 64 and len(state["fitted_sha256"]) == 64
        folds[str(year)] = dict(train_n=int(train.sum()), test_n=int(test.sum()), prior=prior,
                                train_qualified=int(np.sum(train & coverage)),
                                test_qualified=int(np.sum(test & coverage)),
                                first_test_label=int(when[test].min()),
                                last_train_label=int(when[train].max()), states=states)
        all_rows.append(np.flatnonzero(test))
    idx = np.concatenate(all_rows)
    packed = {k: np.concatenate(v) for k, v in outputs.items()}
    first = first_run / track / "private_predictions.npz"
    first_hash = run.digest_file(first)
    first_meta = json.loads((first.parent / "metrics.json").read_text())
    assert first_hash == first_meta["private_archive_sha256"]
    with np.load(first, allow_pickle=False) as original:
        for k, arr in (("t", when[idx]), ("y", y[idx]), ("prior", ref["prior"]),
                       ("geometry_dynamic", packed["native"]), ("reference", packed["reference"])):
            np.testing.assert_array_equal(arr, original[k])
    report = summarize(when[idx], y[idx], ref["prior"], packed)
    output.mkdir(parents=True, exist_ok=True)
    result_file = output / "private_predictions.npz"
    np.savez_compressed(result_file, t=when[idx], y=y[idx], prior=ref["prior"],
                        fine_qualified=coverage[idx], **packed)
    report.update(track=track, protocol_commit=protocol_commit, source_commit=code_sha,
                  input_sha256=run.dr8.SOURCE, reference_sha256=reference_digest,
                  fine_sources=sources, first_run_archive_sha256=first_hash,
                  fine_qualified=int(np.sum(coverage[idx])), fine_coverage=float(coverage[idx].mean()),
                  all_origin_coverage=1.0, folds=folds,
                  versions=dict(python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__),
                  private_archive_sha256=run.digest_file(result_file))
    (output / "metrics.json").write_text(json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n")
    print(f"{track}: {len(idx)} decisions, {report['fine_qualified']} qualified fine endpoints.", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("data", "archives", "first-run", "out"):
        p.add_argument("--" + key, type=Path, required=True)
    p.add_argument("--manifest", type=Path, default=run.ROOT / "research/data/reference/bitstamp_source_manifest.json")
    p.add_argument("--track", choices=tuple(run.BARS))
    args = p.parse_args()
    assert not subprocess.check_output(["git", "status", "--porcelain"], cwd=run.ROOT), "run from a clean checkout"
    code_sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=run.ROOT, text=True).strip()
    protocol_commit = subprocess.check_output(
        ["git", "log", "-1", "--format=%H", "--", PROTOCOL_FILE], cwd=run.ROOT, text=True
    ).strip()
    assert len(protocol_commit) == 40
    for track in ([args.track] if args.track else run.BARS):
        run_track(track, args.data, args.archives, args.first_run, args.manifest, args.out / track,
                  code_sha, protocol_commit)


if __name__ == "__main__":
    main()
