"""CLI entrypoint for querying geometor/orders shelf and exact symbolic engines."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .catalog import load_shelf
from .harvester import plan_harvest
from .parametric import (
    ERLANGER_HIERARCHY,
    PALLADIAN_ROOM_RATIOS,
    classify_schlafli,
    metallic_mean,
    render_dynamic_symmetry_svg,
)

__all__ = ["build_parser", "run"]


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the ``geometor-orders`` CLI.

    Returns:
        Configured :class:`argparse.ArgumentParser`.
    """
    parser = argparse.ArgumentParser(
        prog="geometor-orders",
        description=(
            "GEOMETOR symbolic mathematical, proportional, polyhedral, and symmetry orders."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=False)

    p_sum = sub.add_parser("summary", help="Show shelf coverage metrics.")
    p_sum.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_shelf = sub.add_parser("shelf", help="List cataloged mathematical order canons.")
    p_shelf.add_argument("--pillar", default=None, help="Filter by pillar key.")
    p_shelf.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_met = sub.add_parser("metallic", help="Show exact symbolic metallic means sigma_1..N.")
    p_met.add_argument("--max-n", type=int, default=4, help="Maximum metallic index N.")
    p_met.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_sch = sub.add_parser("schlafli", help="Classify a regular Schlafli symbol {p, q}.")
    p_sch.add_argument("p", type=int, help="Polygon face sides p >= 3.")
    p_sch.add_argument("q", type=int, help="Faces meeting at each vertex q >= 3.")
    p_sch.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_erl = sub.add_parser("erlanger", help="Show Klein's 1872 Erlanger Programm hierarchy.")
    p_erl.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_pal = sub.add_parser("palladian", help="Show Palladio's exact symbolic room ratios.")
    p_pal.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_plan = sub.add_parser("harvest-plan", help="Show rights-cleared public-domain harvest plan.")
    p_plan.add_argument("--slug", default=None, help="Filter by work slug.")
    p_plan.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_svg = sub.add_parser("render-svg", help="Render the Dynamic Symmetry geometor.model SVG.")
    p_svg.add_argument("--out", type=Path, required=True, help="Output SVG file path.")

    return parser


def run(argv: list[str] | None = None) -> int:
    """Execute the ``geometor-orders`` CLI command.

    Args:
        argv: Optional command-line arguments list.

    Returns:
        POSIX exit status code (``0`` on success).
    """
    parser = build_parser()
    args = parser.parse_args(argv)
    command = args.command or "summary"
    shelf = load_shelf()

    if command == "summary":
        payload = shelf.summary()
        if getattr(args, "as_json", False):
            print(json.dumps(payload, indent=2))
        else:
            print(f"{shelf.imprint.title} ({shelf.imprint.org}/{shelf.imprint.repo})")
            print(
                f"Works: {payload['work_count']} | Plates: {payload['plate_count']} | "
                f"Harvestable: {payload['harvestable_count']}"
            )
            for key, count in payload["pillar_counts"].items():
                print(f"  - {key}: {count}")
        return 0

    if command == "shelf":
        works = shelf.by_pillar(args.pillar) if args.pillar else shelf.works
        if args.as_json:
            print(json.dumps([w.to_dict() for w in works], indent=2))
        else:
            for work in works:
                print(f"[{work.stage}] {work.slug} ({work.year}) — {work.title} [{work.author}]")
        return 0

    if command == "metallic":
        items = [metallic_mean(n).to_dict() for n in range(1, args.max_n + 1)]
        if args.as_json:
            print(json.dumps(items, indent=2))
        else:
            for item in items:
                print(f"{item['name']}: {item['exact']} (~{item['approx']})")
        return 0

    if command == "schlafli":
        rec = classify_schlafli(args.p, args.q).to_dict()
        if args.as_json:
            print(json.dumps(rec, indent=2))
        else:
            print(
                f"{rec['symbol']} -> {rec['name']} ({rec['regime']}) | "
                f"defect = {rec['angular_defect']}"
            )
        return 0

    if command == "erlanger":
        if args.as_json:
            print(json.dumps([lvl.to_dict() for lvl in ERLANGER_HIERARCHY], indent=2))
        else:
            for lvl in ERLANGER_HIERARCHY:
                invs = ", ".join(lvl.rational_invariants)
                print(f"{lvl.rank}. {lvl.geometry} [{lvl.transformation_group}] -> {invs}")
        return 0

    if command == "palladian":
        if args.as_json:
            print(json.dumps([r.to_dict() for r in PALLADIAN_ROOM_RATIOS], indent=2))
        else:
            for ratio in PALLADIAN_ROOM_RATIOS:
                print(f"{ratio.name}: {ratio.ratio} ({ratio.musical_interval})")
        return 0

    if command == "harvest-plan":
        plan = plan_harvest(slug=args.slug)
        if args.as_json:
            print(json.dumps(plan, indent=2))
        else:
            for item in plan:
                print(f"{item['slug']} ({item['rights_status']}): {len(item['urls'])} archive URLs")
        return 0

    if command == "render-svg":
        svg_text = render_dynamic_symmetry_svg()
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(svg_text, encoding="utf-8")
        print(f"Wrote {args.out}")
        return 0

    return 1
