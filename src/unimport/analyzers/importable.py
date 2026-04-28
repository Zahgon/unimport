from __future__ import annotations

import ast

import unimport.constants as C
import unimport.typing as T
from unimport.analyzers.decarators import generic_visit
from unimport.analyzers.utils import first_parent_match

__all__ = (
    "ImportableNameAnalyzer",
    "SuggestionNameAnalyzer",
)

from unimport.statement import Name, Scope


class ImportableNameAnalyzer(ast.NodeVisitor):
    __slots__ = ("importable_nodes",)

    def __init__(self) -> None:
        self.importable_nodes: list[ast.Constant] = []  # nodes on the __all__ list

    def traverse(self, tree):
        self.visit(tree)

    @generic_visit
    def visit_Assign(self, node: ast.Assign) -> None:
        pass

    @generic_visit
    def visit_Expr(self, node: ast.Expr) -> None:
        pass


class SuggestionNameAnalyzer(ast.NodeVisitor):
    __slots__ = ("suggestions_nodes",)

    def __init__(self) -> None:
        self.suggestions_nodes: list[T.ASTImportableT] = []  # nodes on the CFN

    def traverse(self, tree):
        self.visit(tree)

    @generic_visit
    def visit_def(self, node: T.CFNT) -> None:
        pass

    visit_ClassDef = visit_FunctionDef = visit_AsyncFunctionDef = visit_def

    @generic_visit
    def visit_Import(self, node: ast.Import) -> None:
        pass

    @generic_visit
    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        pass

    @generic_visit
    def visit_Assign(self, node: ast.Assign) -> None:
        pass


class ImportableNameWithScopeAnalyzer(ImportableNameAnalyzer):
    def traverse(self, tree):
        super().traverse(tree)

        for node in self.importable_nodes:
            Name.register(lineno=node.lineno, name=node.value, node=node, is_all=True)

    def visit_def(self, node: T.CFNT) -> None:
        pass

    visit_ClassDef = visit_FunctionDef = visit_AsyncFunctionDef = visit_def
