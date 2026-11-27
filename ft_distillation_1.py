import alchemy


def healing() -> str:
    return alchemy.heal()


def strength() -> str:
    return alchemy.potions.strength_potion()


if __name__ == "__main__":
    print("=== Distillation 1 ===")
    print("Using: 'import alchemy' structure to access potions\n"
          f"Testing strength_potion: {strength()}\n"
          f"Testing heal alias: " + healing())
