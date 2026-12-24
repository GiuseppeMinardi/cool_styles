from pathlib import Path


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

__all__ = [
    "available_styles",
    "charcoal",
    "coastalarvest",
    "editorial",
    "forestdark",
    "forestlight",
    "goldenpeachy",
    "ivorygrid",
    "nordicnight",
    "okabeclean",
    "sealight",
    "synthdark",
    "terracotta",
]
