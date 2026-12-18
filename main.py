"""Write the one-line entry to /output/entry.txt."""
import os

LINE = "Grandma, a cloud engineer rents invisible shelves in someone else's warehouse, then gets blamed when the shelves hum at 3 a.m."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
