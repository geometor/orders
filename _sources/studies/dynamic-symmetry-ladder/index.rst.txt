:order: 1
:nav_title: Dynamic Symmetry
:breadcrumb_title: Dynamic Symmetry
:kicker: Exact SymPy Construction · 1 → √2 → √3 → 2 → √5 → φ
:excerpt: Constructs the root-rectangle progression and golden section purely via targeted compass-and-straightedge intersections from the unit square in exact SymPy algebra.
:description: Constructs the root-rectangle progression and golden section purely via targeted compass-and-straightedge intersections from the unit square in exact SymPy algebra.
:featured_image: /_static/images/dynamic_symmetry_orders.svg
:card_image: /_static/images/dynamic_symmetry_orders.svg

Dynamic Symmetry Straightedge-and-Compass Ladder
================================================

.. rubric:: Exact SymPy Construction · 1 → √2 → √3 → 2 → √5 → φ

:func:`geometor.orders.build_dynamic_symmetry_model` constructs the canonical root-rectangle progression and golden rectangle purely by compass-and-straightedge targeted intersections from the unit square ``O(0,0), A(1,0), B(1,1), C(0,1)``:

- ``Q(O, A) = 1`` (Unit Square)
- ``Q(O, R2) = 2`` (``R2 = (√2, 0)`` — Palladian Diagonal Square)
- ``Q(O, R3) = 3`` (``R3 = (√3, 0)`` — Vesica / Hexagonal Order)
- ``Q(O, R4) = 4`` (``R4 = (2, 0)`` — Double Square / Octave)
- ``Q(O, R5) = 5`` (``R5 = (√5, 0)`` — Root-5 Dynamic Symmetry)
- ``P1 = ((1 + √5)/2, 0)`` (Golden Section ``φ = σ_1`` from midpoint ``M(1/2, 0)``)

.. figure:: /_static/images/dynamic_symmetry_orders.svg
   :alt: Exact Symbolic Dynamic Symmetry Ladder rendered by geometor.explorer
   :align: center

   Rendered directly from :func:`geometor.orders.render_dynamic_symmetry_svg` using ``geometor.explorer.render.render_model_svg``.
