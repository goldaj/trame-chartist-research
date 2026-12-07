"""Scores on the same target bars and paired calendar-month bootstrap."""
import numpy as np


_REPLICATES = 20_000
_SEED = 20261207
_CORRECTED_ALPHA = .05 / 24
_DELAYED_ALPHA = .05 / 10


def _scores(truth, direction):
    positives, negatives = int(truth.sum()), int((~truth).sum())
    tp = int((truth & direction).sum())
    tn = int((~truth & ~direction).sum())
    up = tp / positives if positives else None
    down = tn / negatives if negatives else None
    return {
        "ba": (up + down) / 2 if positives and negatives else None,
        "accuracy": (tp + tn) / len(truth),
        "recall_up": up, "recall_nonup": down,
        "n": len(truth), "n_up": positives,
    }


def _pairs(names):
    # The 12 primary contrasts per horizon share the correction across H1 and D1.
    available = set(names)
    for family in ("geometry", "phrases", "clocks", "threads", "learned"):
        for variant in (family, family + "_fern"):
            candidate = variant + "_dynamic"
            for control in (variant + "_fixed", "reference"):
                if candidate in available and control in available:
                    yield candidate, control, "primary" if variant == family else "exploratory"
        dynamic, delayed = family + "_dynamic", family + "_delayed"
        if {dynamic, delayed} <= available:
            yield dynamic, delayed, "delayed"
    for candidate in ("ensemble", "blend"):
        if candidate in available:
            yield candidate, "reference", "primary"
    if {"learned_dynamic", "learned_fixed_transition"} <= available:
        yield "learned_dynamic", "learned_fixed_transition", "exploratory"


def _bootstrap(y, directions, month_id, month_count):
    # MONTH x MODEL counts, then resample months on a common draw for every
    # candidate. Shared denominators must be recomputed for each draw.
    class_counts = np.stack([
        np.bincount(month_id[mask], minlength=month_count) for mask in (y, ~y)
    ], axis=1)
    counts = np.stack([
        np.bincount(month_id[mask], minlength=month_count)
        for direction in directions for mask in (y & direction, ~y & ~direction)
    ], axis=1)
    rng = np.random.default_rng(_SEED)
    scores = np.full((_REPLICATES, len(directions)), np.nan)
    probs = np.full(month_count, 1 / month_count)
    for start in range(0, _REPLICATES, 256):
        end = min(_REPLICATES, start + 256)
        copies = rng.multinomial(month_count, probs, size=end - start)
        denominators = copies @ class_counts
        numerators = copies @ counts
        valid = np.all(denominators > 0, axis=1)
        block = scores[start:end]
        block[valid] = .5 * (
            numerators[valid, 0::2] / denominators[valid, 0, None]
            + numerators[valid, 1::2] / denominators[valid, 1, None]
        )
    return scores[np.isfinite(scores[:, 0])]


def summarize(t, y, prior, predictions):
    """Return metrics for probabilities p with the repository rule up iff p > prior.

    t is the UTC Unix timestamp (seconds) of each target. Every model must
    forecast every target. A replicate with only one true class has undefined
    balanced accuracy and is dropped for all models on exactly the same draw.
    """
    stamps = np.asarray(t)
    target = np.asarray(y)
    prior = np.asarray(prior, dtype=float)
    if stamps.ndim != 1 or not len(stamps) or stamps.dtype.kind not in "iu":
        raise ValueError("expected a nonempty vector of UTC target seconds")
    if len(np.unique(stamps)) != len(stamps):
        raise ValueError("target timestamps must be unique")
    if target.shape != stamps.shape or not np.all(np.isin(target, (0, 1))):
        raise ValueError("expected one binary label per target")
    y = target.astype(bool)
    if not y.any() or y.all():
        raise ValueError("balanced accuracy requires both target classes")
    if prior.shape != y.shape or not np.all((prior >= 0) & (prior <= 1)):
        raise ValueError("expected one valid training prior per target")
    if "reference" not in predictions:
        raise ValueError("a reference forecast is required")
    names = list(predictions)
    probs = {}
    for name in names:
        p = np.asarray(predictions[name], dtype=float)
        if p.shape != y.shape or not np.all((p >= 0) & (p <= 1)):
            raise ValueError(f"expected a finite forecast in [0, 1] for every target: {name}")
        probs[name] = p

    dates = stamps.astype("datetime64[s]")
    year_ids = dates.astype("datetime64[Y]").astype(int) + 1970
    years = {str(year): year_ids == year for year in np.unique(year_ids)}
    months, month_id = np.unique(dates.astype("datetime64[M]"), return_inverse=True)
    direction = {name: p > prior for name, p in probs.items()}
    scores = {}
    for name, calls in direction.items():
        scores[name] = {
            **_scores(y, calls),
            "brier": float(np.mean((probs[name] - y) ** 2)),
            "changed_vs_reference": int((calls != direction["reference"]).sum()),
            "by_year": {year: _scores(y[mask], calls[mask]) for year, mask in years.items()},
        }

    boot = _bootstrap(y, list(direction.values()), month_id, len(months))
    index = {name: i for i, name in enumerate(names)}
    contrasts = {}
    for model, control, family in _pairs(names):
        a, b = scores[model], scores[control]
        difference = boot[:, index[model]] - boot[:, index[control]]
        alpha = _DELAYED_ALPHA if family == "delayed" else _CORRECTED_ALPHA
        low, high, corrected = np.quantile(difference, [.025, .975, alpha])
        year_deltas = {
            year: a["by_year"][year]["ba"] - b["by_year"][year]["ba"]
            for year in years if a["by_year"][year]["ba"] is not None
        }
        correct_a, correct_b = direction[model] == y, direction[control] == y
        contrasts[f"{model}_vs_{control}"] = {
            "delta": a["ba"] - b["ba"], "ci95": [float(low), float(high)],
            "lower_corrected": float(corrected),
            "years_positive": sum(value > 0 for value in year_deltas.values()),
            "years_compared": len(year_deltas), "by_year_delta": year_deltas,
            "corrections": int((correct_a & ~correct_b).sum()),
            "degradations": int((~correct_a & correct_b).sum()),
            "primary": family == "primary", "family": family, "lower_quantile": alpha,
        }

    return {
        "n": len(y), "coverage": 1.0, "dates": [str(dates.min()), str(dates.max())],
        "months": len(months), "scores": scores, "contrasts": contrasts,
        "bootstrap": {"unit": "month_utc", "seed": _SEED, "replicates": _REPLICATES,
                      "valid": len(boot), "primary_family_size": 24,
                      "one_sided_alpha": _CORRECTED_ALPHA, "delayed_family_size": 10,
                      "delayed_one_sided_alpha": _DELAYED_ALPHA},
    }
