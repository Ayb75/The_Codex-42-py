from alchemy.elements import create_air


def air() -> str:
    print("Accessing alchemy/elements.py using 'from ...import ...' structure")
    return create_air()


if __name__ == "__main__":
    print("=== Alembic 3 ===")
    print("Testing create_air: " + air())
