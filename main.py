"""Name the Final Boss entry: writes the boss name to /output/entry.txt."""

import os

NAME_PREFIX = "The"
NAME_CORE = "Last"
NAME_SUFFIX = "Bell"

BOSS_NAME = " ".join([NAME_PREFIX, NAME_CORE, NAME_SUFFIX])


def validate_name(name):
    """Gate mirror: the entry must be 1-60 UTF-8 chars, one line, not blank."""
    assert isinstance(name, str), "boss name must be text"
    assert name.strip(), "boss name must not be blank"
    assert "\n" not in name and "\r" not in name, "boss name must be a single line"
    assert 1 <= len(name) <= 60, "boss name must be 1-60 characters"
    return name


def main():
    validate_name(BOSS_NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
