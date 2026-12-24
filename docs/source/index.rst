cool_styles
===========

A collection of WCAG-checked, visually appealing Matplotlib styles with an
ergonomic Python API for themes, scaling presets, palettes, colormaps, and
interactive previews.

Installation
------------

Install with ``pip``:

.. code-block:: bash

   pip install cool-styles

Or with ``uv``:

.. code-block:: bash

   uv add cool-styles

Quick Start
-----------

.. code-block:: python

   import matplotlib.pyplot as plt
   import numpy as np
   import cool_styles

   # Apply a style globally with an optional scaling preset
   cool_styles.use("nordicnight", preset="talk")

   x = np.linspace(0, 10, 100)
   fig, ax = plt.subplots()
   ax.plot(x, np.sin(x), label="sin(x)")
   ax.plot(x, np.cos(x), label="cos(x)")
   ax.legend()
   ax.set_title("Trigonometric Functions")
   plt.show()

.. toctree::
   :maxdepth: 2
   :caption: Contents

   usage
   styles
   api
