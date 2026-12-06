with open("05.txt") as f:
    data = [op.strip("[]") for op in f.read().split()]

def press(x, op):
    if op.isdigit():
        return op if x == "0" else x + op
    elif op.startswith("*"):
        return str(int(x) * int(op[1:]))
    elif op.startswith("/"):
        return str(int(x) // int(op[1:]))
    elif "->" in op:
        return x.replace(*op.split("->"))
    elif "oct" in op:
        return format(int(x), "o")
    elif "bksp" in op:
        return "0" if len(x) < 2 else x[:-1]

def solve(max_presses=None, max_digits=None):
    numbers, new = {"0"}, {"0"}
    presses = 0
    while new and presses != max_presses:
        new = {press(x, op) for x in new for op in data} - numbers
        if max_digits:
            new = {y for y in new if len(y) <= max_digits}
        numbers |= new
        presses += 1
    return sum(map(int, numbers))

print("part 1:", solve(max_presses=3))
print("part 2:", solve(max_digits=4))
