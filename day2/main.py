from functools import reduce

def load_input():
    with open("input.txt") as f:
        return f.read()

def main():
    input = load_input()
    waypoints = "roygbv"
    waypoints_jumps = [
        [6, 1, 2, 3, 4, 5],
        [5, 6, 1, 2, 3, 4],
        [4, 5, 6, 1, 2, 3],
        [3, 4, 5, 6, 1, 2],
        [2, 3, 4, 5, 6, 1],
        [1, 2, 3, 4, 5, 6]         
    ]

    distance = 0
    current = "r"
    for char in input:
        distance += waypoints_jumps[waypoints.index(current)][waypoints.index(char)]
        current = char

    print(distance)

if __name__ == "__main__":
    main()
