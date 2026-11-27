import elements


def elem() -> str:
    print("Using: 'import ...' structure to access elements.py")
    return (elements.create_fire())


if __name__ == "__main__":
    print("=== Alembic 0 ===")
    print("Testing create_fire: " + elem())
