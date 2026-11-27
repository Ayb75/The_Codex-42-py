def validate_ingredients(ingredients: str):
    from .dark_spellbook import dark_spell_allowed_ingredients
    valid = dark_spell_allowed_ingredients()
    for i in valid:
        if i == ingredients.lower():
            return f"{ingredients} is VALID"
    return f"{ingredients} is INVALID"
