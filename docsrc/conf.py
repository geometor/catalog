"""Sphinx configuration for GEOMETOR • catalog."""

from __future__ import annotations

import sys
from pathlib import Path

_SRC_DIR = str(Path(__file__).resolve().parents[1] / "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

from photon_platform.publish.global_conf import *  # noqa: E402, F403

import geometor.catalog as module  # noqa: E402

version = module.__version__

org = "geometor"
org_name = "GEOMETOR"

repo = "catalog"
repo_name = "catalog"

setup_globals(org, org_name, repo, repo_name)  # noqa: F405

if "autoapi.extension" in extensions:  # noqa: F405
    extensions.remove("autoapi.extension")  # noqa: F405

intersphinx_mapping.pop("python", None)  # noqa: F405
intersphinx_mapping.pop("sympy", None)  # noqa: F405
# Prune remote-only inventories during offline local builds
intersphinx_mapping = {  # noqa: F405
    _k: _v
    for _k, _v in intersphinx_mapping.items()  # noqa: F405
    if isinstance(_v, tuple) and len(_v) >= 2 and _v[1] is not None
}

site_title = "GEOMETOR Catalog"
project = site_title
html_title = f"{site_title} • {org_name}"
card_emblem = "_static/medallion.svg"
html_logo = "_static/medallion.svg"
html_favicon = None
html_static_path = ["_static"]
