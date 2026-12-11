"""Pure BMI logic — no GUI imports, so it can be unit-tested anywhere.

The original first-semester project calculated BMI from weight in kilograms
and height in inches. That behaviour is preserved, and metric height (cm)
plus imperial weight (lb) are supported as well.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

INCH_TO_METER = 0.0254
CM_TO_METER = 0.01
LB_TO_KG = 0.45359237

# Plausible human ranges. Values outside them are almost certainly typos
# (for example height typed in centimetres into an inches field).
MIN_WEIGHT_KG, MAX_WEIGHT_KG = 2.0, 650.0
MIN_HEIGHT_M, MAX_HEIGHT_M = 0.5, 2.72


@dataclass(frozen=True)
class BmiResult:
    bmi: float
    category: str
    healthy_min_kg: float
    healthy_max_kg: float


def to_kilograms(weight: float, unit: str) -> float:
    unit = unit.strip().lower()
    if unit in ("kg", "kilogram", "kilograms"):
        return weight
    if unit in ("lb", "lbs", "pound", "pounds"):
        return weight * LB_TO_KG
    raise ValueError(f"Unsupported weight unit: {unit!r} (use kg or lb)")


def to_meters(height: float, unit: str) -> float:
    unit = unit.strip().lower()
    if unit in ("in", "inch", "inches"):
        return height * INCH_TO_METER
    if unit in ("cm", "centimeter", "centimeters", "centimetre", "centimetres"):
        return height * CM_TO_METER
    if unit in ("m", "meter", "meters", "metre", "metres"):
        return height
    raise ValueError(f"Unsupported height unit: {unit!r} (use in, cm or m)")


def classify(bmi: float) -> str:
    """WHO adult categories, with no gaps between the bands."""
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25.0:
        return "Normal weight"
    if bmi < 30.0:
        return "Overweight"
    if bmi < 35.0:
        return "Obesity class I"
    if bmi < 40.0:
        return "Obesity class II"
    return "Obesity class III"


def calculate_bmi(
    weight: float,
    height: float,
    weight_unit: str = "kg",
    height_unit: str = "in",
) -> BmiResult:
    if not (math.isfinite(weight) and math.isfinite(height)):
        raise ValueError("Weight and height must be numbers.")
    weight_kg = to_kilograms(weight, weight_unit)
    height_m = to_meters(height, height_unit)
    if not MIN_WEIGHT_KG <= weight_kg <= MAX_WEIGHT_KG:
        raise ValueError("Please enter a realistic weight.")
    if not MIN_HEIGHT_M <= height_m <= MAX_HEIGHT_M:
        raise ValueError("Please enter a realistic height — check the unit.")
    bmi = weight_kg / (height_m**2)
    return BmiResult(
        bmi=bmi,
        category=classify(bmi),
        healthy_min_kg=18.5 * height_m**2,
        healthy_max_kg=24.9 * height_m**2,
    )
