:order: 3
:nav_title: Schläfli Classification
:breadcrumb_title: Schläfli Classification
:kicker: 1/p + 1/q Criterion · Spherical, Euclidean & Hyperbolic
:excerpt: Evaluates 1/p + 1/q and exact angular defect 2π − q(p−2)π/p symbolically across all five Platonic solids, three Euclidean tilings, and hyperbolic tessellations.
:description: Evaluates 1/p + 1/q and exact angular defect 2π − q(p−2)π/p symbolically across all five Platonic solids, three Euclidean tilings, and hyperbolic tessellations.
:featured_image: /_static/images/plates/study_schlafli-polyhedra-tilings.svg
:card_image: /_static/images/plates/study_schlafli-polyhedra-tilings.svg

Schläfli Polyhedral & Tiling Classification
===========================================

.. rubric:: 1/p + 1/q Criterion · Spherical, Euclidean & Hyperbolic

:func:`geometor.orders.classify_schlafli` evaluates ``1/p + 1/q`` and exact angular defect ``2π - q(p-2)π/p`` symbolically:

.. figure:: /_static/images/plates/study_schlafli-polyhedra-tilings.svg
   :alt: Schläfli Polyhedral and Tiling Symmetry Projection
   :align: center

   Concentric polyhedral projections organized by exact Schläfli symbol ``{p, q}``.

- **Spherical / Platonic Orders** (``1/p + 1/q > 1/2``, positive defect): ``{3,3}`` Tetrahedron, ``{4,3}`` Cube, ``{3,4}`` Octahedron, ``{5,3}`` Dodecahedron, ``{3,5}`` Icosahedron.
- **Euclidean Plane Tilings** (``1/p + 1/q = 1/2``, zero defect): ``{3,6}`` Triangular, ``{4,4}`` Square, ``{6,3}`` Hexagonal.
- **Hyperbolic Tessellations** (``1/p + 1/q < 1/2``, negative defect): Infinite hyperbolic orders such as ``{5,4}``, ``{7,3}``, ``{4,5}``.
