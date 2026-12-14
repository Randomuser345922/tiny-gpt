with open("input.txt", "r", encoding="utf-8") as f:
    text = f.read()

print (len(text))
print(text[0:200])
chars = set(text)
print("".join(sorted(chars)))
vocab_size = len(chars)
print(vocab_size)

stoi = {}
for i,ch in enumerate(sorted(chars)):
    stoi[ch] = i
print (stoi)

itos = {}
for i,ch in enumerate(sorted(chars)):
    itos[i] = ch
print (itos)

print (stoi["h"])
print (stoi["i"])
print(itos[stoi["h"]])

def encode (s):
    list = []
    for ch in s:
        list.append(stoi[ch])
    return list

def decode(ids):
    list = []
    for i in ids:
        list.append(itos[i])
    return ("".join(list))    

print(encode("hii there"))
print(decode(encode("hii there")))