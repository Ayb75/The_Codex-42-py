import alchemy.transmutation


def ltg() -> str:
    return alchemy.transmutation.lead_to_gold()


if __name__ == "__main__":
    print("=== Transmutation 1 ===")
    print("Import transmutation module directly")
    print(f"Testing lead to gold: {ltg()}")
