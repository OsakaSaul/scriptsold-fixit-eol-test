"""A tiny settings merger, pinned to Python 3.8 (end of life 2024-10-07): a Scriptsold Fix-it test repository."""
from collections.abc import Mapping

from dist.compat import is_callable


def merge(a, b):
    if not isinstance(a, Mapping) or not isinstance(b, Mapping):
        raise TypeError("merge needs two mappings")
    out = dict(a)
    out.update(b)
    return out


def run(fn):
    return fn() if is_callable(fn) else None
