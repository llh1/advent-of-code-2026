from functools import reduce

def load_input():
    with open("input.txt") as f:
        return f.read().split("\n")

def find_3_most_common(ids):
    occurrences = {}

    for id in ids:
        if id in occurrences:
            occurrences[id] += 1
        else:
            occurrences[id] = 1

    top3 = dict(sorted(occurrences.items(), key=lambda kv: kv[1], reverse=False))
    top3Int = list(map(int, top3.keys()))
    return [top3Int[0], top3Int[1], top3Int[2]]


def main():
    input = load_input()
    most_common_ids = find_3_most_common(input)
    print(reduce(lambda acc, n: acc * n, most_common_ids, 1))

if __name__ == "__main__":
    main()
