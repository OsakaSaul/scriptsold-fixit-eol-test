import collections
import collections.abc


def is_callable(x):
    return isinstance(x, collections.abc.Callable)
