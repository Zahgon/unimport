from __future__ import annotations

from collections.abc import Sequence
from typing import cast

import libcst as cst
import libcst.matchers as m
from libcst.metadata import CodeRange, PositionProvider

from unimport import typing as T
from unimport.statement import Import, ImportFrom

__all__ = ("refactor_string",)


class _RemoveUnusedImportTransformer(cst.CSTTransformer):
    __slots__ = ("unused_imports", "_nodes_to_remove", "_pending_lines", "_pending_lines_stack")

    METADATA_DEPENDENCIES = (PositionProvider,)

    def __init__(self, unused_imports: list[Import | ImportFrom]) -> None:
        super().__init__()

        self.unused_imports = unused_imports
        self._nodes_to_remove: set[int] = set()
        self._pending_lines: list[cst.EmptyLine] = []
        self._pending_lines_stack: list[list[cst.EmptyLine]] = []

    @staticmethod
    def get_import_name_from_attr(attr_node: cst.Attribute) -> str:
        pass

    def is_import_used(self, import_name: str, column: int, location: CodeRange) -> bool:
        pass

    def get_location(self, node: cst.Import | cst.ImportFrom) -> CodeRange:
        pass

    @staticmethod
    def get_rpar(rpar: cst.RightParen | None, location: CodeRange) -> cst.RightParen | None:
        pass

    def leave_import_alike(self, original_node: T.CSTImportT, updated_node: T.CSTImportT) -> T.CSTImportT:
        pass

    @staticmethod
    def leave_StarImport(updated_node: cst.ImportFrom, imp: ImportFrom) -> tuple[cst.ImportFrom, bool]:
        pass

    def leave_Import(self, original_node: cst.Import, updated_node: cst.Import) -> cst.Import:
        pass

    def leave_ImportFrom(self, original_node: cst.ImportFrom, updated_node: cst.ImportFrom) -> cst.ImportFrom:
        pass

    def leave_SimpleStatementLine(
        self,
        original_node: cst.SimpleStatementLine,
        updated_node: cst.SimpleStatementLine,
    ) -> cst.SimpleStatementLine | cst.RemovalSentinel:
        # Check if any child import node was marked for removal
        pass

    # -- Compound statement scope isolation --
    # Push/pop pending lines so that nested statements don't consume
    # pending lines from the outer scope.

    def _push_pending(self) -> None:
        pass

    def _pop_and_apply(self, updated_node: cst.BaseCompoundStatement) -> cst.BaseCompoundStatement:
        pass

    def visit_ClassDef(self, node: cst.ClassDef) -> bool:
        pass

    def leave_ClassDef(
        self, original_node: cst.ClassDef, updated_node: cst.ClassDef
    ) -> cst.BaseStatement | cst.RemovalSentinel:
        pass

    def visit_FunctionDef(self, node: cst.FunctionDef) -> bool:
        pass

    def leave_FunctionDef(
        self, original_node: cst.FunctionDef, updated_node: cst.FunctionDef
    ) -> cst.BaseStatement | cst.RemovalSentinel:
        pass

    def visit_If(self, node: cst.If) -> bool:
        pass

    def leave_If(self, original_node: cst.If, updated_node: cst.If) -> cst.BaseStatement | cst.RemovalSentinel:
        pass

    @staticmethod
    def _is_type_checking_if(node: cst.If) -> bool:
        pass

    @staticmethod
    def _is_body_pass_only(body: cst.BaseSuite) -> bool:
        pass

    def visit_For(self, node: cst.For) -> bool:
        pass

    def leave_For(self, original_node: cst.For, updated_node: cst.For) -> cst.BaseStatement | cst.RemovalSentinel:
        pass

    def visit_While(self, node: cst.While) -> bool:
        pass

    def leave_While(self, original_node: cst.While, updated_node: cst.While) -> cst.BaseStatement | cst.RemovalSentinel:
        pass

    def visit_Try(self, node: cst.Try) -> bool:
        pass

    def leave_Try(self, original_node: cst.Try, updated_node: cst.Try) -> cst.BaseStatement | cst.RemovalSentinel:
        pass

    def visit_TryStar(self, node: cst.TryStar) -> bool:
        pass

    def leave_TryStar(
        self, original_node: cst.TryStar, updated_node: cst.TryStar
    ) -> cst.BaseStatement | cst.RemovalSentinel:
        pass

    def visit_With(self, node: cst.With) -> bool:
        pass

    def leave_With(self, original_node: cst.With, updated_node: cst.With) -> cst.BaseStatement | cst.RemovalSentinel:
        pass

    def leave_Module(self, original_node: cst.Module, updated_node: cst.Module) -> cst.Module:
        pass


def refactor_string(source: str, unused_imports: list[Import | ImportFrom]) -> str:
    if unused_imports:
        wrapper = cst.MetadataWrapper(cst.parse_module(source))
        fixed_module = wrapper.visit(_RemoveUnusedImportTransformer(unused_imports))
        return fixed_module.code

    return source
