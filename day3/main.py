from functools import reduce

def load_input():
    with open("input.txt") as f:
        return f.read().split("\n")


def find_squares(input, i, j):
    total = 0
    for n in range(1, min(len(input) - i, len(input[0]) - j)):
        if (input[i][j+n] == '#' and input[i+n][j] == '#' and input[i+n][j+n] == '#'):
            total += 1
    return total

def main():
    input = load_input()
    row_count = len(input)
    column_count = len(input[0])
    squares_number = 0
    for i in range(row_count):
        for j in range(column_count):
            if input[i][j] == '#':
                squares_number += find_squares(input, i, j)

    print(squares_number)
    
if __name__ == "__main__":
    main()
