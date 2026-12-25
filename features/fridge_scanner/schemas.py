from dataclasses import dataclass, field


@dataclass
class DetectedItem:
    name: str
    quantity: str | None = None  # free text such as "6" or "half a bag"
    confidence: float | None = None  # 0 to 1 when the provider gives one


@dataclass
class MacroTargets:
    calories: int
    protein_g: int
    carbs_g: int
    fat_g: int


@dataclass
class PlanRequest:
    items: list[str]
    targets: MacroTargets
    budget_gbp: float | None = None
    dietary_needs: list[str] = field(default_factory=list)
