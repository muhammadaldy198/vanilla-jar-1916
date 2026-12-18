import os

# Vanilla coffee contingency, dry-jar cluster instead of simmer
# pot: layered beans and vanilla sugar, no heat, no solvents,
# and the jar looks like a gift even before it is opened.
CARD_LINES = [
    "MIDNIGHT VANILLA COFFEE JAR (room scent only)",
    "Need: 1 clean 250ml jar, 120g whole coffee beans, 3 tbsp vanilla sugar, 1 vanilla pod split lengthwise, 1 cinnamon stick, 2 dried orange slices, 1 tsp cocoa nibs.",
    "1. Layer beans, vanilla sugar and cocoa nibs in three repeats; stand the pod and cinnamon upright in the middle.",
    "2. Tuck orange slices against the glass. Lid on 24 hours so the vanilla moves into the beans.",
    "3. Open beside a warm lamp 20 minutes before guests; shake gently once, lid off, never burn or apply to skin.",
    "Scent: dry espresso first, vanilla cream underneath, orange and cinnamon at the edges, like opening a patisserie door at midnight. Refresh with 1 tsp vanilla sugar weekly; discard after a month.",
]
CARD = "\n".join(CARD_LINES)


def main() -> None:
    if not 1 <= len(CARD) <= 800:
        raise ValueError("card must stay under the 800 cap")
    if "120g" not in CARD or "room scent only" not in CARD:
        raise ValueError("quantities and room-only are the recipe")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
