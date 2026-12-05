from functools import reduce

def load_input():
    with open("input.txt") as f:
        return "".join(f.read().split("\n"))

def can_print_barcode(barcode, instructions_number):
    seq = [None] * instructions_number
    for i in range(len(barcode)):
        if (barcode[i] == "?"):
            pass
        elif (seq[i%instructions_number]==None):
            seq[i%instructions_number] = barcode[i]
        elif (barcode[i] != seq[i%instructions_number]):
            return False
    return True

def get_shortest_sequence_instruction(barcode):
    for i in range(1, len(barcode)):
        if (can_print_barcode(barcode, i)):
            return i

    return len(barcode)

def part1(input):
    total = reduce(
        lambda acc, barcode: acc + get_shortest_sequence_instruction(barcode),
        input,
        0
    )
    print(total)

def part2(input):
    print(get_shortest_sequence_instruction(input))

def main():
    input = load_input()
    part1(input)
    part2(input)
    
if __name__ == "__main__":
    main()
