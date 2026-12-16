from collections.abc import Callable


def read_lines(fname: str) -> list[str]: #, func: Callable | None = None):
    with open(fname, 'r') as f:
        lines = f.read().splitlines()

    return lines

def read_grid(fname: str) -> list[list[str]]:
    lines = read_lines(fname)
    return [list(line) for line in lines]
