"""Midnight Pantry Rescue recipe card.

Writes the entry text to /output/entry.txt (UTF-8).
Entry length: 889 characters including the final newline;
hard limit 1000 characters.
"""

import os

ENTRY = """MIDNIGHT PANTRY RESCUE: CRISPY CHICKPEA PEANUT NOODLES
Serves 1 in 15 minutes. No shopping trip.

You need:
- 90 g spaghetti or instant noodles
- 120 g canned chickpeas (1/2 can, drained)
- 2 tbsp peanut butter, 1 tbsp soy sauce
- 1 tsp honey or sugar, 1 tsp vinegar
- 1 tbsp neutral oil, 1 tsp chili crisp
- 1/2 tsp garlic powder, pinch of salt

Method:
1. Boil noodles in salted water until just tender.
   Save 120 ml cooking water; drain.
2. Pat chickpeas dry. Fry in hot oil on medium-
   high 5-6 minutes until golden and crisp-edged.
   Salt lightly.
3. Whisk peanut butter, soy, honey, vinegar,
   garlic and chili crisp. Loosen with hot noodle
   water, 1 tbsp at a time (60-80 ml total), to a
   glossy, pourable sauce.
4. Toss noodles in sauce 30 seconds, top with
   chickpeas, eat at once.

Pro tip: dry chickpeas crisp, wet ones steam.
Pat them dry and do not crowd the pan.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
