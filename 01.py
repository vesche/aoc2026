import math

with open("01.txt") as f:
    data = list(map(int, f.read().splitlines()))

counts = sorted({(n, data.count(n)) for n in set(data)}, key=lambda x: x[1])
print('part 1:', math.prod(n[0] for n in counts[-3:]))
print('part 2:', math.prod(n[0] for n in counts[:3]))
