import alchemy
from elements import create_fire


def lead_to_gold() -> str:
    ltg: str = f"'[{alchemy.create_air()}]' and"
    ltg2: str = f" '[{alchemy.potions.strength_potion()}]' "
    ltg3: str = f"mixed with '[{create_fire()}]"
    return f"Recipe transmuting Lead to Gold: brew {ltg}{ltg2}{ltg3}"
