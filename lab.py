"""
Lab 2 template
"""

from collections import deque

# def read_incidence_matrix(filename: str) -> list[list[int]]:
#     """
#     :param str filename: path to file
#     :returns list[list[int]]: the incidence matrix of a given graph
#     """
#     pass


# def read_adjacency_matrix(filename: str) -> list[list[int]]:
#     """
#     :param str filename: path to file
#     :returns list[list[int]]: the adjacency matrix of a given graph
#     """
#     pass


# def read_adjacency_dict(filename: str) -> dict[int, list[int]]:
#     """
#     :param str filename: path to file
#     :returns dict[int, list[int]]: the adjacency dict of a given graph
#     """
#     pass


# def iterative_adjacency_dict_dfs(graph: dict[int, list[int]], start: int) -> list[int]:
#     """
#     :param dict[int, list[int]] graph: the adjacency list of a given graph
#     :param int start: start vertex of search
#     :returns list[int]: the dfs traversal of the graph
#     >>> iterative_adjacency_dict_dfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
#     [0, 1, 2]
#     >>> iterative_adjacency_dict_dfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
#     [0, 1, 2, 3]
#     """
#     pass


# def iterative_adjacency_matrix_dfs(graph: list[list[int]], start: int) -> list[int]:
#     """
#     :param list[list[int]] graph: the adjacency matrix of a given graph
#     :param int start: start vertex of search
#     :returns list[int]: the dfs traversal of the graph
#     >>> iterative_adjacency_matrix_dfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
#     [0, 1, 2]
#     >>> iterative_adjacency_matrix_dfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
#     [0, 1, 2, 3]
#     """
#     pass


# def recursive_adjacency_dict_dfs(graph: dict[int, list[int]], start: int) -> list[int]:
#     """
#     :param dict[int, list[int]] graph: the adjacency list of a given graph
#     :param int start: start vertex of search
#     :returns list[int]: the dfs traversal of the graph
#     >>> recursive_adjacency_dict_dfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
#     [0, 1, 2]
#     >>> recursive_adjacency_dict_dfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
#     [0, 1, 2, 3]
#     """
#     pass


# def recursive_adjacency_matrix_dfs(graph: list[list[int]], start: int) -> list[int]:
#     """
#     :param list[list[int]] graph: the adjacency matrix of a given graph
#     :param int start: start vertex of search
#     :returns list[int]: the dfs traversal of the graph
#     >>> recursive_adjacency_matrix_dfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
#     [0, 1, 2]
#     >>> recursive_adjacency_matrix_dfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
#     [0, 1, 2, 3]
#     """
#     pass


# def iterative_adjacency_dict_bfs(graph: dict[int, list[int]], start: int) -> list[int]:
#     """
#     :param dict[int, list[int]] graph: the adjacency list of a given graph
#     :param int start: start vertex of search
#     :returns list[int]: the bfs traversal of the graph
#     >>> iterative_adjacency_dict_bfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
#     [0, 1, 2]
#     >>> iterative_adjacency_dict_bfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
#     [0, 1, 2, 3]
#     """
#     pass


# def iterative_adjacency_matrix_bfs(graph: list[list[int]], start: int) -> list[int]:
#     """
#     :param list[list[int]] graph: the adjacency matrix of a given graph
#     :param int start: start vertex of search
#     :returns list[int]: the bfs traversal of the graph
#     >>> iterative_adjacency_matrix_bfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
#     [0, 1, 2]
#     >>> iterative_adjacency_matrix_bfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
#     [0, 1, 2, 3]
#     """
#     pass


def adjacency_matrix_radius(graph: list[list[int]]) -> int:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph

    :returns int: the radius of the graph
    >>> adjacency_matrix_radius([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
    1
    >>> adjacency_matrix_radius([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 1, 0, 0]])
    1
    """

    eccentricitets = {}

    if not graph:
        return 0

    for i, line in enumerate(graph):
        vertix = line.pop(i)
        distance = {vertix:0}
        queue = deque([vertix])
        while queue:
            el = queue.popleft()
            for v in line:
                if v not in distance:
                    distance[v] = distance[el] + 1
                    queue.append(v)

        eccentricitets[vertix] = max(distance.values())

    radius = min(eccentricitets.values())

    return radius


def adjacency_dict_radius(graph: dict[int, list[int]]) -> int:
    """
    :param dict[int, list[int]] graph: the adjacency list of a given graph

    :returns int: the radius of the graph]
    >>> adjacency_dict_radius({0: [1, 2], 1: [0, 2], 2: [0, 1]})
    1
    >>> adjacency_dict_radius({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: [1]})
    1
    """
    eccentricitets = {}

    if not graph:
        return 0

    for vertix in graph:
        distance = {vertix:0}
        queue = deque([vertix])
        while queue:
            el = queue.popleft()
            for v in graph[el]:
                if v not in distance:
                    distance[v] = distance[el] + 1
                    queue.append(v)

        eccentricitets[vertix] = max(distance.values())

    radius = min(eccentricitets.values())

    return radius


def adjacency_matrix_cycle(graph: list[list[int]]) -> list[list]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph

    :returns list[list]: the list of cycles
    >>> adjacency_matrix_cycle([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
    [[0, 1, 2]]
    """

    if not graph:
        return []

    connectors = {}

    for i, line in enumerate(graph):
        for j, el in enumerate(line):
            if el == 1 and i != j:
                if not i in connectors:
                    connectors[i] = [j]
                else:
                    connectors[i].append(j)

    cycles = []

    def cycle_dfs(start:int, cycle:list, visited:set) -> None:
        for curr in connectors[start]:
            if curr == k:
                if len(cycle) >= 3 and cycle[-1] > cycle[1]:
                    cycles.append([vertex for vertex in cycle])
            elif curr > k and not curr in visited:
                visited.add(curr)
                cycle.append(curr)
                cycle_dfs(curr, cycle, visited)
                visited.remove(curr)
                cycle.pop()

    for k in connectors:
        visited = set()
        visited.add(k)
        cycle_dfs(k, [k], visited)

    return cycles


def adjacency_dict_cycle(graph: dict[int, list]) -> list[list]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph

    :returns list[list]: the list of cycles
    >>> adjacency_dict_cycle({0: [1, 2], 1: [0, 2], 2: [0, 1]})
    [[0, 1, 2]]
    """

    if not graph:
        return []

    cycles = []

    def cycle_dfs(start:int, cycle:list, visited:set) -> None:
        for curr in graph[start]:
            if curr == k:
                if len(cycle) >= 3 and cycle[-1] > cycle[1]:
                    cycles.append(cycle[:])
            elif curr > k and not curr in visited:
                visited.add(curr)
                cycle.append(curr)
                cycle_dfs(curr, cycle, visited)
                visited.remove(curr)
                cycle.pop()

    for k in graph:
        visited = set()
        visited.add(k)
        cycle_dfs(k, [k], visited)

    return cycles



if __name__ == "__main__":
    import doctest
    doctest.testmod()
