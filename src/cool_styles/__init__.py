from pathlib import Path

from cool_styles._api import (
    CONTEXT_SCALES,
    cmap,
    context,
    get_style_path,
    palette,
    register,
    theme_colors,
    use,
)
from cool_styles._preview import preview, show_all


def _style_path(name: str) -> Path:
    """Return the absolute Path to a style file inside the package."""
    return Path(__file__).parent.joinpath("styles", name)


available_styles: list[str] = sorted(
    style.stem
    for style in Path(__file__).parent.joinpath("styles").iterdir()
    if style.suffix == ".mplstyle"
)

charcoal: str = _style_path("charcoal.mplstyle").as_posix()
coastalarvest: str = _style_path("coastalarvest.mplstyle").as_posix()
editorial: str = _style_path("editorial.mplstyle").as_posix()
forestdark: str = _style_path("forestdark.mplstyle").as_posix()
forestlight: str = _style_path("forestlight.mplstyle").as_posix()
goldenpeachy: str = _style_path("goldenpeachy.mplstyle").as_posix()
ivorygrid: str = _style_path("ivorygrid.mplstyle").as_posix()
nordicnight: str = _style_path("nordicnight.mplstyle").as_posix()
okabeclean: str = _style_path("okabeclean.mplstyle").as_posix()
sealight: str = _style_path("sealight.mplstyle").as_posix()
synthdark: str = _style_path("synthdark.mplstyle").as_posix()
terracotta: str = _style_path("terracotta.mplstyle").as_posix()

# Register all bundled styles with Matplotlib (e.g. plt.style.use("cool_styles.nordicnight"))
register()

__all__ = [
    "CONTEXT_SCALES",
    "available_styles",
    "charcoal",
    "cmap",
    "coastalarvest",
    "context",
    "editorial",
    "forestdark",
    "forestlight",
    "get_style_path",
    "goldenpeachy",
    "ivorygrid",
    "nordicnight",
    "okabeclean",
    "palette",
    "preview",
    "register",
    "sealight",
    "show_all",
    "synthdark",
    "terracotta",
    "theme_colors",
    "use",
]
