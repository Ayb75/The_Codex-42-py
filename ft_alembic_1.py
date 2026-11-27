from elements import create_water


def water() -> str:
    print("Using: 'from ... import ...' structure to access elements.py")
    return create_water()


if __name__ == "__main__":
    print("=== Alembic 1 ===")
    print("Testing create_water: " + water())
