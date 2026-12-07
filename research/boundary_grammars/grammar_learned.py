"""Train-only categorical HMM, with forward-only state boundaries at prediction time.

The smoother is used exclusively by unsupervised EM on the training prefix.
Labels are accepted only for the downstream supervised direction decoder.
"""
import hashlib

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits


def _letters(df):
    close = df.close.astype(float)
    prev = close.shift().fillna(df.open)
    span = np.log(np.maximum(df.high, prev) / np.minimum(df.low, prev))
    scale = span.ewm(span=48, adjust=False).mean().shift()
    direction = np.sign(close - prev).to_numpy(dtype=int) + 1
    return (2 * direction + span.gt(scale).to_numpy(dtype=int)).astype(np.intp)


def _row_sums_to_one(arr):
    return arr / arr.sum(axis=-1, keepdims=True)


def _scan(matrices, initial):
    """Apply small positive matrices in order; block products keep Python off the hot path."""
    n = matrices.shape[0]
    if n == 0:
        return np.empty((0, len(initial)))
    block_size = 48
    states = len(initial)
    nblocks = (n + block_size - 1) // block_size
    padding = nblocks * block_size - n
    if padding:
        pad = np.broadcast_to(np.eye(states), (padding, states, states))
        matrices = np.concatenate([matrices, pad])
    blocks = matrices.reshape(nblocks, block_size, states, states)
    prefixes = np.empty_like(blocks)
    prefixes[:, 0] = blocks[:, 0]
    for t in range(1, block_size):
        product = prefixes[:, t-1] @ blocks[:, t]
        # Scalar normalization preserves relative state masses for all initial priors.
        prefixes[:, t] = product / product.sum(axis=(1, 2), keepdims=True)
    starts = np.empty((nblocks, states))
    start = initial
    for group in range(nblocks):
        starts[group] = start
        start = _row_sums_to_one(start @ prefixes[group, -1])
    values = np.einsum("bi,btij->btj", starts, prefixes)
    return _row_sums_to_one(values.reshape(-1, states)[:n])


def _matrices(letters, trans, emissions):
    return trans[None, :, :] * emissions[:, letters].T[:, None, :]


def _checksum(*arrays):
    digest = hashlib.sha256()
    for values in arrays:
        values = np.ascontiguousarray(values, dtype="<f8")
        digest.update(str(values.shape).encode("ascii") + b"\n")
        digest.update(values.tobytes())
    return digest.hexdigest()


def _fit_hmm(letters):
    # Symbol order is down-low, down-high, flat-low, flat-high, up-low, up-high.
    # States begin as low-range, down-weighted and up-weighted regimes.
    emissions = _row_sums_to_one(np.array([
        [3., 1., 4., 1., 3., 1.],
        [2., 5., 1., 1., 1., 2.],
        [1., 2., 1., 1., 2., 5.],
    ]))
    trans = np.full((3, 3), 0.08)
    np.fill_diagonal(trans, 0.84)
    prior = np.full(3, 1/3)
    initial_hash = _checksum(prior, trans, emissions)
    for _ in range(6):
        mats = _matrices(letters, trans, emissions)
        # At t=0 the prior predicts the first symbol directly.
        mats[0] = np.diag(emissions[:, letters[0]])
        alpha = _scan(mats, prior)
        beta = np.ones_like(alpha)
        beta[:-1] = _scan(mats[:0:-1].transpose(0, 2, 1), np.ones(3))[::-1]
        gamma = _row_sums_to_one(alpha * beta)
        xi = alpha[:-1, :, None] * mats[1:] * beta[1:, None, :]
        xi /= xi.sum(axis=(1, 2), keepdims=True)
        trans = _row_sums_to_one(xi.sum(axis=0) + 1.0)
        counts = np.stack([np.bincount(letters, weights=g, minlength=6) for g in gamma.T])
        emissions = _row_sums_to_one(counts + 0.5)
    return trans, emissions, gamma.mean(axis=0), initial_hash


def _filtered(letters, trans, emissions, prior):
    mats = _matrices(letters, trans, emissions)
    mats[0] = np.diag(emissions[:, letters[0]])
    return _scan(mats, prior)


def _representation(posterior, periodic, lag=0):
    n = len(posterior)
    states = posterior.argmax(axis=1)
    if lag:
        # Only the change schedule is displaced. The posterior and all
        # within-episode statistics still refer to the current observations.
        states = states[np.maximum(np.arange(n) - lag, 0)]
    new = np.arange(n) % 6 == 0 if periodic else np.r_[True, states[1:] != states[:-1]]
    row = np.arange(n)
    start = np.maximum.accumulate(np.where(new, row, 0))
    age = row - start + 1
    csum = np.vstack([np.zeros(3), posterior.cumsum(axis=0)])
    mean = (csum[row + 1] - csum[start]) / age[:, None]
    # Prior episode summaries are available at the start of the next episode.
    previous = np.maximum(start - 1, 0)
    has_previous = start > 0
    prev_mean = mean[previous] * has_previous[:, None]
    prev_log_age = np.log1p(age[previous]) * has_previous
    x = np.column_stack([posterior, mean, posterior - posterior[start],
                         np.log1p(age), new, prev_mean, prev_log_age])
    return x, new


def _decode(x, y, train_positions, test_positions):
    scale = StandardScaler().fit(x[train_positions])
    scale_hash = _checksum(scale.mean_, scale.var_, scale.scale_)
    if not np.any(y != y[0]):
        constant = (y.sum() + 1) / (len(y) + 2)
        return np.full(len(test_positions), constant), _checksum([constant]), scale_hash
    model = LogisticRegression(C=0.1, solver="lbfgs", max_iter=200)
    model.fit(scale.transform(x[train_positions]), y)
    p = model.predict_proba(scale.transform(x[test_positions]))[:, 1]
    return p, _checksum(model.classes_, model.coef_, model.intercept_), scale_hash


def fold_predict(df, origin_positions, train_mask, test_mask, y_train, diagnostics=None):
    """Return probabilities per arm. Optional dict collects cut rates on test observations."""
    origin_positions = np.asarray(origin_positions, dtype=int)
    train_mask = np.asarray(train_mask, dtype=bool)
    test_mask = np.asarray(test_mask, dtype=bool)
    train_rows = origin_positions[train_mask]
    test_rows = origin_positions[test_mask]
    y_train = np.asarray(y_train).reshape(-1)
    if len(y_train) != len(train_rows) or not len(train_rows) or not len(test_rows):
        raise ValueError("expected training labels aligned to TRAIN and nonempty TRAIN/TEST")
    if np.any(np.diff(origin_positions) <= 0) or train_rows[-1] >= test_rows[0]:
        raise ValueError("origin positions must be increasing with TRAIN strictly before TEST")
    letters = _letters(df.iloc[:test_rows[-1]+1])
    trans, emissions, occupancy, initial_hash = _fit_hmm(letters[:train_rows[-1]+1])
    posterior = _filtered(letters, trans, emissions, np.full(3, 1/3))
    # If all transition rows equal occupancy there is no state memory: this
    # vectorized Bayes update is exactly a forward pass from the same occupancy.
    independent = _row_sums_to_one(emissions[:, letters].T * occupancy)
    predictions = {}
    with threadpool_limits(limits=1, user_api="blas"):
        for name, probs, periodic in (("learned", posterior, False),
                                      ("fixed", posterior, True),
                                      ("fixed_transition", independent, False),
                                      ("delayed", posterior, False)):
            x, cuts = _representation(probs, periodic, lag=31 if name == "delayed" else 0)
            predictions[name], decoder_hash, scaler_hash = _decode(x, y_train, train_rows, test_rows)
            if diagnostics is not None:
                observed = cuts[test_rows]
                interval = cuts[test_rows[0]:test_rows[-1]+1]
                used_trans = np.broadcast_to(occupancy, (3, 3)) if name == "fixed_transition" else trans
                used_prior = occupancy if name == "fixed_transition" else np.full(3, 1/3)
                diagnostics[name] = dict(hmm_initial_sha256=initial_hash,
                                         hmm_fit_sha256=_checksum(np.full(3, 1/3), trans, emissions, occupancy),
                                         hmm_filter_sha256=_checksum(used_prior, used_trans, emissions),
                                         decoder_sha256=decoder_hash, scaler_sha256=scaler_hash,
                                         n_test=len(observed), n_boundaries=int(observed.sum()),
                                         boundary_rate=float(observed.mean()),
                                         interval_bars=len(interval),
                                         interval_boundaries=int(interval.sum()),
                                         interval_boundary_rate=float(interval.mean()))
    return predictions
