from __future__ import annotations

import ast
import typing

import unimport.constants as C
from unimport import utils
from unimport.analyzers.decarators import generic_visit, skip_import
from unimport.analyzers.importable import ImportableNameAnalyzer, SuggestionNameAnalyzer
from unimport.analyzers.utils import set_tree_parents
from unimport.statement import Import, ImportFrom, Name, Scope

__all__ = ("ImportAnalyzer",)


class ImportAnalyzer(ast.NodeVisitor):
    __slots__ = (
        "source",
        "include_star_import",
        "defined_names",
        "any_import_error",
        "if_names",
        "orelse_names",
        "_in_type_checking",
    )

    IGNORE_MODULES_IMPORTS = ("__future__",)
    IGNORE_IMPORT_NAMES = ("__all__", "__doc__", "__name__")

    def __init__(
        self, *, source: str, include_star_import: bool = False, defined_names: set[str] | None = None
    ) -> None:
        self.source = source
        self.include_star_import = include_star_import
        self.defined_names = defined_names or set()

        self.any_import_error = False

        self.if_names: set[str] = set()
        self.orelse_names: set[str] = set()
        self._in_type_checking: bool = False

    def traverse(self, tree) -> None:
        self.visit(tree)

    def visit_def(self, node):
        pass

    visit_ClassDef = visit_FunctionDef = visit_AsyncFunctionDef = visit_def

    @generic_visit
    @skip_import
    def visit_Import(self, node: ast.Import) -> None:
        pass

    @generic_visit
    @skip_import
    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        pass

    @staticmethod
    def _is_type_checking_block(if_node: ast.If) -> bool:
        pass

    @staticmethod
    def _collect_import_names(nodes: list[ast.stmt], *, recursive: bool = True) -> set[str]:
        pass

    def visit_If(self, if_node: ast.If) -> None:
        pass

    def visit_Try(self, node: ast.Try) -> None:
        pass

    @classmethod
    def iget_importable_name(cls, package: str) -> typing.Iterator[str]:
        pass

    def get_suggestions(self, package: str) -> list[str]:
        pass
