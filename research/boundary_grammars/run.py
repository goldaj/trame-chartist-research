"""Walk-forward study of BTC segmentation using the frozen TRAME cohorts."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess

import numpy as np
import pandas as pd
import scipy
import sklearn

from research.s3r_exotic import dr8
from research.s3r_d1 import compass_d1
from research.token_grammar import wickchoir
from . import grammar_clocks, grammar_geometry, grammar_learned, grammar_phrases, grammar_threads
from .score import summarize


ROOT = Path(__file__).resolve().parents[2]
PROTOCOL_COMMIT = "90adb7c6bf5b320e91acc31fdf9be5d9eb9e3d5f"
MODULES = dict(geometry=grammar_geometry, phrases=grammar_phrases,
               clocks=grammar_clocks, threads=grammar_threads)
COLUMNS = ["open", "high", "low", "close", "volume"]
BARS = {"h1": dr8.H1, "d1": compass_d1.DAY}
REFERENCE = {
    "h1": ("exotic54", "20261206_s3r_exotic_cut", "cut"),
    "d1": ("daily38", "20261206_s3r_d1_firstpass", "additive"),
}


def digest_file(path):
    return sha256(path.read_bytes()).hexdigest()


def reference_arrays(track, archives):
    folder, experiment, key = REFERENCE[track]
    expected = json.loads((ROOT / "results/experiments" / experiment / "metrics.json").read_text())
    path = archives / folder / "private_predictions.npz"
    digest = sha256()
    with np.load(path, allow_pickle=False) as archive:
        for name in archive.files:
            digest.update(name.encode())
            digest.update(archive[name].tobytes())
        assert digest.hexdigest() == expected["predictions_content_sha256"], folder
        return {k: archive[k] for k in ("t", "y", "prior", key)}, digest.hexdigest()


def native_data(track, folder):
    path, = dr8.files(folder, "H1")
    assert digest_file(path) == dr8.SOURCE
    step = BARS[track]
    end, values = wickchoir.read("H1", folder, dr8.H1)
    if track == "h1":
        ix, target, present = dr8.cohort(end - step, values[:, 3], values[:, 4])
        ix, target = ix[present], target[present]
    else:
        end, values = wickchoir.bars(end, values, step, dr8.H1)
        ix = compass_d1.cohort(end)
        target = ix + 1
    # A discontinuity would need an explicit state reset in all causal parsers.
    assert np.all(np.diff(end) == step)
    assert np.all(end[target] == end[ix] + step)
    assert np.all(end[target] < compass_d1.END)
    obs = pd.DataFrame(values[:ix[-1] + 1], columns=COLUMNS,
                       index=pd.to_datetime(end[:ix[-1] + 1], unit="s", utc=True))
    return obs, ix, end[target], values[target, 3] > values[ix, 3]


def boundaries(name, frame):
    if name == "geometry":
        return np.isclose(frame["fine_log_age"].to_numpy(), np.log(2))
    if name == "threads":
        return frame["visit_length_bin"].to_numpy() == 1
    return frame["boundary" if name == "phrases" else "clause_end"].to_numpy(dtype=bool)


def matrices(obs, ix):
    data, cuts = {}, {}
    for name, mod in MODULES.items():
        for variant, encode in (("dynamic", mod.encode), ("fixed", mod.encode_fixed),
                                ("delayed", mod.encode_delayed)):
            frame = encode(obs)
            assert frame.index.equals(obs.index)
            matrix = frame.to_numpy()[ix]
            assert np.isfinite(matrix).all(), name
            key = f"{name}_{variant}"
            data[key] = matrix
            cuts[key] = boundaries(name, frame)[ix]
    return data, cuts


def append_predictions(outputs, partial, size):
    for key, pred in partial.items():
        assert pred.shape == (size,) and np.isfinite(pred).all(), key
        assert ((0 <= pred) & (pred <= 1)).all(), key
        outputs.setdefault(key, []).append(pred)


def run_track(track, data, archives, output, code_sha):
    ref, reference_digest = reference_arrays(track, archives)
    obs, ix, when, y = native_data(track, data)
    eligible = (when >= np.datetime64("2017", "s").astype(int))
    np.testing.assert_array_equal(when[eligible], ref["t"])
    np.testing.assert_array_equal(y[eligible], ref["y"])
    expected_n = {"h1": 43800, "d1": 1826}
    assert eligible.sum() == expected_n[track]
    features, cuts = matrices(obs, ix)
    folds, rows, outputs = {}, [], {}
    for year in range(2017, 2022):
        start, stop = (np.datetime64(str(x), "s").astype(int) for x in (year, year + 1))
        train = when < start - 20 * BARS[track]
        test = (start <= when) & (when < stop)
        assert when[train].max() + 20 * BARS[track] < when[test].min()
        y_train = y[train]
        prior = float(y_train.mean())
        ref_rows = np.searchsorted(ref["t"], when[test])
        np.testing.assert_array_equal(prior, ref["prior"][ref_rows])
        states = {}
        pred = dict(reference=ref[REFERENCE[track][2]][ref_rows],
                    constant=np.full(test.sum(), prior))
        for name, mod in MODULES.items():
            for variant in ("dynamic", "fixed", "delayed"):
                key = f"{name}_{variant}"
                matrix = features[key]
                tr, ev = matrix[train], matrix[test]
                states[key] = {}
                pred[key] = mod.predict(tr, y_train, ev, state=states[key])
                if variant == "delayed":
                    continue
                fkey = f"{name}_fern_{variant}"
                if name == "geometry":
                    pred[fkey], states[fkey] = pred[key], states[key]
                else:
                    states[fkey] = {}
                    pred[fkey] = grammar_geometry.predict(tr, y_train, ev, state=states[fkey])
        diagnostics = {}
        hmm = grammar_learned.fold_predict(obs, ix, train, test, y_train, diagnostics)
        for variant, p in hmm.items():
            key = "learned_" + ("dynamic" if variant == "learned" else variant)
            pred[key] = p
            states[key] = diagnostics[variant]
        families = (*MODULES, "learned")
        pred["ensemble"] = np.mean([pred[k + "_dynamic"] for k in families], axis=0)
        pred["blend"] = (pred["ensemble"] + pred["reference"]) / 2
        append_predictions(outputs, pred, int(test.sum()))
        folds[str(year)] = dict(train_n=int(train.sum()), test_n=int(test.sum()), prior=prior,
                                last_train_label=int(when[train].max()),
                                first_test_label=int(when[test].min()), states=states)
        rows.append(np.flatnonzero(test))
    idx = np.concatenate(rows)
    packed = {k: np.concatenate(p) for k, p in outputs.items()}
    report = summarize(when[idx], y[idx], ref["prior"], packed)
    for yr, f in folds.items():
        for k, s in f["states"].items():
            if k == "learned_dynamic":
                assert "hmm_fit_sha256" in s
            elif not k.startswith("learned_"):
                assert len(s["fitted_sha256"]) == 64 and len(s["initial_sha256"]) == 64
    output.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(output / "private_predictions.npz", t=when[idx], y=y[idx],
                        prior=ref["prior"], **packed)
    report.update(track=track, source_commit=code_sha, protocol_commit=PROTOCOL_COMMIT,
                  input_sha256=dr8.SOURCE, reference_sha256=reference_digest,
                  python=platform.python_version(), versions=dict(numpy=np.__version__,
                  pandas=pd.__version__, scipy=scipy.__version__, sklearn=sklearn.__version__),
                  folds=folds, boundaries_at_origins={k: int(c[idx].sum()) for k, c in cuts.items()},
                  private_archive_sha256=digest_file(output / "private_predictions.npz"))
    (output / "metrics.json").write_text(json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n")
    print(f"{track}: {len(idx)} predictions per model. Wrote {output / 'metrics.json'}.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, type=Path)
    parser.add_argument("--archives", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    assert not subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT), "run from a clean checkout"
    code_sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    for track in BARS:
        run_track(track, args.data, args.archives, args.out / track, code_sha)


if __name__ == "__main__":
    main()
