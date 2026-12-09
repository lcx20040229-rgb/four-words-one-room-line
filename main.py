"""Four Words, One Room: write one regretted line to /output/entry.txt.

The line is one sentence of context plus one sentence of direct speech:
a lie that collapses on itself the moment it leaves the speaker's mouth.
"""

import os

ENTRY = (
    "Grandma asked who broke her vase, everyone staring at me. "
    '"It was already\u2014 it was the dog. We don\'t have a dog."'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
