"""Interactive preview and gallery helpers for cool_styles."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.patches import FancyBboxPatch

from cool_styles._api import (
    _available_style_names,
    context,
    get_style_path,
    theme_colors,
)


def preview(
    style: str | Path,
    *,
    show: bool = False,
) -> tuple[Figure, np.ndarray]:
    """Render a 4-panel preview figure for a single style.

    Parameters
    ----------
    style : str | Path
        Style name (e.g. ``"nordicnight"``) or path to a ``.mplstyle`` file.
    show : bool, default False
        If ``True``, call ``plt.show()`` before returning.

    Returns
    -------
    tuple[Figure, numpy.ndarray]
        The created Matplotlib ``Figure`` and 2x2 array of ``Axes``.
    """
    style_path = get_style_path(style)
    style_label = Path(style_path).stem
    rng = np.random.default_rng(42)

    with context(style_path):
        fig, axs = plt.subplots(2, 2, figsize=(10.5, 6.2), layout="constrained")
        fig.suptitle(f"cool_styles: {style_label}")

        # 1. Line curves
        ax_line = axs[0, 0]
        x = np.linspace(0, 10, 120)
        colors_list = theme_colors(style_path)["palette"]
        for i in range(len(colors_list)):
            ax_line.plot(x, np.sin(x + i * 0.6) + i * 0.35, label=f"Series {i + 1}")
        ax_line.set_title("Lines")
        ax_line.set_xlabel("x")
        ax_line.set_ylabel("y")
        ax_line.legend(ncol=2, fontsize="small")

        # 2. Scatter plot
        ax_scatter = axs[0, 1]
        for i in range(min(3, len(colors_list))):
            xs = rng.normal(loc=i * 1.3, scale=0.8, size=60)
            ys = rng.normal(loc=i * 0.9, scale=0.8, size=60)
            ax_scatter.scatter(xs, ys, label=f"Group {i + 1}", alpha=0.85)
        ax_scatter.set_title("Scatter")
        ax_scatter.set_xlabel("Feature A")
        ax_scatter.set_ylabel("Feature B")
        ax_scatter.legend(fontsize="small")

        # 3. Grouped bars
        ax_bar = axs[1, 0]
        categories = np.arange(5)
        width = 0.25
        for i in range(min(3, len(colors_list))):
            vals = rng.integers(8, 28, size=5)
            ax_bar.bar(categories + i * width, vals, width, label=f"Q{i + 1}")
        ax_bar.set_xticks(categories + width, ["A", "B", "C", "D", "E"])
        ax_bar.set_title("Bar Chart")
        ax_bar.set_ylabel("Value")
        ax_bar.legend(fontsize="small")

        # 4. Palette swatches
        ax_swatch = axs[1, 1]
        ax_swatch.set_title("Palette Swatches")
        ax_swatch.set_xlim(0, len(colors_list))
        ax_swatch.set_ylim(0, 1)
        ax_swatch.axis("off")
        for idx, hex_color in enumerate(colors_list):
            patch = FancyBboxPatch(
                (idx + 0.08, 0.22),
                0.84,
                0.56,
                boxstyle="round,pad=0.02,rounding_size=0.06",
                facecolor=hex_color,
                edgecolor="none",
            )
            ax_swatch.add_patch(patch)
            ax_swatch.text(
                idx + 0.5,
                0.10,
                hex_color.upper(),
                ha="center",
                va="center",
                fontsize="x-small",
                family="monospace",
            )

    if show:
        plt.show()
    return fig, axs


def show_all(
    styles: Sequence[str] | None = None,
    *,
    show: bool = False,
) -> tuple[Figure, list[Axes]]:
    """Render a compact visual gallery comparing multiple styles side by side.

    Parameters
    ----------
    styles : Sequence[str] | None, optional
        List of style names to include. Defaults to all available styles.
    show : bool, default False
        If ``True``, call ``plt.show()`` before returning.

    Returns
    -------
    tuple[Figure, list[Axes]]
        The created Matplotlib ``Figure`` and list of per-style ``Axes``.
    """
    style_names = list(styles) if styles is not None else _available_style_names()
    if not style_names:
        raise ValueError("No styles provided to display.")

    n_styles = len(style_names)
    fig, raw_axs = plt.subplots(
        nrows=n_styles,
        ncols=1,
        figsize=(10.0, max(1.0 * n_styles, 2.0)),
        layout="constrained",
    )
    axs: list[Axes] = [raw_axs] if n_styles == 1 else list(raw_axs)

    x = np.linspace(0, 2 * np.pi, 80)

    for ax, style_name in zip(axs, style_names, strict=True):
        tc = theme_colors(style_name)
        pal = tc["palette"]
        ax.set_facecolor(tc["axes_facecolor"])
        for spine in ax.spines.values():
            spine.set_edgecolor(tc["edgecolor"])
            spine.set_linewidth(0.8)

        ax.set_xlim(0, 10)
        ax.set_ylim(0, 1)
        ax.set_xticks([])
        ax.set_yticks([])

        # Style label on the left
        ax.text(
            0.25,
            0.5,
            style_name,
            color=tc["text_color"],
            fontsize=11,
            fontweight="bold",
            va="center",
            ha="left",
        )

        # Mini curve preview in the middle
        x_curve = np.linspace(2.4, 5.2, len(x))
        for idx, hex_color in enumerate(pal[:4]):
            y_curve = 0.5 + 0.28 * np.sin(x + idx * 0.7)
            ax.plot(x_curve, y_curve, color=hex_color, linewidth=1.8)

        # Color swatches on the right
        swatch_start = 5.6
        swatch_span = 4.1
        step = swatch_span / max(len(pal), 1)
        for idx, hex_color in enumerate(pal):
            patch = FancyBboxPatch(
                (swatch_start + idx * step + 0.04, 0.22),
                step - 0.08,
                0.56,
                boxstyle="round,pad=0.01,rounding_size=0.05",
                facecolor=hex_color,
                edgecolor="none",
            )
            ax.add_patch(patch)

    if show:
        plt.show()
    return fig, axs
