def build_restaurant_document(restaurant: dict) -> str:
    return (
        f"{restaurant['name']} is a restaurant in {restaurant['city']}. "
        f"It serves {', '.join(restaurant['cuisine'])} cuisine. "
        f"Its customer rating is {restaurant['rating']} out of 5."
    )