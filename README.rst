=================
GEOMETOR • orders
=================

**Visit the Online Archive:** `https://geometor.github.io/orders <https://geometor.github.io/orders>`_

.. image:: docsrc/_static/images/dynamic_symmetry_orders.svg
   :alt: Exact Symbolic Dynamic Symmetry Root-Rectangle and Golden Section Ladder
   :align: center

Exact symbolic mathematical, proportional, deductive, polyhedral, and symmetry orders — synthesizing the classical canons of **GEOMETOR** (`Euclid`, `Pappus`, `Nicomachus`, `Pacioli`, `Dürer`, `Kepler`, `Klein`, `Hilbert`, `Hambidge`, `Lemoine`, `D'Arcy Thompson`) in 100% exact ``SymPy`` algebra and ``geometor.model``, and bridging directly to `phiarchitect/orders <https://github.com/phiarchitect/orders>`_ and `photon-platform/orders <https://github.com/photon-platform/orders>`_.

Core Capabilities
-----------------

- **Curated Mathematical Orders Shelf** (``resources/shelf.json``): 16 foundational canons across four pillars (*Deductive & Axiomatic Orders*, *Proportional, Musical & Metallic Orders*, *Polyhedral, Tiling & Group-Theoretic Orders*, and *Constructive Field Towers*).
- **Pure Straightedge-and-Compass Dynamic Symmetry Model** (``geometor.orders.parametric``): Constructs the complete root-rectangle and golden-section ladder (``1 → √2 → √3 → 2 → √5 → φ``) via targeted intersections in ``geometor.model`` with zero floating-point drift, rendered natively through ``geometor.explorer``.
- **Exact Symbolic Classifiers**: Metallic mean family (``x² - n·x - 1 = 0``), Palladian Book I room proportions, symbolic Schläfli polyhedral/tiling proof (5 Platonic solids + 3 Euclidean tilings + hyperbolic regimes), and Felix Klein's 1872 *Erlanger Programm* invariant hierarchy.

Quick Start
-----------

.. code-block:: bash

   PYTHONPATH=src /home/phi/PROJECTS/geometor/.venv/bin/python -m geometor.orders summary
   PYTHONPATH=src /home/phi/PROJECTS/geometor/.venv/bin/python -m geometor.orders metallic --max-n 4
   PYTHONPATH=src /home/phi/PROJECTS/geometor/.venv/bin/python -m geometor.orders schlafli 5 3
   PYTHONPATH=src /home/phi/PROJECTS/geometor/.venv/bin/python -m geometor.orders erlanger
   PYTHONPATH=src /home/phi/PROJECTS/geometor/.venv/bin/python demos/demo.py
