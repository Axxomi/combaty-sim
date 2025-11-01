from dataclasses import dataclass
from typing import Optional


@dataclass
class SafeTools:
    name: str
    effect: str
    duration: int
    use_time: int
    consumable: bool
    cooldown: int
    heal_amount: int
    buff_type: str
    buff_value: int
    od_chance: Optional[float] = 0  # overdose


stims = {
    "SR.342_wild_horse": SafeTools(
        name="SR.342",
        effect="vomit",
        duration=0,
        use_time=10,
        consumable=True,
        cooldown=0,
        heal_amount=9999,
        buff_type="N/A",
        buff_value=0,
        od_chance=25.50,
    )
}
