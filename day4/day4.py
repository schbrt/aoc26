# o??v???y -> 5 oyvvv
# Shortest repeating substring. I would start by looking at the full string. Then step back and see if n-1
# satisfies the whole thing
from itertools import cycle, islice


def read_input(fname: str) -> list[str]:
    with open(fname) as f:
        lines = f.read().splitlines()
    return lines

def check_substring(string) -> bool:


def check_multiples(string, i) -> int | None:
    pos = 0
    while pos

def solve():
    lines = read_input("day4input.txt")
    for line in lines:
        print(check_all_subs(line))

if __name__ == '__main__':
    print(check_substring('aab', 'aabaab'))
    print(check_substring('rvbg','??bg?v??'))
    print(check_all_subs('??bg?v??'))
    print(check_all_subs('?b?????'))
