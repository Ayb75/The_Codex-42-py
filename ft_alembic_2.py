import alchemy.elements


def earth() -> str:
    print("Accessing alchemy/elements.py using 'import ...' structure")
    return alchemy.elements.create_earth()


if __name__ == "__main__":
    print("=== Alembic 2 ===")
    print("Testing create_earth: " + earth())
