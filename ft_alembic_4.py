import alchemy


def earth() -> None:
    print("Accessing the alchemy module using 'import alchemy'")
    alchemy.create_air()
    print("Now show that not all functions can be reached "
          "This will raise an exception!")
    print("Testing the hidden create_earth: ")
    alchemy.create_earth()


if __name__ == "__main__":
    print("=== Alembic 4 ===")
    earth()
