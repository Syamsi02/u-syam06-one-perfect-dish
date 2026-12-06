"""One Perfect Dish: Nasi Goreng Kampung.

Writes one concrete Indonesian recipe to /output/entry.txt.
Pure Python standard library only.
"""

import os

RECIPE = """NASI GORENG KAMPUNG
Serves 2 -- 15 minutes.

Ingredients: 400 g cold cooked rice (a day old); 2 eggs; 100 g chicken, diced; 3 shallots, sliced; 3 garlic cloves, minced; 2 red chillies, sliced; 1 tsp shrimp paste (terasi); 2 tbsp kecap manis; 1 tbsp soy sauce; 2 spring onions, chopped; cooking oil; salt.

Heat 2 tbsp oil in a wok over high heat until it shimmers. Fry the eggs, break into ribbons, set aside. In the same wok, fry shallots, garlic, chillies and terasi for 30 seconds until fragrant -- smoky, savoury, unmistakably Indonesian. Add the chicken; cook 3 minutes until no pink remains. Tip in the rice, kecap manis and soy sauce; toss hard for 3 minutes until every grain is glossy dark amber. Fold in the egg and spring onions, taste, add salt. Serve hot: rice crackling at the edges, sweet smoke and chilli heat in every bite."""

ENTRY_PATH = "/output/entry.txt"


def main():
    # Gate: the entry must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
