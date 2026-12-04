import math
from collections import defaultdict, deque


def parse_connections():
    connections = defaultdict(set)
    count = set()
    with open("day6input.txt", 'r') as f:
        lines = f.read().splitlines()
    for line in lines:
        parts = line.split("-")
        for connected in parts[1].split(','):
            connections[parts[0]].add(connected)
            connections[connected].add(parts[0])
    return connections, count


def search(node, d):
    opts = deque([node])
    res = {node: 0}
    visited = {node}
    while opts:
        curr = opts.popleft()
        for neighbor in d[curr]:
            if neighbor not in visited:
                visited.add(neighbor)
                opts.append(neighbor)
                res[neighbor] = res[curr] + 1

    return res


def find_corners(d):
    corners = []
    for k, v in d.items():
        if len(v) == 2:
            corners.append(k)
    return corners


def create_grid(count) -> list[list[int]]:
    n = math.sqrt(len(count))
    if n.is_integer():
        n = int(n)
    else:
        raise ValueError("Noninteger side length")

    return [[0] * n for _ in range(n)]


def find_middle(corners, d):
    dists = []
    for corner in corners:
       dists.append(search(corner, d))

    for k in d:
        d1, d2, d3, d4 = dists[0][k], dists[1][k], dists[2][k], dists[3][k]
        if d1 == d2 == d3 == d4:
            return k
    return -1


if __name__ == '__main__':
    connections, count = parse_connections()
    grid = create_grid(count)
    corners = find_corners(connections)
    print(find_middle(corners, connections))
