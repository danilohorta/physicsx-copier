"""Deprecated: module is intended for internal use only."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from physicsx.copier import _subproject
from physicsx.copier._deprecation import (
    deprecate_member_as_internal,
    deprecate_module_as_internal,
)

if TYPE_CHECKING:
    from physicsx.copier._subproject import *  # noqa: F403


deprecate_module_as_internal(__name__)


def __getattr__(name: str) -> Any:
    if not name.startswith("_"):
        deprecate_member_as_internal(name, __name__)
    return getattr(_subproject, name)
