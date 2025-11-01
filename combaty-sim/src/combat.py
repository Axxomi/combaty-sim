import random
from .weapons import Guns, Blade, Blunt, Throwables, Melee
from .effects import add_effect
from .entities import health_bar
from .colors import YELLOW, RESET

def attack(attacker, target, weapon):
    if target.health <= 0:
        print(f"{target.name} is already down.")
        return

    # --- GUNS ---
    if isinstance(weapon, Guns):
        if weapon.capacity <= 0:
            print("No ammo!")
            return
        weapon.capacity -= 1
        actual_damage = weapon.damage / (1 + target.defense)
        target.health -= actual_damage
        print(f"{attacker.name} shot {target.name} for {actual_damage:.1f}! Ammo left: {weapon.capacity}")

    # --- BLADE ---
    elif isinstance(weapon, Blade):
        actual_damage = weapon.damage / (0.5 + target.defense)
        target.health -= actual_damage
        print(f"{attacker.name} slashed {target.name} for {actual_damage:.1f} dmg!")
        if random.random() < weapon.bleed_chance:
            add_effect(target, "bleed", int(weapon.bleed), 5)
        else:
            print(f"{target.name} resisted the bleed!")

    # --- BLUNT ---
    elif isinstance(weapon, Blunt):
        actual_damage = weapon.damage / (0.6 + target.defense)
        target.health -= actual_damage
        print(f"{attacker.name} smashed {target.name} for {actual_damage:.1f} dmg!")
        if weapon.fracture > 0 and random.random() < weapon.fracture:
            add_effect(target, "fracture", int(weapon.fracture * 2), 3)
        else:
            print(f"{target.name} resisted the fracture!")

    # --- THROWABLES ---
    elif isinstance(weapon, Throwables):
        actual_damage = weapon.damage / (0.8 + target.defense)
        target.health -= actual_damage
        print(f"{attacker.name} threw {weapon.name} at {target.name} for {actual_damage:.1f} dmg!")
        if weapon.burning:
            add_effect(target, "burn", int(weapon.damage * 0.2), weapon.active)
        if weapon.stun > 0 and random.random() < weapon.stun:
            print(f"{YELLOW}{target.name} is stunned by {weapon.name}!{RESET}")
        elif weapon.stun > 0:
            print(f"{target.name} resisted the stun!")

    # --- MELEE ---
    elif isinstance(weapon, Melee):
        actual_damage = weapon.damage / (0.8 + target.defense)
        target.health -= actual_damage
        print(f"{attacker.name} hit {target.name} for {actual_damage:.1f} dmg!")

        # insta-kill / decapitation
        if random.random() < getattr(weapon, "insta_kill_chance", 0):
            target.health = 0
            print(f"{attacker.name} decapitated {target.name} instantly!")

    # --- DEFAULT ---
    else:
        actual_damage = getattr(weapon, "damage", 5) / (1 + target.defense)
        target.health -= actual_damage
        print(f"{attacker.name} bonked {target.name} with {weapon.name} for {actual_damage:.1f} dmg! :P")

    # --- HEALTH CHECK ---
    if target.health < 0:
        target.health = 0
    print(health_bar(target))
    if target.health <= 0:
        print(f"{target.name} is down!")
