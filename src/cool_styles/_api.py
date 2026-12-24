"""Core API for loading, applying, and inspecting cool_styles themes."""

from __future__ import annotations

from collections.abc import Iterator, Mapping
from contextlib import contextmanager
from itertools import cycle, islice
from pathlib import Path
from typing import Any

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import colors

STYLES_DIR: Path = Path(__file__).parent.joinpath("styles")

CONTEXT_SCALES: dict[str, float] = {
    "paper": 0.85,
    "notebook": 1.0,
    "talk": 1.25,
    "poster": 1.55,
}

_STYLE_PREFIX = "cool_styles."


def _available_style_names() -> list[str]:
    """Return sorted stems of all bundled .mplstyle files."""
    return sorted(
        style.stem for style in STYLES_DIR.iterdir() if style.suffix == ".mplstyle"
    )


def get_style_path(style: str | Path) -> str:
    """Resolve a style name or path to a POSIX stylesheet path.

    Parameters
    ----------
    style : str | Path
        A bundled style name (e.g. ``"nordicnight"`` or
        ``"cool_styles.nordicnight"``), or an existing ``.mplstyle`` path.

    Returns
    -------
    str
        POSIX path string pointing to the ``.mplstyle`` file.

    Raises
    ------
    ValueError
        If ``style`` is neither a known bundled style nor an existing file.
    """
    if isinstance(style, Path):
        if style.is_file():
            return style.as_posix()
        raise ValueError(f"Style file not found: {style}")

    name = style.removeprefix(_STYLE_PREFIX)
    candidate = STYLES_DIR.joinpath(f"{name}.mplstyle")
    if candidate.is_file():
        return candidate.as_posix()

    direct = Path(style)
    if direct.is_file():
        return direct.as_posix()

    available = ", ".join(_available_style_names())
    raise ValueError(f"Unknown style '{style}'. Available styles: {available}")


def register() -> list[str]:
    """Register all bundled styles with Matplotlib's style library.

    After registration, styles can be used directly with
    ``plt.style.use("cool_styles.<name>")``.

    Returns
    -------
    list[str]
        List of registered ``"cool_styles.<name>"`` identifiers.
    """
    registered: list[str] = []
    for name in _available_style_names():
        key = f"{_STYLE_PREFIX}{name}"
        path = STYLES_DIR.joinpath(f"{name}.mplstyle")
        params = mpl.rc_params_from_file(
            path, fail_on_error=True, use_default_template=False
        )
        plt.style.library[key] = params
        if key not in plt.style.available:
            plt.style.available.append(key)
        registered.append(key)
    return registered


def _build_rc_overrides(
    style_path: str,
    *,
    preset: str | None = None,
    scale: float | None = None,
    grid: bool | None = None,
    figsize: tuple[float, float] | None = None,
    rc: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Build an rcParams override dictionary for ``use`` and ``context``."""
    overrides: dict[str, Any] = {}

    if preset is not None and scale is not None:
        raise ValueError("Specify either 'preset' or 'scale', not both.")

    factor: float | None = None
    if preset is not None:
        if preset not in CONTEXT_SCALES:
            valid = ", ".join(CONTEXT_SCALES)
            raise ValueError(f"Unknown preset '{preset}'. Choose from: {valid}")
        factor = CONTEXT_SCALES[preset]
    elif scale is not None:
        if scale <= 0:
            raise ValueError(f"'scale' must be positive, got {scale}")
        factor = float(scale)

    if factor is not None and factor != 1.0:
        base = mpl.rc_params_from_file(
            style_path, fail_on_error=True, use_default_template=False
        )
        base_font = float(base.get("font.size", 10.0))
        base_lw = float(base.get("lines.linewidth", 2.0))
        base_grid_lw = float(base.get("grid.linewidth", 0.5))
        overrides["font.size"] = round(base_font * factor, 2)
        overrides["lines.linewidth"] = round(base_lw * factor, 2)
        overrides["grid.linewidth"] = round(base_grid_lw * factor, 2)

    if grid is not None:
        overrides["axes.grid"] = grid

    if figsize is not None:
        overrides["figure.figsize"] = figsize

    if rc is not None:
        overrides.update(rc)

    return overrides


def use(
    style: str | Path,
    *,
    preset: str | None = None,
    scale: float | None = None,
    grid: bool | None = None,
    figsize: tuple[float, float] | None = None,
    rc: Mapping[str, Any] | None = None,
) -> None:
    """Apply a cool_styles theme globally to Matplotlib.

    Parameters
    ----------
    style : str | Path
        Style name (e.g. ``"nordicnight"``) or path to a ``.mplstyle`` file.
    preset : str | None, optional
        Named scaling preset: ``"paper"``, ``"notebook"``, ``"talk"``, or
        ``"poster"``. Mutually exclusive with ``scale``.
    scale : float | None, optional
        Numeric scaling multiplier for fonts and line widths.
    grid : bool | None, optional
        Override ``axes.grid`` on or off.
    figsize : tuple[float, float] | None, optional
        Override ``figure.figsize`` in inches.
    rc : Mapping[str, Any] | None, optional
        Additional Matplotlib rcParams overrides.
    """
    style_path = get_style_path(style)
    overrides = _build_rc_overrides(
        style_path,
        preset=preset,
        scale=scale,
        grid=grid,
        figsize=figsize,
        rc=rc,
    )
    if overrides:
        plt.style.use([style_path, overrides])
    else:
        plt.style.use(style_path)


@contextmanager
def context(
    style: str | Path,
    *,
    preset: str | None = None,
    scale: float | None = None,
    grid: bool | None = None,
    figsize: tuple[float, float] | None = None,
    rc: Mapping[str, Any] | None = None,
) -> Iterator[None]:
    """Temporarily apply a cool_styles theme inside a ``with`` block.

    Parameters
    ----------
    style : str | Path
        Style name (e.g. ``"editorial"``) or path to a ``.mplstyle`` file.
    preset : str | None, optional
        Named scaling preset: ``"paper"``, ``"notebook"``, ``"talk"``, or
        ``"poster"``. Mutually exclusive with ``scale``.
    scale : float | None, optional
        Numeric scaling multiplier for fonts and line widths.
    grid : bool | None, optional
        Override ``axes.grid`` on or off.
    figsize : tuple[float, float] | None, optional
        Override ``figure.figsize`` in inches.
    rc : Mapping[str, Any] | None, optional
        Additional Matplotlib rcParams overrides.
    """
    style_path = get_style_path(style)
    overrides = _build_rc_overrides(
        style_path,
        preset=preset,
        scale=scale,
        grid=grid,
        figsize=figsize,
        rc=rc,
    )
    styles: list[str | dict[str, Any]] = [style_path]
    if overrides:
        styles.append(overrides)
    with plt.style.context(styles):
        yield


def palette(style: str | Path, n: int | None = None) -> list[str]:
    """Return the hex color palette defined by a style's ``axes.prop_cycle``.

    Parameters
    ----------
    style : str | Path
        Style name or path to a ``.mplstyle`` file.
    n : int | None, optional
        If provided, return exactly ``n`` colors (truncating or cycling as
        needed).

    Returns
    -------
    list[str]
        List of ``#rrggbb`` hex color strings.
    """
    if n is not None and n < 0:
        raise ValueError(f"'n' must be non-negative, got {n}")

    style_path = get_style_path(style)
    params = mpl.rc_params_from_file(
        style_path, fail_on_error=True, use_default_template=False
    )
    prop_cycle = params["axes.prop_cycle"]
    hex_colors = [colors.to_hex(entry["color"]) for entry in prop_cycle]

    if n is None:
        return hex_colors
    return list(islice(cycle(hex_colors), n))


def cmap(
    style: str | Path,
    name: str | None = None,
    *,
    continuous: bool = True,
) -> colors.Colormap:
    """Create a Matplotlib Colormap from a style's color palette.

    Parameters
    ----------
    style : str | Path
        Style name or path to a ``.mplstyle`` file.
    name : str | None, optional
        Custom name for the colormap. Defaults to ``"cool_styles_<style>"``.
    continuous : bool, default True
        If ``True``, return a smooth ``LinearSegmentedColormap``; if ``False``,
        return a discrete ``ListedColormap``.

    Returns
    -------
    matplotlib.colors.Colormap
        Colormap constructed from the style's color cycle.
    """
    hex_colors = palette(style)
    if name is None:
        stem = Path(get_style_path(style)).stem
        name = f"cool_styles_{stem}"

    if continuous:
        return colors.LinearSegmentedColormap.from_list(name, hex_colors)
    return colors.ListedColormap(hex_colors, name=name)


def theme_colors(style: str | Path) -> dict[str, Any]:
    """Return key background, foreground, grid, and palette colors for a style.

    Parameters
    ----------
    style : str | Path
        Style name or path to a ``.mplstyle`` file.

    Returns
    -------
    dict[str, Any]
        Dictionary with normalized ``#rrggbb`` hex values for
        ``figure_facecolor``, ``axes_facecolor``, ``text_color``,
        ``edgecolor``, ``grid_color``, and ``palette``.
    """
    style_path = get_style_path(style)
    with plt.style.context(style_path):
        rc = mpl.rcParams
        return {
            "figure_facecolor": colors.to_hex(rc["figure.facecolor"]),
            "axes_facecolor": colors.to_hex(rc["axes.facecolor"]),
            "text_color": colors.to_hex(rc["text.color"]),
            "edgecolor": colors.to_hex(rc["axes.edgecolor"]),
            "grid_color": colors.to_hex(rc["grid.color"]),
            "palette": palette(style_path),
        }
