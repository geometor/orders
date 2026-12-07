"""Exact symbolic mathematical, proportional, polyhedral, and symmetry order engines."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import sympy as sp
import sympy.geometry as spg

from geometor.explorer.render import render_model_svg
from geometor.model import Model

__all__ = [
    "ERLANGER_HIERARCHY",
    "PALLADIAN_ROOM_RATIOS",
    "ErlangerLevel",
    "MetallicOrder",
    "PalladianRatio",
    "SchlafliClassification",
    "build_dynamic_symmetry_model",
    "classify_schlafli",
    "janet_shell_capacity_exact",
    "metallic_mean",
    "quadrance_exact",
    "render_dynamic_symmetry_svg",
    "telluric_helix_exact",
    "tetrahedral_shell_sum_exact",
]


@dataclass(frozen=True, slots=True)
class MetallicOrder:
    """Exact symbolic metallic mean satisfying ``x**2 - n*x - 1 = 0``."""

    index: int
    name: str
    exact_expr: sp.Expr
    minimal_polynomial: sp.Expr
    continued_fraction_period: int

    def to_dict(self) -> dict[str, Any]:
        """Serialize metallic mean descriptor to JSON-compatible strings.

        Returns:
            Dictionary with exact SymPy string and decimal reference approximation.
        """
        return {
            "index": self.index,
            "name": self.name,
            "exact": str(self.exact_expr),
            "minimal_polynomial": str(self.minimal_polynomial),
            "continued_fraction_period": self.continued_fraction_period,
            "approx": str(sp.N(self.exact_expr, 12)),
        }


@dataclass(frozen=True, slots=True)
class PalladianRatio:
    """Canonical room proportion from Palladio's *I quattro libri* (Book I, Ch. 21)."""

    name: str
    width: sp.Expr
    length: sp.Expr
    musical_interval: str
    algebraic_field: str

    @property
    def ratio(self) -> sp.Expr:
        """Exact symbolic aspect ratio ``length / width``."""
        return sp.simplify(self.length / self.width)

    def to_dict(self) -> dict[str, str]:
        """Serialize Palladian ratio descriptor to JSON-compatible strings.

        Returns:
            Dictionary with exact ratio and harmonic metadata.
        """
        return {
            "name": self.name,
            "ratio": str(self.ratio),
            "musical_interval": self.musical_interval,
            "algebraic_field": self.algebraic_field,
        }


@dataclass(frozen=True, slots=True)
class SchlafliClassification:
    """Exact symbolic classification of a regular Schläfli symbol ``{p, q}``."""

    p: int
    q: int
    regime: str
    name: str
    vertex_angle_sum: sp.Expr
    angular_defect: sp.Expr
    schlafli_sum: sp.Rational

    def to_dict(self) -> dict[str, Any]:
        """Serialize Schläfli classification record with exact symbolic strings.

        Returns:
            Dictionary describing regime, defect, and symbolic sum ``1/p + 1/q``.
        """
        return {
            "symbol": f"{{{self.p}, {self.q}}}",
            "p": self.p,
            "q": self.q,
            "regime": self.regime,
            "name": self.name,
            "vertex_angle_sum": str(self.vertex_angle_sum),
            "angular_defect": str(self.angular_defect),
            "schlafli_sum": str(self.schlafli_sum),
        }


@dataclass(frozen=True, slots=True)
class ErlangerLevel:
    """One rung in Felix Klein's 1872 *Erlanger Programm* transformation hierarchy."""

    rank: int
    geometry: str
    transformation_group: str
    rational_invariants: tuple[str, ...]
    classical_witness: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize Erlanger hierarchy level to a JSON-compatible dictionary.

        Returns:
            Dictionary containing group, invariants, and classical witness.
        """
        data = asdict(self)
        data["rational_invariants"] = list(self.rational_invariants)
        return data


_METALLIC_NAMES: dict[int, str] = {
    1: "Golden Mean (phi)",
    2: "Silver Mean (delta_S)",
    3: "Bronze Mean",
    4: "Copper Mean",
    5: "Nickel Mean",
}

_PLATONIC_NAMES: dict[tuple[int, int], str] = {
    (3, 3): "Tetrahedron",
    (4, 3): "Hexahedron (Cube)",
    (3, 4): "Octahedron",
    (5, 3): "Dodecahedron",
    (3, 5): "Icosahedron",
}

_TILING_NAMES: dict[tuple[int, int], str] = {
    (3, 6): "Triangular Euclidean Tiling",
    (4, 4): "Square Euclidean Tiling",
    (6, 3): "Hexagonal Euclidean Tiling",
}


PALLADIAN_ROOM_RATIOS: tuple[PalladianRatio, ...] = (
    PalladianRatio("Square", sp.Integer(1), sp.Integer(1), "Unison (1:1)", "Q"),
    PalladianRatio("Sesquitertia", sp.Integer(3), sp.Integer(4), "Perfect Fourth (4:3)", "Q"),
    PalladianRatio(
        "Diagonal Square",
        sp.Integer(1),
        sp.sqrt(2),
        "Root-2 Irrational (1:sqrt(2))",
        "Q(sqrt(2))",
    ),
    PalladianRatio("Sesquialtera", sp.Integer(2), sp.Integer(3), "Perfect Fifth (3:2)", "Q"),
    PalladianRatio("Superbipartiens", sp.Integer(3), sp.Integer(5), "Major Sixth (5:3)", "Q"),
    PalladianRatio("Double Square", sp.Integer(1), sp.Integer(2), "Octave (2:1)", "Q"),
)


ERLANGER_HIERARCHY: tuple[ErlangerLevel, ...] = (
    ErlangerLevel(
        rank=1,
        geometry="Euclidean (Metric) Geometry",
        transformation_group="Isometries E(n) (translations, rotations, reflections)",
        rational_invariants=("quadrance Q(A,B)", "spread s(l1,l2)", "signed area"),
        classical_witness="Euclid Elements Books I–IV, Vignola modular scaling",
    ),
    ErlangerLevel(
        rank=2,
        geometry="Similarity Geometry",
        transformation_group="Similarities Sim(n) (isometries + uniform dilations)",
        rational_invariants=("spread s(l1,l2)", "quadrance ratios Q1/Q2", "metallic ratios"),
        classical_witness="Euclid Book VI, Hambidge Dynamic Symmetry, Classical Orders",
    ),
    ErlangerLevel(
        rank=3,
        geometry="Affine Geometry",
        transformation_group="Affine Group Aff(n) (linear maps + translations)",
        rational_invariants=("parallelism (s = 0)", "ratios along parallel lines", "midpoints"),
        classical_witness="Euler, D'Arcy Thompson affine coordinate grids",
    ),
    ErlangerLevel(
        rank=4,
        geometry="Projective Geometry",
        transformation_group="Projective Linear Group PGL(n+1)",
        rational_invariants=("incidence", "collinearity", "cross-ratio (A,B;C,D)", "conics"),
        classical_witness="Pappus, Desargues, Pascal, von Staudt, geometor.divine",
    ),
    ErlangerLevel(
        rank=5,
        geometry="Topology (Analysis Situs)",
        transformation_group="Homeomorphisms Homeo(X)",
        rational_invariants=("connectedness", "Euler characteristic V - E + F", "genus"),
        classical_witness="Euler polyhedral formula, Poincaré Analysis Situs",
    ),
)


def metallic_mean(n: int) -> MetallicOrder:
    """Compute the exact symbolic ``n``-th metallic mean ``(n + sqrt(n**2 + 4)) / 2``.

    Args:
        n: Positive integer index (``1`` = Golden, ``2`` = Silver, ``3`` = Bronze, ...).

    Returns:
        Exact :class:`MetallicOrder` descriptor.

    Raises:
        ValueError: If ``n < 1``.
    """
    if n < 1:
        raise ValueError(f"Metallic mean index n must be >= 1, got {n}")
    x = sp.Symbol("x")
    exact = sp.simplify((sp.Integer(n) + sp.sqrt(sp.Integer(n * n + 4))) / sp.Integer(2))
    poly = x**2 - sp.Integer(n) * x - sp.Integer(1)
    return MetallicOrder(
        index=n,
        name=_METALLIC_NAMES.get(n, f"Metallic Mean sigma_{n}"),
        exact_expr=exact,
        minimal_polynomial=poly,
        continued_fraction_period=n,
    )


def classify_schlafli(p: int, q: int) -> SchlafliClassification:
    """Classify regular Schläfli symbol ``{p, q}`` via exact symbolic angular defect.

    Uses ``1/p + 1/q`` against ``1/2`` to separate the 5 Platonic spherical orders
    (``> 1/2``), the 3 Euclidean plane tilings (``= 1/2``), and hyperbolic tessellations
    (``< 1/2``).

    Args:
        p: Number of edges per regular polygon face (``p >= 3``).
        q: Number of faces meeting at each vertex (``q >= 3``).

    Returns:
        Exact :class:`SchlafliClassification` record.

    Raises:
        ValueError: If ``p < 3`` or ``q < 3``.
    """
    if p < 3 or q < 3:
        raise ValueError(f"Schlafli symbol requires p >= 3 and q >= 3, got {{{p}, {q}}}")
    s_sum = sp.Rational(1, p) + sp.Rational(1, q)
    interior = sp.Rational(p - 2, p) * sp.pi
    v_sum = sp.simplify(sp.Integer(q) * interior)
    defect = sp.simplify(2 * sp.pi - v_sum)
    half = sp.Rational(1, 2)
    if s_sum > half:
        regime = "spherical_platonic"
        name = _PLATONIC_NAMES[(p, q)]
    elif s_sum == half:
        regime = "euclidean_tiling"
        name = _TILING_NAMES[(p, q)]
    else:
        regime = "hyperbolic_tiling"
        name = f"Hyperbolic {{{p}, {q}}} Order"
    return SchlafliClassification(
        p=p,
        q=q,
        regime=regime,
        name=name,
        vertex_angle_sum=v_sum,
        angular_defect=defect,
        schlafli_sum=s_sum,
    )


def quadrance_exact(pt_a: spg.Point, pt_b: spg.Point) -> sp.Expr:
    """Compute exact Rational Trigonometry quadrance ``Q(A, B) = dx**2 + dy**2``.

    Args:
        pt_a: Exact SymPy 2D point.
        pt_b: Exact SymPy 2D point.

    Returns:
        Simplified exact symbolic quadrance expression.
    """
    return sp.simplify((pt_b.x - pt_a.x) ** 2 + (pt_b.y - pt_a.y) ** 2)


def build_dynamic_symmetry_model() -> Model:
    """Construct the Dynamic Symmetry root-rectangle & golden-section ladder in ``geometor.model``.

    Uses pure straightedge-and-compass targeted intersections (``auto_intersect=False``)
    over exact SymPy algebra to construct the unit square followed by exact root rectangles
    ``sqrt(2)``, ``sqrt(3)``, ``sqrt(4) = 2``, ``sqrt(5)``, and the Golden Rectangle ``phi``.

    Returns:
        Verified exact :class:`geometor.model.Model` instance.
    """
    model = Model(name="dynamic_symmetry_orders", auto_intersect=False)

    # Given unit square O(0,0), A(1,0), B(1,1), C(0,1)
    pt_o = model.set_point(sp.Integer(0), sp.Integer(0), ID="O", classes=["given"])
    pt_a = model.set_point(sp.Integer(1), sp.Integer(0), ID="A", classes=["given"])
    pt_b = model.set_point(sp.Integer(1), sp.Integer(1), ID="B", classes=["given"])
    pt_c = model.set_point(sp.Integer(0), sp.Integer(1), ID="C", classes=["given"])

    # Base and crown horizontal guide lines
    base_line = model.construct_line(pt_o, pt_a, ID="L0", guide=True)
    top_line = model.construct_line(pt_c, pt_b, ID="L1", guide=True)

    # Unit square boundary
    model.construct_segment(pt_o, pt_c, ID="S0")
    model.construct_segment(pt_a, pt_b, ID="S1")

    # Root-2: sweep diagonal OB (length sqrt(2)) onto L0 and CA onto L1
    c_r2 = model.construct_circle(pt_o, pt_b, ID="C2", guide=True)
    c_t2 = model.construct_circle(pt_c, pt_a, ID="CT2", guide=True)
    pt_r2 = model.intersect(c_r2, base_line, on_ray=(pt_o, pt_a), ID="R2")
    pt_t2 = model.intersect(c_t2, top_line, on_ray=(pt_c, pt_b), ID="T2")
    model.construct_segment(pt_r2, pt_t2, ID="S2")

    # Root-3: sweep OT2 onto L0 and CR2 onto L1
    c_r3 = model.construct_circle(pt_o, pt_t2, ID="C3", guide=True)
    c_t3 = model.construct_circle(pt_c, pt_r2, ID="CT3", guide=True)
    pt_r3 = model.intersect(c_r3, base_line, on_ray=(pt_o, pt_a), ID="R3")
    pt_t3 = model.intersect(c_t3, top_line, on_ray=(pt_c, pt_b), ID="T3")
    model.construct_segment(pt_r3, pt_t3, ID="S3")

    # Root-4 (Double Square = 2): sweep OT3 onto L0 and CR3 onto L1
    c_r4 = model.construct_circle(pt_o, pt_t3, ID="C4", guide=True)
    c_t4 = model.construct_circle(pt_c, pt_r3, ID="CT4", guide=True)
    pt_r4 = model.intersect(c_r4, base_line, on_ray=(pt_o, pt_a), ID="R4")
    pt_t4 = model.intersect(c_t4, top_line, on_ray=(pt_c, pt_b), ID="T4")
    model.construct_segment(pt_r4, pt_t4, ID="S4")

    # Root-5: sweep OT4 onto L0 and CR4 onto L1
    c_r5 = model.construct_circle(pt_o, pt_t4, ID="C5", guide=True)
    c_t5 = model.construct_circle(pt_c, pt_r4, ID="CT5", guide=True)
    pt_r5 = model.intersect(c_r5, base_line, on_ray=(pt_o, pt_a), ID="R5")
    pt_t5 = model.intersect(c_t5, top_line, on_ray=(pt_c, pt_b), ID="T5")
    model.construct_segment(pt_r5, pt_t5, ID="S5")

    # Golden Rectangle (phi = (1 + sqrt(5))/2): midpoint M(1/2,0) sweep MB onto L0
    pt_m = model.set_point(sp.Rational(1, 2), sp.Integer(0), ID="M", guide=True)
    pt_n = model.set_point(sp.Rational(1, 2), sp.Integer(1), ID="N", guide=True)
    c_phi_b = model.construct_circle(pt_m, pt_b, ID="CP1", classes=["golden"])
    c_phi_t = model.construct_circle(pt_n, pt_a, ID="CP2", guide=True)
    pt_p1 = model.intersect(c_phi_b, base_line, on_ray=(pt_o, pt_a), ID="P1", classes=["golden"])
    pt_q1 = model.intersect(c_phi_t, top_line, on_ray=(pt_c, pt_b), ID="Q1", classes=["golden"])
    model.construct_segment(pt_p1, pt_q1, ID="SP", classes=["golden"])

    # Top and bottom enclosing edges of the root-5 ladder
    model.construct_segment(pt_o, pt_r5, ID="SB")
    model.construct_segment(pt_c, pt_t5, ID="ST")

    return model


def render_dynamic_symmetry_svg() -> str:
    """Render the exact ``geometor.model`` Dynamic Symmetry ladder via ``geometor.explorer``.

    Returns:
        XML-valid interactive GEOMETOR SVG string.
    """
    model = build_dynamic_symmetry_model()
    return render_model_svg(
        model,
        view_box=(-0.45, -0.55, 3.15, 2.1),
        graphic_id="dynamic-symmetry-orders",
        include_style=True,
    )


def janet_shell_capacity_exact(period: int) -> sp.Integer:
    """Compute Charles Janet's exact ``2*k**2`` Left-Step period capacity symbolically.

    Periods pair symmetrically as ``(2, 2, 8, 8, 18, 18, 32, 32, ...)`` where
    ``k = floor((period + 1) / 2)``.

    Args:
        period: Positive integer Janet period index (``period >= 1``).

    Returns:
        Exact :class:`sympy.Integer` capacity ``2 * k**2``.

    Raises:
        ValueError: If ``period < 1``.
    """
    if period < 1:
        raise ValueError(f"Janet period must be >= 1, got {period}")
    k = sp.Integer((period + 1) // 2)
    return sp.Integer(2) * (k**2)


def tetrahedral_shell_sum_exact(max_period: int) -> sp.Integer:
    """Return the exact cumulative element count across the first ``max_period`` Janet periods.

    Matches doubled tetrahedral-number packing (``2, 4, 12, 20, 38, 56, 88, 120``).

    Args:
        max_period: Positive number of Janet periods (``max_period >= 1``).

    Returns:
        Exact :class:`sympy.Integer` cumulative capacity.
    """
    if max_period < 1:
        raise ValueError(f"max_period must be >= 1, got {max_period}")
    return sp.Integer(sum(janet_shell_capacity_exact(p) for p in range(1, max_period + 1)))


def telluric_helix_exact(
    atomic_weight: sp.Rational | int,
    circumference: int = 16,
) -> tuple[sp.Expr, sp.Expr, sp.Rational]:
    """Compute exact symbolic 3D coordinates on Chancourtois's 1862 *Vis Tellurique* helix.

    A 45-degree cylindrical helix of period ``circumference = 16`` (oxygen atomic weight)
    places homologous chemical elements along vertical generators of the unit cylinder.

    Args:
        atomic_weight: Exact rational or integer atomic weight (e.g. ``16`` for Oxygen).
        circumference: Helical period base (default ``16``).

    Returns:
        Exact symbolic tuple ``(cos(theta), sin(theta), atomic_weight / circumference)``.
    """
    w = sp.Rational(atomic_weight)
    c = sp.Integer(circumference)
    theta = sp.Integer(2) * sp.pi * w / c
    return (sp.simplify(sp.cos(theta)), sp.simplify(sp.sin(theta)), sp.Rational(w, c))

