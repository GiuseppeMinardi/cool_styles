from pathlib import Path

import pytest

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import colors

import cool_styles


@pytest.fixture(autouse=True)
def reset_rcparams():
    """Restore Matplotlib rcParams after each test."""
    yield
    mpl.rcdefaults()


def test_styles_registered_with_matplotlib():
    """Importing cool_styles registers every style under 'cool_styles.<name>'."""
    for name in cool_styles.available_styles:
        key = f"cool_styles.{name}"
        assert key in plt.style.available
        assert key in plt.style.library

    with plt.style.context("cool_styles.nordicnight"):
        assert colors.to_hex(mpl.rcParams["figure.facecolor"]) == "#161b22"


def test_get_style_path_variants():
    """get_style_path resolves short names, dotted names, and Path objects."""
    expected = cool_styles.nordicnight
    assert cool_styles.get_style_path("nordicnight") == expected
    assert cool_styles.get_style_path("cool_styles.nordicnight") == expected
    assert cool_styles.get_style_path(Path(expected)) == expected
    assert cool_styles.get_style_path(expected) == expected


def test_get_style_path_invalid():
    """Unknown style names raise a helpful ValueError."""
    with pytest.raises(ValueError, match="Unknown style"):
        cool_styles.get_style_path("does_not_exist")

    with pytest.raises(ValueError, match="Style file not found"):
        cool_styles.get_style_path(Path("nonexistent_file.mplstyle"))


def test_context_and_overrides():
    """context() applies theme + scaling presets + overrides only inside block."""
    default_font = mpl.rcParams["font.size"]
    with cool_styles.context(
        "editorial",
        preset="talk",
        grid=False,
        figsize=(6.0, 4.0),
        rc={"lines.linestyle": "--"},
    ):
        assert colors.to_hex(mpl.rcParams["figure.facecolor"]) == "#fbf8f3"
        assert mpl.rcParams["font.size"] == pytest.approx(12.5)
        assert mpl.rcParams["axes.grid"] is False
        assert list(mpl.rcParams["figure.figsize"]) == [6.0, 4.0]
        assert mpl.rcParams["lines.linestyle"] == "--"

    assert mpl.rcParams["font.size"] == default_font


def test_use_global_with_numeric_scale():
    """use() applies style and numeric scale globally."""
    cool_styles.use("synthdark", scale=1.5, grid=False)
    assert colors.to_hex(mpl.rcParams["figure.facecolor"]) == "#0f1020"
    assert mpl.rcParams["font.size"] == pytest.approx(15.0)
    assert mpl.rcParams["lines.linewidth"] == pytest.approx(3.0)
    assert mpl.rcParams["axes.grid"] is False


def test_context_validation_errors():
    """Invalid preset/scale combinations raise ValueError."""
    with pytest.raises(ValueError, match="not both"), cool_styles.context(
        "editorial", preset="talk", scale=1.2
    ):
        pass

    with pytest.raises(ValueError, match="Unknown preset"), cool_styles.context(
        "editorial", preset="giant"
    ):
        pass

    with pytest.raises(ValueError, match="must be positive"), cool_styles.context(
        "editorial", scale=0
    ):
        pass


@pytest.mark.parametrize("style_name", cool_styles.available_styles)
def test_palette_and_cmap(style_name: str):
    """palette() and cmap() return valid hex colors and Matplotlib colormaps."""
    pal = cool_styles.palette(style_name)
    assert len(pal) >= 5
    assert all(c.startswith("#") and len(c) == 7 for c in pal)

    assert len(cool_styles.palette(style_name, n=3)) == 3
    assert len(cool_styles.palette(style_name, n=12)) == 12

    cont_cmap = cool_styles.cmap(style_name, continuous=True)
    disc_cmap = cool_styles.cmap(style_name, continuous=False)
    assert isinstance(cont_cmap, colors.LinearSegmentedColormap)
    assert isinstance(disc_cmap, colors.ListedColormap)


def test_palette_negative_n():
    """palette() rejects negative n."""
    with pytest.raises(ValueError, match="non-negative"):
        cool_styles.palette("charcoal", n=-1)


def test_theme_colors():
    """theme_colors() returns normalized hex codes for core theme tokens."""
    tc = cool_styles.theme_colors("okabeclean")
    assert tc["figure_facecolor"] == "#ffffff"
    assert tc["axes_facecolor"] == "#ffffff"
    assert tc["text_color"] == "#111827"
    assert isinstance(tc["palette"], list)
    assert tc["palette"][0] == "#0072b2"


def test_preview_and_show_all(tmp_path: Path):
    """preview() and show_all() render without errors."""
    fig, axs = cool_styles.preview("nordicnight", show=False)
    out_preview = tmp_path.joinpath("preview.png")
    fig.savefig(out_preview)
    plt.close(fig)
    assert out_preview.is_file() and out_preview.stat().st_size > 0
    assert axs.shape == (2, 2)

    fig_all, axs_all = cool_styles.show_all(
        ["nordicnight", "editorial", "okabeclean"], show=False
    )
    out_gallery = tmp_path.joinpath("gallery.png")
    fig_all.savefig(out_gallery)
    plt.close(fig_all)
    assert out_gallery.is_file() and out_gallery.stat().st_size > 0
    assert len(axs_all) == 3

    with pytest.raises(ValueError, match="No styles"):
        cool_styles.show_all([])
