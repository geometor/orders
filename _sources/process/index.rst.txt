:navigation: header
:order: 15
:nav_title: Process

=================================================
Gathering, Drawing Capture & Symbolic Proof Cycle
=================================================

.. rubric:: Shared Cross-Org Orders Protocol v1.0 + GEOMETOR Exact Symbolic Verification

``geometor/orders`` pairs the shared **6-stage Orders Protocol v1.0** (identical across ``phiarchitect/orders`` and ``photon-platform/orders``) with the non-negotiable **GEOMETOR Exact Symbolic Mandate**:

1. **Stage 0–1 (Shelf & Mirror)**: Register each classic mathematical order canon in ``resources/shelf.json`` with sister-codex links, rights status, targeted geometric plates, and exact symbolic objective. Mirror public-domain primary sources strictly into git-ignored ``resources/mirror/`` with SHA-256 provenance.
2. **Stage 2–4 (Scriptorium Plate Capture & Codex)**: Ingest primary paper scans via ``publish folio-ingest``, read via multimodal vision (**never PDF OCR**), calibrate geometric figures as interactive ``.euclid-graphic`` SVGs (``>= 95%`` overlap), and compile via ``publish assemble``.
3. **Stage 5 (Exact Symbolic Proof & Explorer Render)**:
   - Construct geometric orders in ``geometor.model.Model(..., auto_intersect=False)`` using pure integer/rational/radical SymPy coordinates (**zero ``float`` or ``sp.Float``**).
   - Verify every claimed ratio, quadrance, angular defect, or algebraic relation symbolically to exact ``0`` via ``sp.simplify(...) == 0``.
   - Render interactive SVG plates natively via ``geometor.explorer.render.render_model_svg``.
