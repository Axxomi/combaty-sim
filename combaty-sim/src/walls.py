from dataclasses import dataclass


@dataclass
class Walls:
    durability: int
    ricochet_strength: int
    flammable: bool
    repair_time: float
    repair_cost: int


wall_types = {
    "steel": Walls(
        durability=250,
        ricochet_strength=15,
        flammable=False,
        repair_time=120,
        repair_cost=50,
    ),
    "concrete": Walls(
        durability=20,
        ricochet_strength=10,
        flammable=False,
        repair_time=90,
        repair_cost=30,
    ),
    "cardboard": Walls(
        durability=10,
        ricochet_strength=0,
        flammable=True,
        repair_time=30,
        repair_cost=10,
    ),
}
