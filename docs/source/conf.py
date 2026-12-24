"""Sphinx configuration for cool_styles documentation."""

from __future__ import annotations

import sys
import tomllib
from pathlib import Path

root_folder = Path(__file__).parents[2]
sys.path.insert(0, str(root_folder.joinpath("src")))


def parse_pyproject(root_path: Path) -> dict:
    """Parse the pyproject.toml file to extract project metadata.

    Parameters
    ----------
    root_path : Path
        The root path of the project containing ``pyproject.toml``.

    Returns
    -------
    dict
        Dictionary containing the ``[project]`` metadata.

    Raises
    ------
    ValueError
        If ``pyproject.toml`` does not contain a ``[project]`` table.
    FileNotFoundError
        If ``pyproject.toml`` does not exist.
    """
    pyproject_path = root_path.joinpath("pyproject.toml")
    with pyproject_path.open("rb") as toml_file:
        toml_content = tomllib.load(toml_file)
    project_table: dict | None = toml_content.get("project")
    if project_table is None:
        raise ValueError(f"Missing [project] table in {pyproject_path}")
    return project_table


pyproject_toml = parse_pyproject(root_folder)

project: str = pyproject_toml.get("name", "cool_styles")
author: str = ", ".join(
    entry.get("name", "") for entry in pyproject_toml.get("authors", [{}])
)
copyright: str = f"2025-2026, {author}"
release: str = pyproject_toml.get("version", "0.0.1")

# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

napoleon_numpy_docstring = True
napoleon_google_docstring = False
autodoc_member_order = "bysource"
autodoc_typehints = "description"

templates_path: list[str] = []
exclude_patterns: list[str] = []

# -- Options for HTML output -------------------------------------------------

html_theme = "furo"
html_title = f"{project} {release}"
html_static_path: list[str] = []
