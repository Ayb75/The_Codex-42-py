def validate_ingredients(ingredients: str):
    from .light_spellbook import light_spell_allowed_ingredients
    valid = light_spell_allowed_ingredients()
    for i in valid:
        if i == ingredients.lower():
            return f"{ingredients} is VALID"
    return f"{ingredients} is INVALID"
