with open("notes1.txt", "r") as f:
    text = f.read()

lines = text.splitlines()
words = text.split()

print("Lines:", len(lines))
print("Words:", len(words))