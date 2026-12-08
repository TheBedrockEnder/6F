seed = "nhvfdcbj"
start = 1241
length = 16

i = 0
while len(seed) < start - 1 + length:
    seed += seed[i : 2 * i + 1][::-1]
    i += 1

print(seed[start - 1 : start - 1 + length])
