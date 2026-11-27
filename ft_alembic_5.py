from alchemy import elements


def air() -> str:
    return elements.create_air()


if __name__ == "__main__":
    print("=== Alembic 5 ===")
    print("Accessing the alchemy module using "
          "'from alchemy import ...' \n"
          "Testing create_air: " + air())
