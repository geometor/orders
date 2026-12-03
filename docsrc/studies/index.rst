:navigation: header
:order: 25
:nav_title: Studies

=============================================
Exact Symbolic Studies & Geometric Proofs
=============================================

.. rubric:: Dynamic Symmetry Ladder, Metallic Means, Schläfli Polyhedra & Klein's Erlanger Programm

Dynamic Symmetry Straightedge-and-Compass Ladder
------------------------------------------------

:func:`geometor.orders.build_dynamic_symmetry_model` constructs the canonical root-rectangle progression and golden rectangle purely by compass-and-straightedge targeted intersections from the unit square ``O(0,0), A(1,0), B(1,1), C(0,1)``:

- ``Q(O, A) = 1`` (Unit Square)
- ``Q(O, R2) = 2`` (``R2 = (√2, 0)`` — Palladian Diagonal Square)
- ``Q(O, R3) = 3`` (``R3 = (√3, 0)`` — Vesica / Hexagonal Order)
- ``Q(O, R4) = 4`` (``R4 = (2, 0)`` — Double Square / Octave)
- ``Q(O, R5) = 5`` (``R5 = (√5, 0)`` — Root-5 Dynamic Symmetry)
- ``P1 = ((1 + √5)/2, 0)`` (Golden Section ``φ = σ_1`` from midpoint ``M(1/2, 0)``)

.. figure:: ../_static/images/dynamic_symmetry_orders.svg
   :alt: Exact Symbolic Dynamic Symmetry Ladder rendered by geometor.explorer
   :align: center

   Rendered directly from :func:`geometor.orders.render_dynamic_symmetry_svg` using ``geometor.explorer.render.render_model_svg``.

Metallic Means & Palladian Room Ratios
--------------------------------------

:func:`geometor.orders.metallic_mean` generates the exact quadratic family satisfying ``x² - n·x - 1 = 0`` (Golden ``σ_1 = (1 + √5)/2``, Silver ``σ_2 = 1 + √2``, Bronze ``σ_3 = (3 + √13)/2``), paired with Palladio's Book I Ch. 21 room proportions in :data:`geometor.orders.PALLADIAN_ROOM_RATIOS`.

Schläfli Polyhedral & Tiling Classification
-------------------------------------------

:func:`geometor.orders.classify_schlafli` evaluates ``1/p + 1/q`` and exact angular defect ``2π - q(p-2)π/p`` symbolically:

- **Spherical / Platonic Orders** (``1/p + 1/q > 1/2``, positive defect): ``{3,3}`` Tetrahedron, ``{4,3}`` Cube, ``{3,4}`` Octahedron, ``{5,3}`` Dodecahedron, ``{3,5}`` Icosahedron.
- **Euclidean Plane Tilings** (``1/p + 1/q = 1/2``, zero defect): ``{3,6}`` Triangular, ``{4,4}`` Square, ``{6,3}`` Hexagonal.
- **Hyperbolic Tessellations** (``1/p + 1/q < 1/2``, negative defect): Infinite hyperbolic orders such as ``{5,4}``, ``{7,3}``, ``{4,5}``.

Klein's *Erlanger Programm* Invariant Hierarchy (1872)
------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 8 22 26 26 18

   * - Rank
     - Geometry
     - Transformation Group
     - Rational Invariants
     - Classical Witness
   * - 1
     - Euclidean (Metric)
     - Isometries ``E(n)``
     - Quadrance ``Q``, Spread ``s``, area
     - Euclid I–IV, Vignola
   * - 2
     - Similarity
     - Similarities ``Sim(n)``
     - Spread ``s``, ratio ``Q1/Q2``, ``σ_n``
     - Euclid VI, Hambidge
   * - 3
     - Affine
     - Affine Group ``Aff(n)``
     - Parallelism (``s=0``), parallel ratios
     - Euler, D'Arcy Thompson
   * - 4
     - Projective
     - ``PGL(n+1)``
     - Incidence, cross-ratio ``(A,B;C,D)``
     - Pappus, Pascal, ``divine``
   * - 5
     - Topology
     - Homeomorphisms ``Homeo(X)``
     - Connectedness, ``V - E + F``, genus
     - Euler, Poincaré
