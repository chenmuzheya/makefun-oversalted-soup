"""Write the oversalted-soup rescue entry to /output/entry.txt."""

import os

STEP_1 = "1. Ladle out 2 cups of the salty broth and set aside."
STEP_2 = (
    "2. Add 2 cups unsalted water or stock, 1 peeled potato in chunks, "
    "and 1 cup chopped unsalted vegetables; simmer 12 minutes."
)
STEP_3 = (
    "3. Remove the potato, taste, then stir back reserved broth "
    "1/4 cup at a time until balanced."
)
STEP_4 = (
    "4. Finish with 1 teaspoon lemon juice and a knob of butter; "
    "serve with unsalted bread."
)
WHY_IT_WORKS = (
    "Why it works: dilution lowers the salt in every spoonful, "
    "extra vegetables give it somewhere to go, and acid and fat "
    "make the remaining salt taste intentional."
)

ENTRY = " ".join([STEP_1, STEP_2, STEP_3, STEP_4, WHY_IT_WORKS])

# Guard: the contest caps entries at 120 words.
assert len(ENTRY.split()) <= 120, f"entry too long: {len(ENTRY.split())} words"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
