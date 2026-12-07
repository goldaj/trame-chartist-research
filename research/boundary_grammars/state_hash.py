"""Length-delimited SHA-256 over tagged strings and numeric model parameters."""
from hashlib import sha256
from struct import pack

import numpy as np


class StateHash:
    """Preserve numeric dtype, shape and values, independent of array strides."""

    def __init__(self, *values):
        self._digest = sha256(b"TRAME/model-state/v1\0")
        self.add(*values)

    def _field(self, data):
        self._digest.update(pack(">Q", len(data)))
        self._digest.update(data)

    def add(self, *values):
        for value in values:
            if isinstance(value, str):
                self._digest.update(b"S")
                self._field(value.encode("utf-8"))
                continue
            array = np.asarray(value)
            if array.dtype.kind not in "biuf":
                raise TypeError(f"Unsupported parameter dtype: {array.dtype}")
            dtype = array.dtype.newbyteorder("<")
            self._digest.update(b"A")
            self._field(dtype.str.encode("ascii"))
            self._field(np.asarray(array.shape, dtype="<i8").tobytes())
            self._field(array.astype(dtype, copy=False).tobytes(order="C"))

    def hexdigest(self):
        return self._digest.hexdigest()


def state_hash(*values):
    return StateHash(*values).hexdigest()
