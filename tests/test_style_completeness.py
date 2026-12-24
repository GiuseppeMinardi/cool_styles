import re
from pathlib import Path

import pytest

import matplotlib as mpl

import cool_styles

CONFIG_PATTERN: re.Pattern[str] = re.compile(
    pattern=r"^\s*([^:\s]+(?:\.[^:\s]+)*)\s*:\s*([^#\n\r]*)(?:\s*#.*)?\s*$"
)

REQUIRED_RCPARAMS = frozenset(
    [
        "figure.figsize",
        "figure.dpi",
        "figure.constrained_layout.use",
        "font.size",
        "axes.axisbelow",
        "axes.spines.top",
        "axes.spines.right",
        "axes.prop_cycle",
        "axes.grid",
        "grid.linestyle",
        "grid.linewidth",
        "grid.alpha",
        "legend.fancybox",
        "image.cmap",
        "hist.bins",
        "savefig.format",
        "savefig.transparent",
        "legend.columnspacing",
        "savefig.dpi",
        "legend.frameon",
        "lines.linewidth",
        "axes.grid.which",
        "legend.framealpha",
    ]
)


def parse_rcparam_line(style_text: str) -> tuple[str, str] | None:
    """Parse a line from a matplotlib style file.

    Parameters
    ----------
    style_text : str
        A single line from a style file.

    Returns
    -------
    tuple[str, str] | None
        Tuple of (key, value) if line contains a valid rcParam, None otherwise.
    """
    stripped = style_text.strip()
    if not stripped or stripped.startswith("#"):
        return None

    match = CONFIG_PATTERN.match(stripped)
    if match:
        key = match.group(1).strip()
        value = match.group(2).strip()
        return key, value
    return None


def get_defined_rcparams(stylesheet_path: Path) -> set[str]:
    """Extract all rcParam keys defined in a stylesheet.

    Parameters
    ----------
    stylesheet_path : Path
        Path to the matplotlib style file.

    Returns
    -------
    set[str]
        Set of rcParam keys found in the file.
    """
    defined_params: set[str] = set()

    with stylesheet_path.open("r", encoding="utf-8") as f:
        for line in f:
            parsed = parse_rcparam_line(line)
            if parsed:
                defined_params.add(parsed[0])

    return defined_params


def assert_style_completeness(style_name: str, stylesheet_path: str) -> None:
    """Assert that a style file defines all required rcParams."""
    path = Path(stylesheet_path)

    if not path.exists():
        pytest.fail(f"Stylesheet {path} does not exist")

    defined_params = get_defined_rcparams(path)
    missing_params = REQUIRED_RCPARAMS - defined_params

    if missing_params:
        sorted_missing = sorted(missing_params)
        pytest.fail(
            f"Style '{style_name}' missing required rcParams: {', '.join(sorted_missing)}"
        )


def test_all_styles_exported():
    """Verify every .mplstyle file in available_styles is exported on cool_styles."""
    assert len(cool_styles.available_styles) > 0
    for style_name in cool_styles.available_styles:
        assert hasattr(cool_styles, style_name), (
            f"Style '{style_name}' is missing from cool_styles exports"
        )
        style_path = Path(getattr(cool_styles, style_name))
        assert style_path.is_file(), f"Style path does not exist: {style_path}"


@pytest.mark.parametrize("style_name", cool_styles.available_styles)
def test_style_completeness(style_name: str):
    """Test that each style defines all required rcParams."""
    stylesheet_path = getattr(cool_styles, style_name)
    assert_style_completeness(style_name, stylesheet_path)


@pytest.mark.parametrize("style_name", cool_styles.available_styles)
def test_style_valid_rcparams(style_name: str):
    """Verify matplotlib parses every rcParam in the style file without errors."""
    stylesheet_path = getattr(cool_styles, style_name)
    params = mpl.rc_params_from_file(
        stylesheet_path, fail_on_error=True, use_default_template=False
    )
    assert len(params) > 0
