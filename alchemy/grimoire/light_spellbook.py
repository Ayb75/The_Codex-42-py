from .light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    res = validate_ingredients(ingredients)
    if res.endswith("VALID"):
        return f"'{spell_name}' spell recorded: {res}"
    return f"'{spell_name}' spell rejected: {res}"
