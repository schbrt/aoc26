from importlib.simple import TraversableReader
from typing import assert_never
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: int
    y: int

@dataclass(frozen=True)
class Between:
    a: str
    b: str

@dataclass(frozen=True)
class At:
    point: Point

@dataclass(frozen=True)
class Offset:
    dx: int
    dy: int
    origin: str

Instruction = At | Between | Offset

def parse_input() -> dict[str, Instruction]:
    output = {}
    with open("day7input.txt", 'r') as f:
        lines = f.read().splitlines()
    for line in lines:
        split = line.split(" is ")
        key = split[0]
        value = parse_instruction(split[1])
        output[key] = value
    return output

def parse_instruction(inst: str):
    if inst.startswith("between"):
        suffix = inst.split("between")[-1].strip()
        parts = suffix.split(" and ")
        return Between(parts[0], parts[1])
    elif inst.startswith("at"):
        coords = inst.split(" ")[1].strip().split(",")
        x, y = int(coords[0]), int(coords[1])
        return At(Point(x, y))
    else:
        parts = inst.split(" from ")
        coords = parts[0].split(",")
        return Offset(int(coords[0]), int(coords[1]), parts[1])

def traverse(name: str, instructions: dict[str, Instruction], resolved: dict[str, Point]) -> Point:
    if name in resolved:
        return resolved[name]
    inst = instructions[name]
    match inst:
        case At():
            resolved[name] = inst.point
            return inst.point
        case Between(a, b):
            p1 = traverse(a, instructions, resolved)
            p2 = traverse(b, instructions, resolved)
            x = (p1.x + p2.x)//2
            y = (p1.y + p2.y)//2
            resolved[name] = Point(x, y)
            return Point(x, y)
        case Offset(dx, dy, origin):
            p = traverse(origin, instructions, resolved)
            x = p.x + dx
            y = p.y + dy
            resolved[name] = Point(x, y)
            return Point(x, y)
        case _:
            assert_never(inst)


if __name__ == '__main__':
    instructions = parse_input()
    res = traverse('SHOVEL', instructions, {})
    print(res)
