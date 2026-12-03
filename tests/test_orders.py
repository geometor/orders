"""Unit tests for geometor.orders exact symbolic engines and geometor.model constructions."""

from __future__ import annotations

import xml.etree.ElementTree as ET

import pytest
import sympy as sp

from geometor.orders import (
    ERLANGER_HIERARCHY,
    PALLADIAN_ROOM_RATIOS,
    build_dynamic_symmetry_model,
    classify_schlafli,
    load_shelf,
    metallic_mean,
    plan_harvest,
    quadrance_exact,
    render_dynamic_symmetry_svg,
)
from geometor.orders.app import run


def test_shelf_loads_and_validates() -> None:
    """Verify resources/shelf.json validates pillars, stages, and cross-org refs."""
    shelf = load_shelf()
    summary = shelf.summary()
    assert shelf.imprint.org == "geometor"
    assert summary["work_count"] >= 16
    assert summary["plate_count"] >= 16
    assert shelf.get("hambidge-dynamic-symmetry") is not None
    assert shelf.get("klein-erlanger-programm-1872") is not None


def test_metallic_means_and_palladian_exact() -> None:
    """Verify metallic means satisfy x**2 - n*x - 1 == 0 symbolically with zero float drift."""
    for n in (1, 2, 3, 4):
        m = metallic_mean(n)
        residual = sp.simplify(m.exact_expr**2 - n * m.exact_expr - 1)
        assert residual == 0
    assert metallic_mean(1).exact_expr == (1 + sp.sqrt(5)) / 2
    assert sp.simplify(metallic_mean(2).exact_expr - (1 + sp.sqrt(2))) == 0
    with pytest.raises(ValueError):
        metallic_mean(0)
    assert len(PALLADIAN_ROOM_RATIOS) == 6
    assert PALLADIAN_ROOM_RATIOS[2].ratio == sp.sqrt(2)


def test_schlafli_platonic_and_tilings_exact() -> None:
    """Prove symbolically the five Platonic solids, three Euclidean tilings, and hyperbolic."""
    platonic = []
    tilings = []
    for p in range(3, 8):
        for q in range(3, 8):
            rec = classify_schlafli(p, q)
            if rec.regime == "spherical_platonic":
                platonic.append((p, q))
                assert sp.simplify(rec.angular_defect) > 0
            elif rec.regime == "euclidean_tiling":
                tilings.append((p, q))
                assert sp.simplify(rec.angular_defect) == 0
            else:
                assert sp.simplify(rec.angular_defect) < 0
    assert set(platonic) == {(3, 3), (4, 3), (3, 4), (5, 3), (3, 5)}
    assert set(tilings) == {(3, 6), (4, 4), (6, 3)}
    with pytest.raises(ValueError):
        classify_schlafli(2, 3)


def test_dynamic_symmetry_model_exact_quadrances() -> None:
    """Verify every root-rectangle vertex constructed in geometor.model is exact symbolic."""
    model = build_dynamic_symmetry_model()
    by_id = {details.ID: pt for pt, details in model.items() if details.ID}
    pt_o = by_id["O"]
    assert sp.simplify(quadrance_exact(pt_o, by_id["A"]) - 1) == 0
    assert sp.simplify(quadrance_exact(pt_o, by_id["R2"]) - 2) == 0
    assert sp.simplify(quadrance_exact(pt_o, by_id["R3"]) - 3) == 0
    assert sp.simplify(quadrance_exact(pt_o, by_id["R4"]) - 4) == 0
    assert sp.simplify(quadrance_exact(pt_o, by_id["R5"]) - 5) == 0

    phi = (1 + sp.sqrt(5)) / 2
    assert sp.simplify(by_id["P1"].x - phi) == 0
    assert sp.simplify(by_id["Q1"].x - phi) == 0
    # Ensure zero SymPy Float atoms entered coordinates
    for pt in model.points:
        assert not pt.x.has(sp.Float)
        assert not pt.y.has(sp.Float)


def test_svg_erlanger_and_cli() -> None:
    """Verify Explorer SVG output parses as XML and CLI commands succeed."""
    svg = render_dynamic_symmetry_svg()
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    assert len(ERLANGER_HIERARCHY) == 5
    assert len(plan_harvest()) >= 10
    assert run(["summary", "--json"]) == 0
    assert run(["metallic", "--json"]) == 0
    assert run(["schlafli", "5", "3", "--json"]) == 0
    assert run(["erlanger", "--json"]) == 0
