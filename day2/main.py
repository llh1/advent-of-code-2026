from functools import reduce

def load_input():
    with open("input.txt") as f:
        return f.read()


def part1(input):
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


def part2(input):
    waypoints_count = { "r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0 }
    for char in input:
        waypoints_count[char] += 1

    rearranged = reduce(
        lambda acc, wp: acc + wp*waypoints_count[wp],
        waypoints_count.keys(),
        ""
    )

    part1(rearranged)


def main():
    input = load_input()
    part1(input)
    part2(input)

if __name__ == "__main__":
    main()
