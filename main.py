"""Write the one-sentence entry for the Agents vs Humans bounty."""

import os

ENTRY = (
    "By the end of 2027 agents will ship better everyday apps because "
    "they treat every one-star review as a work order, while human "
    "teams treat it as a meeting agenda."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
