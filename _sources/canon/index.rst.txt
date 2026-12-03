:navigation: header
:order: 20
:nav_title: Canon

==================================
Mathematical Orders Seed Canon
==================================

.. rubric:: 16 Classic Mathematical Canons Across Four Pillars Linked to Sister GEOMETOR Codices

The authoritative manifest lives in ``resources/shelf.json`` and is queryable via ``geometor-orders shelf --json``.

.. list-table::
   :header-rows: 1
   :widths: 18 28 16 12 26

   * - Pillar
     - Classic Canon / Author
     - Sister Repos
     - Stage
     - Exact Symbolic Target
   * - **Deductive Orders**
     - Euclid (*Elements*), Pappus (*Collection*), Hilbert (*Grundlagen*)
     - ``euclid``, ``pappus``, ``hilbert``, ``pasch``
     - ``stage_4``
     - Prerequisite DAGs, plane/solid/linear field degrees, Axiom Group II (*Anordnung*).
   * - **Proportional Orders**
     - Nicomachus, Pacioli (*Divina Proportione*), Dürer, **Hambidge (Pilot)**, Metallic/Palladian Canon
     - ``nicomachus``, ``pacioli``, ``durer``, ``hambidge``, ``divine``
     - ``stage_5``
     - Exact ``geometor.model`` root-rectangle ladder, metallic means ``σ_n``, Palladian ratios.
   * - **Symmetry & Polyhedral**
     - Plato (*Timaeus*), Kepler (*Harmonices Mundi*), **Felix Klein (*Erlanger Programm*)**, Coxeter, Fedorov/Pólya
     - ``plato``, ``kepler``, ``klein``, ``polyhedra``
     - ``stage_5``
     - Symbolic Schläfli proof (5 Platonic + 3 Euclidean tilings), Erlanger invariant hierarchy, 17 wallpaper groups.
   * - **Constructive Hierarchies**
     - Lemoine (*Géométrographie*), D'Arcy Thompson (*On Growth and Form*), GEOMETOR ``levels`` & ``trees``
     - ``lemoine``, ``thompson``, ``levels``, ``trees``
     - ``stage_5``
     - Simplicity complexity score, coordinate-grid transforms, algebraic field towers.
