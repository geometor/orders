"""Demonstrate geometor/orders exact symbolic engines and Dynamic Symmetry SVG output."""

from __future__ import annotations

import json
from pathlib import Path

from geometor.orders import (
    ERLANGER_HIERARCHY,
    classify_schlafli,
    load_shelf,
    metallic_mean,
    render_dynamic_symmetry_svg,
)


def main() -> None:
    """Run the GEOMETOR orders demonstration and render the Dynamic Symmetry SVG."""
    shelf = load_shelf()
    print("=== GEOMETOR Orders Shelf Summary ===")
    print(json.dumps(shelf.summary(), indent=2))

    print("\n=== Exact Symbolic Metallic Means ===")
    for n in (1, 2, 3):
        m = metallic_mean(n)
        print(f"  {m.name}: {m.exact_expr}")

    print("\n=== Exact Schlafli Regular Polyhedra & Euclidean Tilings ===")
    for p, q in ((3, 3), (4, 3), (3, 4), (5, 3), (3, 5), (3, 6), (4, 4), (6, 3)):
        rec = classify_schlafli(p, q)
        print(f"  {{{p}, {q}}} -> {rec.name} (defect = {rec.angular_defect})")

    print(f"\n=== Klein Erlanger Programm ({len(ERLANGER_HIERARCHY)} levels) ===")
    for lvl in ERLANGER_HIERARCHY:
        print(f"  {lvl.rank}. {lvl.geometry}: {', '.join(lvl.rational_invariants)}")

    repo_root = Path(__file__).resolve().parents[1]
    svg_path = repo_root / "docsrc" / "_static" / "images" / "dynamic_symmetry_orders.svg"
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(render_dynamic_symmetry_svg(), encoding="utf-8")
    print(f"\nGenerated GEOMETOR SVG: {svg_path}")


if __name__ == "__main__":
    main()
