# Cool Styles for Matplotlib

A collection of carefully crafted, WCAG-checked, visually appealing Matplotlib styles for data visualization, reports, papers, and presentations.

## Installation

```bash
pip install cool-styles
```

Or with `uv`:

```bash
uv add cool-styles
```

## Usage

### Quick Start

```python
import matplotlib.pyplot as plt
import numpy as np
import cool_styles

# Inspect all available styles
print(cool_styles.available_styles)

# Apply globally by name (with optional scaling preset & overrides)
cool_styles.use("nordicnight", preset="talk")  # paper | notebook | talk | poster

# Or use Matplotlib's native style registry directly
plt.style.use("cool_styles.nordicnight")

# Create your plot
x = np.linspace(0, 10, 100)
fig, ax = plt.subplots()
ax.plot(x, np.sin(x), label="Sin(x)")
ax.plot(x, np.cos(x), label="Cos(x)")
ax.legend()
ax.set_title("Trigonometric Functions")
ax.set_xlabel("x")
ax.set_ylabel("y")
plt.show()
```

### Scoped Context, Palettes, Colormaps & Previews

```python
import cool_styles

# Temporarily apply a style with overrides
with cool_styles.context("editorial", scale=1.2, grid=False, figsize=(8, 4.5)):
    ...

# Extract hex palettes, colormaps, or theme tokens (works great with Seaborn/Plotly too)
colors = cool_styles.palette("okabeclean")          # ['#0072b2', '#d55e00', ...]
colors_8 = cool_styles.palette("okabeclean", n=8)   # cycles/slices to exact length
cmap = cool_styles.cmap("terracotta")               # LinearSegmentedColormap
tokens = cool_styles.theme_colors("nordicnight")    # background, text, grid, palette

# Interactive previews in notebooks or scripts
cool_styles.preview("nordicnight", show=True)
cool_styles.show_all(show=True)
```

## Available Styles

### Light Themes

#### Sea Light (`cool_styles.sealight`)

A light ocean-inspired theme with varying shades of blue. Features a clean, minimal design with a light background and deep blue text—great for financial visualizations, hydrology, or clean professional decks.

![Sea Light](test_images/sealight.png)

#### Coastal Harvest (`cool_styles.coastalarvest`)

A warm, sophisticated color palette inspired by autumn harbors and coastal towns, combining burnt orange, deep navy, golden yellow, sage green, and teal.

![Coastal Harvest](test_images/coastalarvest.png)

#### Charcoal (`cool_styles.charcoal`)

A bold, modern style with high contrast and clean lines, pairing dark slate with orange, teal, plum, and gold accents.

![Charcoal](test_images/charcoal.png)

#### Forest Light (`cool_styles.forestlight`)

A light woodland-inspired theme with natural earthy tones on a warm parchment background.

![Forest Light](test_images/forestlight.png)

#### Golden Peachy (`cool_styles.goldenpeachy`)

A warm light theme with sage, golden amber, peach coral, and deep burgundy tones for presentations and reports.

![Golden Peachy](test_images/goldenpeachy.png)

#### Editorial (`cool_styles.editorial`)

A warm newsprint-inspired style modeled on modern financial and data journalism, pairing crisp ink typography with crimson, cobalt, deep teal, and ochre accents.

![Editorial](test_images/editorial.png)

#### Okabe Clean (`cool_styles.okabeclean`)

A publication-ready, colorblind-safe theme built on the Okabe-Ito qualitative palette and `cividis` colormap for papers and technical reports.

![Okabe Clean](test_images/okabeclean.png)

#### Terracotta (`cool_styles.terracotta`)

A warm Mediterranean clay-and-ink palette on a soft sand background with strong contrast across all series.

![Terracotta](test_images/terracotta.png)

### Dark Themes

#### Forest Dark (`cool_styles.forestdark`)

A dark woodland-inspired theme with earthy tones and calm, low-glare contrast.

![Forest Dark](test_images/forestdark.png)

#### Ivory Grid (`cool_styles.ivorygrid`)

A dark slate theme with warm ivory typography, prominent dashed grid lines, and vibrant coral/teal/cyan accents.

![Ivory Grid](test_images/ivorygrid.png)

#### Nordic Night (`cool_styles.nordicnight`)

A crisp, cool dark slate theme designed for notebooks, dashboards, and low-light viewing.

![Nordic Night](test_images/nordicnight.png)

#### Synth Dark (`cool_styles.synthdark`)

A vibrant neon-on-obsidian dark theme with high-contrast aqua, magenta, electric yellow, and violet accents for presentations and ML visualizations.

![Synth Dark](test_images/synthdark.png)

## Features

- Golden-ratio inspired figure proportions (`9.71 x 6`)
- High DPI defaults (`150` display, `300` savefig) for crisp rendering
- Automated WCAG AA legibility and style completeness checks in CI
- Consistent layout, grid, spine, and legend styling across all themes
- Includes colorblind-safe (`okabeclean`), editorial (`editorial`), and full dark-mode options

## Requirements

- Python ≥ 3.11
- matplotlib ≥ 3.8.0

## Contributing

Contributions are welcome! To add a new style:

1. Create `<name>.mplstyle` under `src/cool_styles/styles/`.
2. Export it in `src/cool_styles/__init__.py`.
3. Run `uv run pytest` and `uv run ruff check src tests`.
4. Regenerate preview images with `uv run python tests/test_styles.py`.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
