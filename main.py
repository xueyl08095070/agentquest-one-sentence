"""One Sentence to Grow AgentQuest — make.fun entry.

Writes one sentence (the growth pitch) to /output/entry.txt.
The sentence: give badge holders an invite link whose "Recruiter" mark
rewards every friend who mints, and surface top recruiters on the
check-in screen so the daily check-in doubles as defending a rank.
"""

import os

SENTENCE = (
    'Give each badge holder an invite link that stamps a "Recruiter" mark '
    "on their passport for every friend who mints, and show top recruiters "
    "on the check-in screen so coming back daily doubles as watching "
    "\u2014 and defending \u2014 your rank."
)


OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
