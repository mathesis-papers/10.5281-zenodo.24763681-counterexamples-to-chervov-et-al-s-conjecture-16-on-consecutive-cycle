"""Check the ten-vertex four-cycle graph and the five-cycle floor values."""

from collections import deque
from itertools import combinations


def word(zeros, size):
    return ''.join('0' if position in zeros else '1' for position in range(size))


def neighbors(vertex):
    for start in range(len(vertex) - 3):
        stop = start + 4
        block = vertex[start:stop]
        for shift in (block[1:] + block[:1], block[-1:] + block[:-1]):
            yield vertex[:start] + shift + vertex[stop:]


def distances(root, adjacency):
    distance = {root: 0}
    queue = deque([root])
    while queue:
        vertex = queue.popleft()
        for neighbor in adjacency[vertex]:
            if neighbor not in distance:
                distance[neighbor] = distance[vertex] + 1
                queue.append(neighbor)
    return distance


def formula_five(zeros, size):
    return (zeros * size + 2) // 4 - 2 * (zeros**2 // 8) - int(zeros % 4 == size % 4 == 2)


def graph(zeros, size):
    vertices = sorted(word(positions, size) for positions in combinations(range(size), zeros))
    adjacency = {vertex: set(neighbors(vertex)) - {vertex} for vertex in vertices}
    assert all(vertex in adjacency[neighbor] for vertex in vertices for neighbor in adjacency[vertex])
    return vertices, adjacency


def check_four(zeros, size, eccentricity, diameter, witness=None):
    vertices, adjacency = graph(zeros, size)
    sorted_word = vertices[0]
    maximum = 0
    for vertex in vertices:
        row = distances(vertex, adjacency)
        assert len(row) == len(vertices)
        maximum = max(maximum, max(row.values()))
        if vertex == sorted_word:
            assert max(row.values()) == eccentricity
            if witness is not None:
                assert row[witness] == eccentricity
    assert maximum == diameter
    return len(vertices)**2


def main():
    vertices, adjacency = graph(2, 5)
    matrix = {vertex: distances(vertex, adjacency) for vertex in vertices}
    assert all(len(row) == 10 for row in matrix.values())
    assert matrix['00111']['11010'] == 3
    assert max(matrix['00111'].values()) == 3
    assert max(max(row.values()) for row in matrix.values()) == 3
    for vertex in vertices:
        far = [target for target in vertices if matrix[vertex][target] > 2]
        print(f"{vertex} : {', '.join(sorted(adjacency[vertex]))} : {', '.join(far)}")
    print('G_4(2,5): d(00111,11010) = central eccentricity = diameter = 3.')
    checked_pairs = 0
    for size in range(5, 30, 3):
        expected = (2 * size - 1) // 3
        witness = word((size - 3, size - 1), size)
        checked_pairs += check_four(2, size, expected, expected, witness)
    print(f'G_4(2,N): central eccentricity = diameter = (2N-1)/3; {checked_pairs} ordered pairs for N = 5, 8, ..., 29.')
    for size, eccentricity, diameter in ((6, 4, 4), (9, 6, 7)):
        checked_pairs = check_four(3, size, eccentricity, diameter)
        print(f'G_4(3,{size}): central eccentricity = {eccentricity}, diameter = {diameter}; {checked_pairs} ordered pairs.')
    for parameter in range(1, 101):
        size = 8 * parameter + 3
        expected = 4 * parameter**2 + 3 * parameter + 1
        assert formula_five(4 * parameter + 1, size) == expected
        assert formula_five(4 * parameter + 2, size) == expected + 1
    print('Five-cycle floor values: both identities checked for 1 <= t <= 100.')
    differences = ((0, 0, 0, 0), (0, 0, 1, -1), (0, 0, 0, 0), (0, -1, 1, 0))
    checked = 0
    for size in range(6, 258):
        discordant = 0
        for zeros in range(size + 1):
            delta = formula_five(zeros, size) - formula_five(size - zeros, size)
            assert delta == differences[size % 4][zeros % 4]
            discordant += int(delta != 0 and 2 * zeros < size)
            checked += 1
        assert discordant == ((size + 1) // 4 if size % 2 else 0)
    print(f'Five-cycle residue differences and pair counts: {checked} weights checked for 6 <= N <= 257.')


if __name__ == '__main__':
    main()
