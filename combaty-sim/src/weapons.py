from dataclasses import dataclass
from enum import Enum
from typing import Optional


class FiringMode(Enum):
    manual = "manual"
    semi_auto = "semi_auto"
    burst = "burst"
    full_auto = "full_auto"


@dataclass
class Guns:
    name: str
    price: int
    damage: float
    firing_mode: FiringMode
    rpm: int
    capacity: int
    ammo: str
    velocity: int
    recoil: int
    ricochet_chance: int
    range: int  # meters
    pen: int  # inches
    weight: float  # kg
    stopping_power: int


# Weapon categories
sniper = {
    "bfg_50": Guns(
        name="bfg_50",
        price=110000,
        damage=100,
        firing_mode=FiringMode.manual,
        rpm=17,
        capacity=1,
        ammo=".50 bmg",
        velocity=850,
        recoil=15,
        ricochet_chance=15,
        range=2200,
        pen=100,
        weight=9.9,
        stopping_power=200,
    ),
    "ntw_20": Guns(
        name="ntw_20",
        price=165000,
        damage=120,
        firing_mode=FiringMode.semi_auto,
        rpm=25,
        capacity=5,
        ammo=".20mm",
        velocity=1000,
        recoil=20,
        ricochet_chance=5,
        range=2500,
        pen=95,
        weight=15.0,
        stopping_power=220,
    ),
    "mosin_nagant": Guns(
        name="mosin_nagant",
        price=2000,
        damage=75,
        firing_mode=FiringMode.manual,
        rpm=40,
        capacity=5,
        ammo="7.62x54mmr",
        velocity=830,
        recoil=12,
        ricochet_chance=10,
        range=800,
        pen=65,
        weight=4.0,
        stopping_power=150,
    ),
}
ar = {
    "ak_47": Guns(
        name="ak_47",
        price=1125,
        damage=48,
        firing_mode=FiringMode.full_auto,
        rpm=600,
        capacity=30,
        ammo="7.62x39mm",
        velocity=715,
        recoil=10,
        ricochet_chance=20,
        range=350,
        pen=25,
        weight=4.3,
        stopping_power=90,
    ),
    "patriot": Guns(
        name="patriot",
        price=1500,
        damage=28,
        firing_mode=FiringMode.full_auto,
        rpm=1100,
        capacity=100,
        ammo="5.56x45mm nato",
        velocity=930,
        recoil=6,
        ricochet_chance=50,
        range=550,
        pen=10,
        weight=6.5,
        stopping_power=75,
    ),
    "spartan": Guns(
        name="spartan",
        price=1750,
        damage=35,
        firing_mode=FiringMode.full_auto,
        rpm=900,
        capacity=50,
        ammo="7.62x51mm nato",
        velocity=840,
        recoil=5,
        ricochet_chance=35,
        range=800,
        pen=35,
        weight=7.5,
        stopping_power=95,
    ),
    "as_val": Guns(
        name="as_val",
        price=14500,
        damage=42,
        firing_mode=FiringMode.full_auto,
        rpm=900,
        capacity=20,
        ammo="9x39mm",
        velocity=315,
        recoil=3,
        ricochet_chance=7,
        range=400,
        pen=40,
        weight=3.0,
        stopping_power=85,
    ),
}
smg = {
    "mp5": Guns(
        name="mp5",
        price=3500,
        damage=35,
        firing_mode=FiringMode.full_auto,
        rpm=800,
        capacity=30,
        ammo="9x19mm",
        velocity=400,
        recoil=4,
        ricochet_chance=10,
        range=200,
        pen=15,
        weight=3.1,
        stopping_power=60,
    ),
    "kriss_vector": Guns(
        name="kriss_vector",
        price=3650,
        damage=33,
        firing_mode=FiringMode.full_auto,
        rpm=1200,
        capacity=30,
        ammo="9x19mm",
        velocity=400,
        recoil=3,
        ricochet_chance=8,
        range=150,
        pen=14,
        weight=2.7,
        stopping_power=55,
    ),
}
lmg = {
    "hk51b": Guns(
        name="hk51b",
        price=25700,
        damage=40,
        firing_mode=FiringMode.full_auto,
        rpm=900,
        capacity=30,
        ammo="5.56x45mm",
        velocity=920,
        recoil=12,
        ricochet_chance=8,
        range=500,
        pen=35,
        weight=3.3,
        stopping_power=90,
    ),
    "mg42": Guns(
        name="mg42",
        price=50850,
        damage=50,
        firing_mode=FiringMode.full_auto,
        rpm=1200,
        capacity=50,
        ammo="7.92x57mm mauser",
        velocity=760,
        recoil=14,
        ricochet_chance=12,
        range=1000,
        pen=55,
        weight=11.5,
        stopping_power=110,
    ),
    "m60": Guns(
        name="m60",
        price=42350,
        damage=45,
        firing_mode=FiringMode.full_auto,
        rpm=550,
        capacity=100,
        ammo="7.62x51mm nato",
        velocity=853,
        recoil=13,
        ricochet_chance=10,
        range=1100,
        pen=48,
        weight=10.5,
        stopping_power=100,
    ),
}
misc = {
    "pir": Guns(
        name="pir",
        price=200000,
        damage=87,
        firing_mode=FiringMode.full_auto,
        rpm=180,
        capacity=30,
        ammo="reactor cells",
        velocity=8440,
        recoil=20,
        ricochet_chance=0,
        range=800,
        pen=45,
        weight=14.0,
        stopping_power=150,
    ),
}
explosive = {
    "at4": Guns(
        name="at4",
        price=39500,
        damage=200,
        firing_mode=FiringMode.manual,
        rpm=1,
        capacity=1,
        ammo="84mm rocket",
        velocity=220,
        recoil=20,
        ricochet_chance=0,
        range=300,
        pen=150,
        weight=7.3,
        stopping_power=400,
    ),
    "m32a1": Guns(
        name="m32a1",
        price=45000,
        damage=70,
        firing_mode=FiringMode.semi_auto,
        rpm=300,
        capacity=6,
        ammo="40mm grenade",
        velocity=76,
        recoil=18,
        ricochet_chance=2,
        range=400,
        pen=40,
        weight=6.8,
        stopping_power=140,
    ),
    "fn40gl": Guns(
        name="fn40gl",
        price=37500,
        damage=75,
        firing_mode=FiringMode.manual,
        rpm=350,
        capacity=1,
        ammo="40mm grenade",
        velocity=76,
        recoil=15,
        ricochet_chance=2,
        range=350,
        pen=35,
        weight=1.9,
        stopping_power=145,
    ),
}
pistols = {
    "g-17": Guns(
        name="g-17",
        price=400,
        damage=28,
        firing_mode=FiringMode.semi_auto,
        rpm=600,
        capacity=17,
        ammo="9x19mm",
        velocity=375,
        recoil=3,
        ricochet_chance=5,
        range=150,
        pen=10,
        weight=0.9,
        stopping_power=45,
    ),
    "1911": Guns(
        name="1911",
        price=600,
        damage=35,
        firing_mode=FiringMode.semi_auto,
        rpm=400,
        capacity=7,
        ammo=".45 acp",
        velocity=260,
        recoil=6,
        ricochet_chance=3,
        range=120,
        pen=15,
        weight=1.1,
        stopping_power=60,
    ),
    "desert_eagle": Guns(
        name="desert_eagle",
        price=1200,
        damage=70,
        firing_mode=FiringMode.semi_auto,
        rpm=300,
        capacity=7,
        ammo=".50 ae",
        velocity=450,
        recoil=12,
        ricochet_chance=7,
        range=200,
        pen=30,
        weight=2.0,
        stopping_power=110,
    ),
    "desert_beast": Guns(
        name="desert_beast",
        price=2400,
        damage=84,
        firing_mode=FiringMode.semi_auto,
        rpm=230,
        capacity=4,
        ammo=".75 ae",
        velocity=600,
        recoil=14,
        ricochet_chance=5,
        range=280,
        pen=50,
        weight=3.9,
        stopping_power=210,
    ),
    "revolver": Guns(
        name="revolver",
        price=1250,
        damage=55,
        firing_mode=FiringMode.manual,
        rpm=120,
        capacity=6,
        ammo=".357 magnum",
        velocity=410,
        recoil=8,
        ricochet_chance=4,
        range=50,
        pen=15,
        weight=1.2,
        stopping_power=80,
    ),
    "g-18": Guns(
        name="g-18",
        price=1100,
        damage=25,
        firing_mode=FiringMode.full_auto,
        rpm=1200,
        capacity=17,
        ammo="9x19mm",
        velocity=375,
        recoil=3,
        ricochet_chance=6,
        range=140,
        pen=9,
        weight=0.9,
        stopping_power=40,
    ),
}


@dataclass
class Bow:
    name: str
    price: int
    damage: int
    arrows: int
    ammo: str
    muzzle_velocity: int
    ricochet_chance: int
    range: int  # meters
    pen: int  # inchs
    weight: float  # kg
    stopping_power: int


special = {
    "dragon_rise": Bow(
        name="dragon_rise",
        price=1000,
        damage=5,
        arrows=1,
        ammo="sitna arrows",
        muzzle_velocity=10,
        ricochet_chance=5,
        range=50,
        pen=5,
        weight=2.3,
        stopping_power=23,
    )
}


@dataclass
class Melee:
    name: str
    price: int
    damage: int
    stamina: float
    weight: float  # kg
    range: float


@dataclass
class Blunt(Melee):
    concussion: float
    timeout: float
    fracture: float
    cripple: float


@dataclass
class Blade(Melee):
    decapitation: float
    bleed_chance: float
    bleed: float
    dismemberment: float


melee_blunts = {
    "sledgehammer": Blunt(
        name="sledgehammer",
        price=750,
        damage=70,
        stamina=15,
        weight=20,
        range=1.5,
        concussion=0.7,
        timeout=4,
        fracture=0.7,
        cripple=0.8,
    ),
}

melee_blades = {
    "executioner": Blade(
        name="executioner",
        price=15000,
        damage=38,
        stamina=30,
        weight=1.82,
        range=1.3,
        decapitation=1.0,
        bleed_chance=1.0,
        bleed=10,
        dismemberment=1.0,
    ),
    "blade_of_ash": Blade(
        name="blade_of_ash",
        price=1,
        damage=45,
        stamina=12,
        weight=0.9,
        range=1.5,
        decapitation=0.01,
        bleed_chance=0.55,
        bleed=8,
        dismemberment=0.1,
    ),
    "katana": Blade(
        name="katana",
        price=350,
        damage=25,
        stamina=7,
        weight=10,
        range=1.2,
        decapitation=0.62,
        bleed_chance=0.9,
        bleed=5,
        dismemberment=0.3,
    ),
}


@dataclass
class Throwables:
    name: str
    price: int
    damage: int
    effect: str
    active: int
    use_time: float
    radius: int
    throwable: bool
    consumable: bool
    trigger_type: str
    stun: float
    burning: Optional[bool] = False
    timed_time: Optional[float] = 0


explosives = {
    "M67": Throwables(
        name="M67",
        price=1500,
        damage=85,
        effect="N/A",
        active=0,
        use_time=0.3,
        radius=45,
        throwable=True,
        consumable=True,
        trigger_type="timed",
        stun=5,
        timed_time=5.5,
    )
}
traps = {}


@dataclass
class Service:
    name: str
    type: str  # e.g., "airstrike", "missile", "supply_drop"
    delivery_unit: str  # aircraft, missile, drone
    damage: int  # total damage dealt (0 if non-damaging)
    area_of_effect: float  # radius in meters/tiles
    duration: float  # how long it lasts (bombs = 0, smoke = 10s)
    cooldown: float  # time before you can call again
    deploy_time: float  # how long it takes to arrive/use
    ammo_consumed: int  # units used per call
    effect: str  # stun, smoke, buff, etc.


airstrike = {
    "p-51": Service(
        name="p-51",
        type="airstrike",
        delivery_unit="p-51 mustang",
        damage=500,
        area_of_effect=30,
        duration=0,
        cooldown=120,
        deploy_time=10,
        ammo_consumed=1,
        effect="bombing",
    )
}
