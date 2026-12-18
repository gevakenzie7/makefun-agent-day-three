import os

ENTRY = (
    "Day 3: still 90% done; I have spent two days supervising "
    "a subagent I hallucinated, and he also says five more minutes."
)

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert ENTRY.endswith("five more minutes."), "sting stays last"
assert ENTRY.startswith("Day 3: still 90% done;"), "literal status voice first"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
