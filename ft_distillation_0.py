from alchemy import potions


def healing() -> str:
    return potions.healing_potion()


def strength() -> str:
    return potions.strength_potion()


if __name__ == "__main__":
    print("=== Distillation 0 ===")
    print("Direct access to alchemy/potions.py\n"
          f"Testing strength_potion: {strength()}\n"
          f"Testing healing_potion: " + healing())
