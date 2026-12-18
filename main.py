import os
os.makedirs("/output", exist_ok=True)
line = "Grandma, a cloud engineer rents invisible shelves in someone else's warehouse, then gets blamed when the shelves hum at 3 a.m."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
