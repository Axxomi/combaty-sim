from dataclasses import dataclass


@dataclass
class Armors:
    name: str
    armor: int
    strength: int
    speed: int
    weight: float  # in kilograms
    material: str  # e.g., 'Kevlar', 'UHMWPE', 'Steel', 'Ceramic'
    maker: str


I = {
    "CIV-23_vest": Armors(
        name="civilian_softie",
        armor=50,
        strength=10,
        speed=10,
        weight=1.8,
        material="Kevlar",
        maker="centia",
    )
}
IIA = {
    "812_vest": Armors(
        name="812_vest",
        armor=100,
        strength=9,
        speed=9,
        weight=2.0,
        material="Kevlar",
        maker="fod",
    ),
    "CIV-52_vest": Armors(
        name="CIV-52_vest",
        armor=105,
        strength=10,
        speed=10,
        weight=1.9,
        material="UHMWPE",
        maker="centia",
    ),
}
II = {
    "CIV-234_helmet": Armors(
        name="CIV-234_helmet",
        armor=60,
        strength=9,
        speed=9,
        weight=1.5,
        material="Kevlar/UHMWPE",
        maker="fod",
    ),
    "SF-8_helmet": Armors(
        name="SF-8_helmet",
        armor=65,
        strength=9,
        speed=9,
        weight=1.4,
        material="UHMWPE",
        maker="centia",
    ),
    "TAC-34_vest": Armors(
        name="TAC-34_vest",
        armor=150,
        strength=8,
        speed=8,
        weight=2.5,
        material="Kevlar/UHMWPE",
        maker="fod",
    ),
    "SF-23_vest": Armors(
        name="SF-23_vest",
        armor=155,
        strength=8,
        speed=9,
        weight=2.3,
        material="UHMWPE",
        maker="centia",
    ),
}
IIIA = {
    "CF-134_vest": Armors(
        name="CF-134_vest",
        armor=200,
        strength=7,
        speed=7,
        weight=3.0,
        material="Kevlar/Ceramic",
        maker="fod",
    ),
    "SFA-12_vest": Armors(
        name="SFA-12_vest",
        armor=210,
        strength=7,
        speed=8,
        weight=2.8,
        material="UHMWPE/Ceramic",
        maker="centia",
    ),
}
III = {
    "SS-34_helmet": Armors(
        name="SS-34_helmet",
        armor=120,
        strength=7,
        speed=7,
        weight=2.5,
        material="Steel/Ceramic",
        maker="fod",
    ),
    "TT-21_helmet": Armors(
        name="TT-21_helmet",
        armor=125,
        strength=7,
        speed=7,
        weight=2.3,
        material="UHMWPE/Ceramic",
        maker="centia",
    ),
    "AAP-3_plate": Armors(
        name="AAP-3_plate",
        armor=300,
        strength=5,
        speed=5,
        weight=6.5,
        material="Steel/Ceramic",
        maker="fod",
    ),
    "TT-12_plate": Armors(
        name="TT-12_plate",
        armor=310,
        strength=5,
        speed=6,
        weight=6.0,
        material="UHMWPE/Ceramic",
        maker="centia",
    ),
}
IV = {
    "SSA-34_helmet": Armors(
        name="SSA-34_helmet",
        armor=180,
        strength=5,
        speed=5,
        weight=3.5,
        material="Steel/Ceramic",
        maker="fod",
    ),
    "SK-21_helmet": Armors(
        name="SK-21_helmet",
        armor=190,
        strength=5,
        speed=5,
        weight=3.2,
        material="UHMWPE/Ceramic",
        maker="centia",
    ),
    "AAPS-154_vest": Armors(
        name="AAPS-154_vest",
        armor=400,
        strength=4,
        speed=4,
        weight=8.0,
        material="Steel/Ceramic",
        maker="fod",
    ),
    "SK-23_vest": Armors(
        name="SK-23_vest",
        armor=420,
        strength=4,
        speed=5,
        weight=7.5,
        material="UHMWPE/Ceramic",
        maker="centia",
    ),
}
Kit = {
    "the_fallen": Armors(
        name="the_fallen",
        armor=1670,
        strength=50,
        speed=50,
        weight=0,
        material="N/A",
        maker="N/A",
    )
}
