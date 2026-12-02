with open("02.txt") as f:
    p1 = f.read().strip()

class Solution:
    def __init__(self):
        self.s = "oygbvr"

    def f(self, px):
        d = 0
        for c in px:
            i = self.s.index(c) + 1
            d += i
            self.s = self.s[i:] + self.s[:i]
        return d

order = {c:i for i,c in enumerate(Solution().s)}
p2 = ''.join(sorted(p1, key=lambda c: order.get(c, ord(c)), reverse=True))
print('part 1:', Solution().f(p1))
print('part 2:', Solution().f(p2))
