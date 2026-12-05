with open("04.txt") as f:
    data = f.read().splitlines()

def wtf(data):
    return sum(next(p for p in range(max(len(set(s.replace('?', ''))), 1), len(s) + 1) if all(len({*s[r::p]} - {'?'}) < 2 for r in range(p))) for s in data)

print('part 1:', wtf(data))
print('part 2:', wtf([''.join(data)]))
