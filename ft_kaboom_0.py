from alchemy.grimoire.light_spellbook import light_spell_record


def kab():
    print("Using grimoire module directly")
    print("Testing record light spell:" +
          light_spell_record("Fantasy", "earth, wind and fire"))


if __name__ == "__main__":
    print("=== Kaboom 0 ===")
    kab()
