import pytest

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import colors

import cool_styles


def srgb_to_linear(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def relative_luminance(rgb):
    r, g, b = srgb_to_linear(np.array(rgb))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(c1, c2):
    l1 = relative_luminance(c1)
    l2 = relative_luminance(c2)
    l_light, l_dark = max(l1, l2), min(l1, l2)
    return (l_light + 0.05) / (l_dark + 0.05)


def check_style_legibility(style_name: str, style_obj: str, threshold: float = 4.5):
    """Check that text, axis labels, titles, and ticks meet WCAG AA contrast."""
    with plt.style.context(style_obj):
        failures = []
        style_dict = mpl.rcParams
        axes_facecolor = colors.to_rgb(style_dict.get("axes.facecolor", "white"))
        figure_facecolor = colors.to_rgb(style_dict.get("figure.facecolor", "white"))

        axes_bg_255 = tuple(int(c * 255) for c in axes_facecolor)
        fig_bg_255 = tuple(int(c * 255) for c in figure_facecolor)

        text_color = colors.to_rgb(style_dict.get("text.color", "black"))
        text_fg_255 = tuple(int(c * 255) for c in text_color)

        for surface_name, bg_255 in [
            ("axes background", axes_bg_255),
            ("figure background", fig_bg_255),
        ]:
            cr = contrast_ratio(bg_255, text_fg_255)
            if cr < threshold:
                failures.append(
                    f"Text on {surface_name} contrast {cr:.2f} below {threshold}"
                )

        for element_name, rc_key in [
            ("Axis labels", "axes.labelcolor"),
            ("X ticks", "xtick.color"),
            ("Y ticks", "ytick.color"),
            ("Axes title", "axes.titlecolor"),
        ]:
            fg_color = colors.to_rgb(style_dict.get(rc_key, "black"))
            fg_255 = tuple(int(c * 255) for c in fg_color)

            cr = contrast_ratio(fig_bg_255, fg_255)
            if cr < threshold:
                failures.append(f"{element_name} contrast {cr:.2f} below {threshold}")

        if failures:
            fail_msg = f"Style '{style_name}' failed contrast checks:\n" + "\n".join(
                failures
            )
            pytest.fail(fail_msg)


@pytest.mark.parametrize("style_name", cool_styles.available_styles)
def test_style_legibility(style_name: str):
    """Verify every available style passes WCAG AA legibility checks."""
    style_path = getattr(cool_styles, style_name)
    check_style_legibility(style_name, style_path)
