from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Metadata:
    title: str
    source: str
    imported_on: date


@dataclass(frozen=True)
class Nutrients:
    calories: str | None
    fat: str | None
    carbohydrates: str | None
    protein: str | None


@dataclass(frozen=True)
class Recipe:
    metadata: Metadata
    canonical_url: str
    yields: str
    ingredients: list[str]
    instructions: list[str]
    nutrients: Nutrients | None
