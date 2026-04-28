import ast
import contextlib

from unimport import constants as C
from unimport import typing as T
from unimport.analyzers.decarators import generic_visit
from unimport.analyzers.utils import first_parent_match, set_tree_parents
from unimport.statement import Name, Scope

__all__ = ("NameAnalyzer",)


class NameAnalyzer(ast.NodeVisitor):
    def visit_ClassDef(self, node) -> None:
        pass

    def visit_FunctionDef(self, node: T.ASTFunctionT) -> None:
        pass

    visit_AsyncFunctionDef = visit_FunctionDef

    @generic_visit
    def visit_Constant(self, node: ast.Constant) -> None:
        pass

    @generic_visit
    def visit_Name(self, node: ast.Name) -> None:
        pass

    @generic_visit
    def visit_Attribute(self, node: ast.Attribute) -> None:
        pass

    @generic_visit
    def visit_Assign(self, node: ast.Assign) -> None:
        pass

    @generic_visit
    def visit_arg(self, node: ast.arg) -> None:
        pass

    @generic_visit
    def visit_Subscript(self, node: ast.Subscript) -> None:
        pass

    @generic_visit
    def visit_Call(self, node: ast.Call) -> None:
        pass

    def join_visit(self, value: str, node: ast.AST, *, mode: str = "eval") -> None:
        """A function that parses the value, copies locations from the node and
        includes them in self.visit."""
        pass

    def traverse(self, tree) -> None:
        self.visit(tree)
