import elements
import alchemy.elements


def healing_potion() -> str:
    from alchemy.elements import create_air
    air = create_air()
    potion1: str = f"Healing potion brewed with '[{air}]'"
    potion2: str = f" and '[{alchemy.elements.create_earth()}]'"
    return f"{potion1} {potion2}"


def strength_potion() -> str:
    strength1: str = f"Strength potion brewed with'[{elements.create_fire()}]'"
    strength2: str = f"and '[{elements.create_water()}]"

    return f"{strength1} {strength2}"
