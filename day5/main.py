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

def generate_instructions(ops):
    numbers = set()
    stack = [0]
    while(len(stack) > 0):
        display = stack.pop()
        for op in ops:
            res = operate(display, op)
            if (len(str(res)) <= 4 and res not in numbers):
                stack.append(res)
                numbers.add(res)
    
    return numbers
            
def main():
    input = load_input()
    numbers = generate_instructions(input)
    print(reduce(lambda acc, n: acc+n, numbers, 0))

if __name__ == "__main__":
    main()
