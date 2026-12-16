from aoc26 import utils


def parse_line(acc, line: str):
    def sub(acc, val):
        if val == 'acc':
            return acc
        else:
            return int(val)

    eq = line.split("=")[1].strip()
    eq, _, conditional = eq.partition(" if ")
    primary = eq.split(" ")
    fst, snd, op = sub(acc, primary[0]), sub(acc, primary[2]), primary[1]
    if conditional:
        conditional = conditional.split(" ")
        if ">" in conditional:
            if acc <= int(conditional[-1]):
                return acc
        if "<" in conditional:
            if acc >= int(conditional[-1]):
                return acc

    match op:
        case "-":
            return fst - acc
        case "+":
            return fst + snd


if __name__ == '__main__':
    lines = utils.read_lines('day11input.txt')
    #lines = utils.read_lines('inputtest.txt')
    acc = 2026
    for line in lines:
        acc = parse_line(acc, line)
        print(acc)

    print(acc)
