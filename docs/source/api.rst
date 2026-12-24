API Reference
=============

Theme Application
-----------------

.. autofunction:: cool_styles.use

.. autofunction:: cool_styles.context

.. autofunction:: cool_styles.get_style_path

.. autofunction:: cool_styles.register

Palettes & Colors
-----------------

.. autofunction:: cool_styles.palette

.. autofunction:: cool_styles.cmap

.. autofunction:: cool_styles.theme_colors

Interactive Previews
--------------------

.. autofunction:: cool_styles.preview

.. autofunction:: cool_styles.show_all

Constants
---------

.. py:data:: cool_styles.available_styles
   :type: list[str]

   Sorted list of all bundled Matplotlib style names.

.. py:data:: cool_styles.CONTEXT_SCALES
   :type: dict[str, float]

   Mapping of named scaling presets (``"paper"``, ``"notebook"``, ``"talk"``,
   ``"poster"``) to their numeric scale factors.
