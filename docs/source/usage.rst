Usage Guide
===========

Applying Styles
---------------

There are three ways to apply a theme from ``cool_styles``:

1. **Helper API (recommended)** — pass a short name and optional overrides:

   .. code-block:: python

      import cool_styles

      cool_styles.use("nordicnight")
      cool_styles.use("editorial", preset="talk", grid=False)

2. **Scoped context manager** — apply a theme only within a ``with`` block:

   .. code-block:: python

      import matplotlib.pyplot as plt
      import cool_styles

      with cool_styles.context("okabeclean", scale=1.2, figsize=(8, 4.5)):
          fig, ax = plt.subplots()
          ax.plot([1, 2, 3], [2, 5, 4])

3. **Matplotlib native registry** — importing ``cool_styles`` registers every
   theme under ``"cool_styles.<name>"``:

   .. code-block:: python

      import matplotlib.pyplot as plt
      import cool_styles  # registers styles on import

      plt.style.use("cool_styles.nordicnight")

   You can also pass the raw path attributes (e.g. ``cool_styles.nordicnight``)
   for backwards compatibility.

Scaling Presets
---------------

Use ``preset`` in :func:`cool_styles.use` or :func:`cool_styles.context` to
scale typography and line widths for different output targets:

.. list-table::
   :header-rows: 1

   * - Preset
     - Scale Factor
     - Intended Target
   * - ``"paper"``
     - ``0.85``
     - Journal figures and dense multi-panel layouts
   * - ``"notebook"``
     - ``1.00``
     - Interactive notebooks and scripts (default)
   * - ``"talk"``
     - ``1.25``
     - Slide decks and presentations
   * - ``"poster"``
     - ``1.55``
     - Large-format conference posters

For custom sizing, pass a positive float to ``scale`` instead (e.g.
``scale=1.35``).

Palettes, Colormaps & Theme Colors
----------------------------------

Extract theme colors as standard Python/Matplotlib objects for custom plots,
Seaborn, or Plotly:

.. code-block:: python

   import cool_styles

   # List of '#rrggbb' hex strings
   colors = cool_styles.palette("okabeclean")
   colors_10 = cool_styles.palette("okabeclean", n=10)

   # Smooth or discrete Matplotlib colormap
   smooth_cmap = cool_styles.cmap("terracotta", continuous=True)
   discrete_cmap = cool_styles.cmap("terracotta", continuous=False)

   # Background, foreground, spine, grid, and palette tokens
   tokens = cool_styles.theme_colors("nordicnight")

Interactive Previews
--------------------

Compare styles directly inside a notebook or script:

.. code-block:: python

   import cool_styles

   # 4-panel showcase for a single style
   cool_styles.preview("nordicnight", show=True)

   # Side-by-side comparison gallery for all styles
   cool_styles.show_all(show=True)
