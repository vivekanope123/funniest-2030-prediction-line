"""The funniest 2030 prediction in one line.

Gate: /output/entry.txt, UTF-8, 1 to 160 characters.
Judge: funniest and most plausible, wholesome for all ages.
Specific beats generic: one concrete scene a reader can picture
reading as a headline, believable enough to sting.
"""

import os

RUNNERS_UP = {
    "In 2030 my fridge will judge my 2 a.m. cheese, order a salad, and lose the argument to the delivery drone outside.": (4, 4),
    "By 2030, self-driving buses will apologize for every delay in three languages, and we will still blame the traffic.": (3, 5),
    "In 2030, office meetings will be run by AI, summarized by AI, and attended only by people pretending their camera is broken.": (4, 4),
}

# Winner over the runners-up: the most plausible scene, and the
# concrete misspelling lands the joke in the final three words.
WINNER = "By 2030, robot baristas will remember my exact order, my mood, and my payday — and still write Brian as Brain on the cup."


def main():
    assert 1 <= len(WINNER) <= 160, len(WINNER)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(WINNER + "\n")
    print(f"{len(WINNER)} characters")
    print(WINNER)


if __name__ == "__main__":
    main()
