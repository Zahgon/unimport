import functools
import re
from typing import cast

from unimport import typing as T

__all__ = ("generic_visit", "skip_import")


def generic_visit(func: T.FunctionT) -> T.FunctionT:
    @functools.wraps(func)
    def wrapper(self, node, *args, **kwargs):
        pass

    return cast(T.FunctionT, wrapper)


def skip_import(func: T.FunctionT) -> T.FunctionT:
    SKIP_IMPORT_COMMENTS_REGEX = "#.*(unimport: {0,1}skip|noqa)"

    @functools.wraps(func)
    def wrapper(self, node, *args, **kwargs):
        pass

    return cast(T.FunctionT, wrapper)
