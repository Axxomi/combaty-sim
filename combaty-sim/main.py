import sys
import random
from src.combat import attack
from src.weapons import Guns, Blade, Blunt, Throwables, Melee, FiringMode
from src.entities import Entity
from src.effects import add_effect

# Example entities
player = Entity(
    name="Player",
    health=100,
    speed=10,
    defense=5,
    strength_e=2,
    stamina=10,
    endurance=10,
    focus=5,
    slots=3,
)

enemy = Entity(
    name="Enemy",
    health=80,
    speed=8,
    defense=3,
    strength_e=1.5,
    stamina=8,
    endurance=7,
    focus=4,
    slots=2,
)

# Example weapon
pistol = Guns(
    name="Glock 17",
    price=400,
    damage=28,
    firing_mode=FiringMode.semi_auto,
    rpm=600,
    capacity=17,
    ammo="9x19mm",
    velocity=375,
    recoil=2,
    ricochet_chance=5,
    range=150,
    pen=10,
    weight=0.9,
    stopping_power=45,
)


# Simple CLI
def main():
    print("=== Combat CLI ===")
    while player.health > 0 and enemy.health > 0:
        cmd = input("Enter action (shoot/hit/quit): ").lower()
        if cmd == "shoot":
            attack(player, enemy, pistol)
        elif cmd == "hit":
            melee = Blade(
                name="Knife",
                price=100,
                damage=15,
                stamina=10,
                weight=5,
                range=1,
                decapitation=False,
                bleed=True,
                dismemberment=False,
                bleed_chance=0.3,  # fixed required param
            )
            attack(player, enemy, melee)
        elif cmd == "quit":
            print("Exiting...")
            sys.exit()
        else:
            print("Unknown command!")

    print("Combat ended!")


if __name__ == "__main__":
    main()
