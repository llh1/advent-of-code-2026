import re
import math
from functools import reduce

def load_input():
    with open("input.txt") as f:
        return list(map(lambda op: op[1:len(op)-1], f.read().split(" ")))

def operate(display, op):
    if (m := re.search(r"^(\d+)$", op)):
        return int(m.group(1) if display == 0 else str(display)+m.group(1))
    elif (m := re.search(r"^\*(\d+)$", op)):
        return display*int(m.group(1))
    elif (m := re.search(r"^/(\d+)$", op)):
        return int(display/math.floor(int(m.group(1))))
    elif (m := re.search(r"^(\d+)->(\d+)$", op)):
        return int(str(display).replace(m.group(1), m.group(2)))
    elif (op == "oct"):
        return int(str(oct(display)[2:]))
    elif (op == "bksp"):
        res = str(display)[:-1]
        return 0 if res == "" else int(res)
    else:
        raise NotImplementedError("Unknown op")

def start_microwave(ops, display):
    return reduce(lambda acc, op: operate(acc, op), ops, display)

def main():
    input = load_input()
    numbers = set()

    for op0 in input:
        numbers.add(start_microwave([op0], 0))
        for op1 in input:
            numbers.add(start_microwave([op0, op1], 0))
            for op2 in input:
                numbers.add(start_microwave([op0, op1, op2], 0))

    print(reduce(lambda acc, n: acc+n, numbers, 0))

if __name__ == "__main__":
    main()
