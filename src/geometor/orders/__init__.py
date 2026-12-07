"""Exact symbolic mathematical, proportional, polyhedral, and symmetry orders for GEOMETOR."""

from __future__ import annotations

from .catalog import (
    DEFAULT_SHELF_PATH,
    DrawingPlateSpec,
    ImprintMeta,
    OrderWork,
    PillarSpec,
    ShelfCatalog,
    load_shelf,
)
from .harvester import MirrorRecord, harvest_work, load_provenance, plan_harvest
from .parametric import (
    ERLANGER_HIERARCHY,
    PALLADIAN_ROOM_RATIOS,
    ErlangerLevel,
    MetallicOrder,
    PalladianRatio,
    SchlafliClassification,
    build_dynamic_symmetry_model,
    classify_schlafli,
    janet_shell_capacity_exact,
    metallic_mean,
    quadrance_exact,
    render_dynamic_symmetry_svg,
    telluric_helix_exact,
    tetrahedral_shell_sum_exact,
)

__version__ = "0.2.0"

__all__ = [
    "DEFAULT_SHELF_PATH",
    "ERLANGER_HIERARCHY",
    "PALLADIAN_ROOM_RATIOS",
    "DrawingPlateSpec",
    "ErlangerLevel",
    "ImprintMeta",
    "MetallicOrder",
    "MirrorRecord",
    "OrderWork",
    "PalladianRatio",
    "PillarSpec",
    "SchlafliClassification",
    "ShelfCatalog",
    "__version__",
    "build_dynamic_symmetry_model",
    "classify_schlafli",
    "harvest_work",
    "janet_shell_capacity_exact",
    "load_provenance",
    "load_shelf",
    "metallic_mean",
    "plan_harvest",
    "quadrance_exact",
    "render_dynamic_symmetry_svg",
    "telluric_helix_exact",
    "tetrahedral_shell_sum_exact",
]
