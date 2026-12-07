"""Causal information-budget phrases and a discrete back-off classifier.

Prices are read at the close of each input bar. A three-letter alphabet codes
its return as down, quiet, or up using an absolute-return scale estimated
before that bar. A rolling order-two coder assigns each new letter a length
in bits before updating its counts. An episode closes on the first letter that
takes its total past the bit budget. Only confirmed episodes enter memory.
"""
from collections import deque
import math

import numpy as np
import pandas as pd

if __package__:
    from .state_hash import StateHash
else:
    from state_hash import StateHash


_COLUMNS = (
    "letter", "previous_letter", "surprise_bin", "open_length_bin",
    "open_balance", "open_switching", "open_bits_bin", "last_balance",
    "last_signature", "penultimate_balance", "penultimate_signature", "boundary",
)
# Cardinalities include the initial sentinels for unobserved letters/phrases.
_RADIX = (4, 4, 7, 9, 5, 3, 10, 6, 61, 6, 61, 2)
_PATHS = ((0, 1, 2), (7, 4, 3, 5), (7, 8, 9, 0))
_PARENT_WEIGHT = 32


def _decoder_hash(prior):
    return StateHash("information-phrases/backoff/v1", _RADIX, _PARENT_WEIGHT, prior)


def _empty_hash():
    digest = _decoder_hash(0.5)
    keys = np.empty(0, dtype=np.int64)
    wins = np.empty(0, dtype=np.float64)
    for levels in _PATHS:
        digest.add(levels)
        for _ in levels:
            digest.add(keys, wins, keys)
    return digest.hexdigest()


def _shape(length, balance, switches):
    # Balance uses the share of directional letters net of the opposite side.
    if length == 0:
        return 2, 0
    direction = 2
    if balance:
        strength = 2 if 3 * abs(balance) >= 2 * length else 1
        direction += strength if balance > 0 else -strength
    transitions = max(1, length - 1)
    switching = int(4 * switches > transitions) + int(3 * switches >= 2 * transitions)
    return direction, switching


def _parse(df, fixed_bars=None, forced=None):
    prices = df["close"].to_numpy(dtype=float)
    if np.any(~np.isfinite(prices)) or np.any(prices <= 0):
        raise ValueError("the phrase parser requires finite positive close prices")
    result = np.zeros((len(prices), len(_COLUMNS)), dtype=np.int16)
    if not len(prices):
        return pd.DataFrame(result, index=df.index, columns=_COLUMNS)

    log_prices = np.log(prices)
    unconditional = np.zeros(3, dtype=int)
    conditional = np.zeros((16, 3), dtype=int)
    totals = np.zeros(16, dtype=int)
    recent = deque()
    absolute_scale = 0.0
    previous = penultimate = 3
    last_balance = older_balance = 5
    last_signature = older_signature = 60
    length = balance = switches = 0
    bits = 0.0
    result[0, :] = (3, 3, 0, 0, 2, 0, 0, 5, 60, 5, 60, 0)
    for i in range(1, len(prices)):
        change = log_prices[i] - log_prices[i - 1]
        deadband = 0.35 * absolute_scale
        letter = 2 if change > deadband else int(change >= -deadband)
        if i == 1:
            absolute_scale = abs(change)
        else:
            absolute_scale += (abs(change) - absolute_scale) / 32

        context = 4 * penultimate + previous
        marginal = (unconditional[letter] + 0.5) / (len(recent) + 1.5)
        probability = (conditional[context, letter] + 6 * marginal) / (totals[context] + 6)
        surprise = -math.log2(probability)
        if len(recent) == 256:
            expired_context, expired_letter = recent.popleft()
            unconditional[expired_letter] -= 1
            conditional[expired_context, expired_letter] -= 1
            totals[expired_context] -= 1
        recent.append((context, letter))
        unconditional[letter] += 1
        conditional[context, letter] += 1
        totals[context] += 1

        if length and letter != previous:
            switches += 1
        length += 1
        balance += letter - 1
        bits += surprise
        direction, switching = _shape(length, balance, switches)
        boundary = length == fixed_bars if fixed_bars is not None else bits >= 8.5 or length == 32
        if forced is not None:
            boundary = bool(forced[i])
        if boundary:
            duration = int(length > 4) + int(length > 6) + int(length > 9)
            older_signature, last_signature = last_signature, (direction * 3 + switching) * 4 + duration
            older_balance, last_balance = last_balance, direction
            length = balance = switches = 0
            bits = 0.0
            direction, switching = 2, 0
        result[i] = (
            letter, previous, min(6, int(surprise)), min(8, length),
            direction, switching, min(9, int(bits)), last_balance, last_signature,
            older_balance, older_signature, int(boundary),
        )
        penultimate, previous = previous, letter
    return pd.DataFrame(result, index=df.index, columns=_COLUMNS)


def encode(df):
    """Segment by variable information content; the maximum length is 32 bars."""
    return _parse(df)


def encode_fixed(df, bars=6):
    """Periodic segmentation control with identical letters, features and memory."""
    if not isinstance(bars, (int, np.integer)) or bars < 1:
        raise ValueError("bars must be a positive integer")
    return _parse(df, fixed_bars=bars)


def encode_delayed(df, lag=31):
    """Apply past phrase boundaries to the presently observed letters."""
    if not isinstance(lag, (int, np.integer)) or lag < 1:
        raise ValueError("lag must be positive")
    earlier = encode(df)["boundary"].to_numpy()
    forced = np.zeros(len(earlier), dtype=bool)
    forced[lag:] = earlier[:-lag]
    return _parse(df, forced=forced)


def _backoff(train, labels, test, levels, prior, digest):
    """Estimate each node on training labels; unseen nodes inherit their parent."""
    posterior = np.full(len(test), prior, dtype=float)
    train_keys = np.zeros(len(train), dtype=np.int64)
    test_keys = np.zeros(len(test), dtype=np.int64)
    if digest is not None:
        digest.add(levels)
    for column in levels:
        train_keys = train_keys * _RADIX[column] + train[:, column]
        test_keys = test_keys * _RADIX[column] + test[:, column]
        keys, inverse = np.unique(train_keys, return_inverse=True)
        wins = np.bincount(inverse, weights=labels)
        counts = np.bincount(inverse)
        if digest is not None:
            digest.add(keys, wins, counts)
        positions = np.searchsorted(keys, test_keys)
        safe = np.minimum(positions, len(keys) - 1)
        seen = keys[safe] == test_keys
        node = safe[seen]
        posterior[seen] = (wins[node] + _PARENT_WEIGHT * posterior[seen]) / (counts[node] + _PARENT_WEIGHT)
    return posterior


def predict(x_train, y_train, x_test, *, state=None):
    """Predict with three back-off memories; pass raw, unscaled encoded columns."""
    train = np.asarray(x_train, dtype=np.int64)
    test = np.asarray(x_test, dtype=np.int64)
    labels = np.ravel(np.asarray(y_train, dtype=float))
    if train.shape != (len(labels), len(_COLUMNS)) or test.ndim != 2 or test.shape[1] != len(_COLUMNS):
        raise ValueError("expected columns in the order returned by encode and one label per training row")
    if state is not None:
        state["initial_sha256"] = _empty_hash()
    if not len(train):
        if state is not None:
            state["fitted_sha256"] = state["initial_sha256"]
        return np.full(len(test), 0.5)
    prior = (labels.sum() + 1) / (len(labels) + 2)
    digest = _decoder_hash(prior) if state is not None else None
    recent_letters, current_phrase, previous_phrases = (
        _backoff(train, labels, test, levels, prior, digest) for levels in _PATHS
    )
    if digest is not None:
        state["fitted_sha256"] = digest.hexdigest()
    return (recent_letters + current_phrase + previous_phrases) / 3
