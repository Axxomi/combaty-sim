import asyncio
from .colors import RED, DARK_RED, GRAY, YELLOW, RESET
from .entities import health_bar


async def apply_effect(target, effect, damage, duration, interval=1.0):
    ticks = duration
    color_map = {
        "bleed": DARK_RED,
        "burn": RED,
        "fracture": GRAY,
        "stun": YELLOW,
        "cripple": GRAY,
    }
    c = color_map.get(effect, RESET)
    while ticks > 0 and target.health > 0:
        await asyncio.sleep(interval)
        target.health -= damage
        ticks -= 1
        if target.status_effects.get(effect):
            target.status_effects[effect][0][1] = ticks
        print(
            f"{c}{target.name} takes {damage:.1f} from {effect}! ({ticks} ticks left){RESET}"
        )
        print(health_bar(target))
        for e, instances in target.status_effects.items():
            totals = sum(dmg for dmg, t in instances)
            ec = color_map.get(e, RESET)
            print(
                f"{ec}{e}: {len(instances)} stack(s), total damage/tick: {totals:.1f}{RESET}"
            )
        print("--------------------")
        if target.health <= 0:
            target.health = 0
            print(f"{target.name} is down!")
            break
    print(f"{c}{effect} effect instance ended on {target.name}{RESET}")
    if target.status_effects.get(effect):
        target.status_effects[effect].pop(0)
        if not target.status_effects[effect]:
            del target.status_effects[effect]


def add_effect(target, effect, damage, duration):
    import asyncio

    target.status_effects[effect].append([damage, duration])
    asyncio.create_task(apply_effect(target, effect, damage, duration))
    print(
        f"{target.name} is now affected by {effect} for {duration} ticks! (stackable)"
    )
