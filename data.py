with open("input.txt", "r", encoding="utf-8") as f:
    text = f.read()

print (len(text))
print(text[0:200])
chars = set(text)
print("".join(sorted(chars)))
vocab_size = len(chars)
print(len(chars))
