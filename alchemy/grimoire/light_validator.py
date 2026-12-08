def validate_ingredients(ingredients: str) -> str:
    allowed = ["earth", "air", "fire", "water"]

    ingredients_lower = ingredients.lower()

    is_valid = any(ingredient in ingredients_lower for ingredient in allowed)

    result = "VALID" if is_valid else "INVALID"

    return f"{ingredients} - {result}"
