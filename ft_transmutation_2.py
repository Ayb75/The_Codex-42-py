import alchemy


def ltg() -> str:
    return alchemy.lead_to_gold()


if __name__ == "__main__":
    print("=== Transmutation 2 ===")
    print("Import alchemy module only")
    print(f"Testing lead to gold: {ltg()}")
