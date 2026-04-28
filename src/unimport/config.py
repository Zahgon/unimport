from __future__ import annotations

import argparse
import configparser
import contextlib
import dataclasses
import functools
import sys
import typing
from ast import literal_eval
from pathlib import Path

import toml
from pathspec.patterns import GitWildMatchPattern

from unimport import constants as C
from unimport import utils
from unimport.color import TERMINAL_SUPPORT_COLOR
from unimport.enums import ColorSelect
from unimport.exceptions import ConfigFileNotFound, UnknownConfigKeyException, UnsupportedConfigFile

__all__ = ("Config", "ParseConfig")


CONFIG_FILES: dict[str, str] = {
    "setup.cfg": "unimport",
    "pyproject.toml": "tool.unimport",
}

CONFIG_ANNOTATIONS_MAPPING = {
    "sources": list[Path],
    "include": str,
    "exclude": str,
    "gitignore": bool,
    "remove": bool,
    "diff": bool,
    "include_star_import": bool,
    "permission": bool,
    "check": bool,
    "ignore_init": bool,
    "color": str,
    #
    "include-star-import": bool,
    "ignore-init": bool,
}

CONFIG_LIKE_COMMANDS_MAPPING = {
    "include-star-import": "include_star_import",
    "ignore-init": "ignore_init",
}


@dataclasses.dataclass
class Config:
    default_sources: typing.ClassVar[list[Path]] = [Path(".")]  # Not init attribute
    gitignore_patterns: list[GitWildMatchPattern] = dataclasses.field(
        default_factory=list, init=False, repr=False, compare=False
    )  # Not init attribute
    use_color: bool = dataclasses.field(init=False)  # Not init attribute

    sources: list[Path] | None = None
    disable_auto_discovery_config: bool = False
    include: str = C.INCLUDE_REGEX_PATTERN
    exclude: str = C.EXCLUDE_REGEX_PATTERN
    gitignore: bool = False
    remove: bool = False
    diff: bool = False
    include_star_import: bool = False
    permission: bool = False
    check: bool = False
    ignore_init: bool = False
    color: ColorSelect = ColorSelect.AUTO

    @classmethod
    @functools.cache
    def _get_init_fields(cls):
        pass

    def __post_init__(self):
        if self.sources is None:
            self.sources = self.default_sources

        self.diff = self.diff or self.permission
        self.remove = self.remove or not any((self.diff, self.check))
        self.use_color = self.is_use_color(self.color)

        if self.gitignore:
            self.gitignore_patterns = utils.get_exclude_list_from_gitignore()

        if self.ignore_init:
            self.exclude = "|".join([self.exclude, C.INIT_FILE_IGNORE_REGEX])

    def get_paths(self) -> typing.Iterator[Path]:
        for source_path in self.sources:
            yield from utils.list_paths(
                source_path,
                include=self.include,
                exclude=self.exclude,
                gitignore_patterns=self.gitignore_patterns,
            )

    @classmethod
    def get_color_choices(cls) -> list[str]:
        return list(ColorSelect._member_map_.keys())

    @classmethod
    def is_use_color(cls, color: ColorSelect) -> bool:
        pass

    @classmethod
    def build(cls, *, args: dict | None = None, config_context: dict | None = None) -> Config:
        pass


@dataclasses.dataclass
class ParseConfig:
    config_file: Path

    def __post_init__(self):
        if not self.config_file.exists():
            raise ConfigFileNotFound(self.config_file)

        self.config_section = CONFIG_FILES.get(self.config_file.name, None)
        if self.config_section is None:
            raise UnsupportedConfigFile(self.config_file)

    def parse(self) -> dict:
        return getattr(self, f"parse_{self.config_file.suffix.strip('.')}")()

    def parse_cfg(self) -> dict:
        pass

    def parse_toml(self) -> dict:
        pass

    @classmethod
    def parse_args(cls, args: argparse.Namespace) -> Config:
        pass
