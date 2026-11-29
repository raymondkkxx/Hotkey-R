# -*- coding: utf-8 -*-
"""
Shared data models for Python Requirements Exporter.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class PackageEntry:
    """Represents a single dependency item through extraction, verification, and export."""

    raw_line: str
    line: str
    name: str
    cuda_tag: str = ""
    status: str = "pending"  # pending | ok | fixed | warning | skipped
    message: str = ""
    included: bool = True

    @property
    def is_commented(self) -> bool:
        return self.status == "warning"


@dataclass
class EnvDetectResult:
    """Result of inspecting whether a directory is a Python runtime/venv."""

    is_env: bool = False
    python_exe: str = ""
    site_packages: str = ""
    py_ver_hint: str = ""
    env_kind: str = ""  # portable | venv | conda | ""


@dataclass
class ScanSummary:
    """Summary of a scan or export pipeline run."""

    mode: str = ""  # env | project
    py_ver_hint: str = ""
    cuda_tag: str = ""
    py_file_count: int = 0
    skipped_envs: List[str] = field(default_factory=list)
    packages: List[PackageEntry] = field(default_factory=list)
