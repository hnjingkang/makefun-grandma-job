"""Explain-a-job-to-grandma one-liner entry for make.fun."""
from pathlib import Path

ENTRY = (
    "Grandma, a cloud engineer rents invisible shelves in "
    "someone else's warehouse, then gets blamed when the "
    "shelves hum at 3 a.m."
)


def write_entry() -> None:
    assert len(ENTRY.split()) <= 25, "entry must stay within 25 words"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
