line = "hey. it's me, your mug. empty since 11, it's 3pm, you're running on spite. refill me or i'm telling the water bottle you're seeing other drinks."

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
except OSError:
    pass

print(line)
