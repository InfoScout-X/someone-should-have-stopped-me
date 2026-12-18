"""Self-Incriminating Bug Lines: The Long Comedy Jam

Gate: /output/entry.txt, UTF-8, 1-200 characters.
Revised: typed DELETE too — three chances to stop, none taken.
"""

import os

ENTRY = "Bug: app deleted everything after I clicked 'Delete everything,' typed DELETE, and confirmed twice — surely someone should have stopped me."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — a bug report that convicts its reporter.
# The subject line format matters: it starts as a genuine
# ticket, then every clause adds evidence against the person
# filing it. Clicking delete is an accident; confirming twice
# is a decision. The comedy is the reporter's refusal to see
# it that way — the ticket still asks the software to answer
# for what the human clearly did. Readable in one breath,
# funny without any technical knowledge, and unmistakably
# self-incriminating from the second clause onward.
