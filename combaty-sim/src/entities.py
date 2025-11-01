from dataclasses import dataclass, field
from collections import defaultdict


@dataclass
class Entity:
    name: str
    health: float
    speed: float
    defense: int
    strength_e: float
    stamina: int
    endurance: int
    focus: int
    slots: int
    max_health: float = field(init=False)
    status_effects: dict = field(default_factory=lambda: defaultdict(list))

    def __post_init__(self):
        self.max_health = self.health


def health_bar(entity: "Entity", length: int = 20):
    ratio = max(entity.health, 0) / entity.max_health
    filled = int(length * ratio)
    bar = "█" * filled + "-" * (length - filled)
    return f"{entity.name}: [{bar}] {entity.health:.1f}/{entity.max_health} HP"


human = {
    "kernal": Entity(
        name="kernal",
        health=100,
        speed=15,
        defense=15,
        strength_e=1.1,
        stamina=675,
        endurance=40,
        focus=30,
        slots=35,
    ),
    "anchor": Entity(
        name="anchor",
        health=340,
        speed=25,
        defense=50,
        strength_e=1.4,
        stamina=780,
        endurance=48,
        focus=0,
        slots=40,
    ),
}
