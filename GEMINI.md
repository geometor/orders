# GEOMETOR • `orders` (`geometor/orders`)

Exact symbolic mathematical, proportional, deductive, polyhedral, and symmetry orders — unifying classic GEOMETOR codices (`euclid`, `pappus`, `hilbert`, `nicomachus`, `pacioli`, `durer`, `hambidge`, `plato`, `kepler`, `klein`, `lemoine`, `thompson`, `levels`, `trees`) under the shared **Orders Protocol v1.0** alongside [`phiarchitect/orders`](file:///home/phi/PROJECTS/phiarchitect/orders/GEMINI.md) and [`photon-platform/orders`](file:///home/phi/PROJECTS/photon-platform/orders/GEMINI.md).

---

## 1. Repository Identity & Tier-1 Shared Environment

- **Organization**: `geometor` (`GEOMETOR`)
- **Package**: `geometor.orders` (`src/geometor/orders/`, Python 3.13)
- **Virtual Environment**: Tier-1 shared `geometor/.venv` via `.venv -> ../.venv` symlink (never create a standalone stub `.venv/`).
- **CLI**: `geometor-orders` (`summary`, `shelf`, `metallic`, `schlafli`, `erlanger`, `palladian`, `harvest-plan`, `render-svg`, `--json`)

---

## 2. Key Modules & Paths

- `resources/shelf.json` — Master shelf of 16 mathematical and geometric order canons across 4 pillars (`deductive-orders`, `proportional-orders`, `symmetry-polyhedral-orders`, `constructive-hierarchies`), linking directly to sister GEOMETOR codices and sibling orgs.
- `src/geometor/orders/catalog.py` & `harvester.py` — Shared **Orders Protocol v1.0** typed catalog loader and SHA-256 rights-aware archival harvester.
- `src/geometor/orders/parametric.py` — 100% exact symbolic `SymPy` + `geometor.model` + `geometor.explorer` engines:
  - `metallic_mean(n)` — Exact quadratic roots $\sigma_n = \frac{n + \sqrt{n^2 + 4}}{2}$ (Golden, Silver, Bronze, ...).
  - `PALLADIAN_ROOM_RATIOS` — Palladio Book I Ch. 21 harmonic room ratios in exact SymPy algebra.
  - `classify_schlafli(p, q)` — Exact symbolic proof separating the 5 Platonic solids ($\frac{1}{p}+\frac{1}{q} > \frac{1}{2}$), 3 Euclidean regular tilings ($= \frac{1}{2}$), and hyperbolic tessellations ($< \frac{1}{2}$).
  - `ERLANGER_HIERARCHY` — Felix Klein's 1872 transformation group ladder mapped to Rational Trigonometry invariants (`quadrance`, `spread`, `cross-ratio`).
  - `build_dynamic_symmetry_model()` & `render_dynamic_symmetry_svg()` — Pure straightedge-and-compass `geometor.model.Model(..., auto_intersect=False)` construction of the $\text{Square} \to \sqrt{2} \to \sqrt{3} \to 2 \to \sqrt{5} \to \phi$ ladder rendered via `geometor.explorer.render.render_model_svg`.
- `docsrc/` — Sphinx Foundation site documenting the 16-work mathematical canon (`docsrc/canon/`), exact symbolic studies (`docsrc/studies/`), usage, and demos.

### Six-Stage Orders Protocol v1.0 (Internal Workflow)

1. **Stage 0–1 (`stage_1_cataloged` / `stage_2_mirrored`)**: Register canons in `resources/shelf.json` with sister-codex links and mirror public-domain sources into git-ignored `resources/mirror/` with SHA-256 provenance.
2. **Stage 2–4 (`stage_3_folios_vetted` / `stage_4_codex_live`)**: Ingest scans via `publish folio-ingest`, transcribe via vision (never PDF OCR), calibrate geometric diagrams as `.euclid-graphic` SVGs (`>= 95%` overlap), and compile via `publish assemble`.
3. **Stage 5 (`stage_5_parametric_modeled`)**: Construct orders in `geometor.model.Model(..., auto_intersect=False)` with pure SymPy exact algebra (zero floats), prove invariants via `sp.simplify(...) == 0`, and render SVGs via `geometor.explorer.render.render_model_svg`.

---

## 3. Guardrails

1. **100% Exact Symbolic Algebra (`geometor-construct`)**: Never inject `float` or `sp.Float` into `Model`, bypass `Model.__setitem__`, or pass raw fractional powers to `algebraic_field`. Verify all algebraic and geometric relations symbolically (`sp.simplify(...) == 0`).
2. **Strict Content / Code Separation**: Keep executable SymPy and `geometor.model` constructions in `src/` and `docsrc/studies/`, never embedded in historical codex folios.
3. **Strict Write Boundary**: Do not modify sibling GEOMETOR repos (`model`, `explorer`, `euclid`, `press`) or `photon-platform/publish` unless explicitly requested.

---

## 4. Verification Commands (Offline Sandbox Safe)

```bash
/home/phi/PROJECTS/geometor/.venv/bin/pytest /home/phi/PROJECTS/geometor/orders/tests -c /home/phi/PROJECTS/geometor/orders/pyproject.toml
ruff check --no-cache /home/phi/PROJECTS/geometor/orders/src /home/phi/PROJECTS/geometor/orders/tests /home/phi/PROJECTS/geometor/orders/demos
publish build --repo /home/phi/PROJECTS/geometor/orders --jobs 4 --json
```
