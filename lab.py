"""
Lab 2 template
"""

from collections import deque

def read_dot(path: str) -> tuple[int, list, bool]:
    """
    :param str filename: path to file
    :returns tuple[int, list, bool]: graph in a tuple
    """
    f = open(path)
    text = f.read()
    f.close()

    orient = "digraph" in text  # digraph = орієнтований
    rebra = []
    mx = -1  # макс номер вершини

    for line in text.split("\n"):
        line = line.strip()
        if "{" in line or "}" in line:
            continue
        line = line.replace(";", "").strip()
        if line == "":
            continue

        if "->" in line:
            p = line.split("->")
        elif "--" in line:
            p = line.split("--")
        else:
            p = [line]

        for x in p:
            x = x.strip()
            if x.isdigit() and int(x) > mx:
                mx = int(x)

        if len(p) == 2:
            rebra.append((int(p[0]), int(p[1])))

    return mx + 1, rebra, orient


def read_incidence_matrix(filename: str) -> list[list[int]]:
    """
    :param str filename: path to file
    :returns list[list[int]]: the incidence matrix of a given graph
    """
    n, rebra, orient = read_dot(filename)
    
    if not orient:
        r2 = []
        for a, b in rebra:
            if (a, b) not in r2 and (b, a) not in r2:
                r2.append((a, b))
        rebra = r2

    m = []
    for _ in range(n):
        m.append([0] * len(rebra))

    for k in range(len(rebra)):
        a, b = rebra[k]
        if a == b:
            m[a][k] = 2  # петля
        elif orient:
            m[a][k] = -1
            m[b][k] = 1
        else:
            m[a][k] = 1
            m[b][k] = 1
    return m


def read_adjacency_matrix(filename: str) -> list[list[int]]:
    """
    :param str filename: path to file
    :returns list[list[int]]: the adjacency matrix of a given graph
    """
    n, rebra, orient = read_dot(filename)
    m = []
    for _ in range(n):
        m.append([0] * n)

    for a, b in rebra:
        m[a][b] = 1
        if not orient:
            m[b][a] = 1
    return m


def read_adjacency_dict(filename: str) -> dict[int, list[int]]:
    """
    :param str filename: path to file
    :returns dict[int, list[int]]: the adjacency dict of a given graph
    """
    n, rebra, orient = read_dot(filename)
    d = {}
    for i in range(n):
        d[i] = []

    for a, b in rebra:
        if b not in d[a]:
            d[a].append(b)
        if not orient and a not in d[b]:
            d[b].append(a)

    for i in d:
        d[i].sort()
    return d


def iterative_adjacency_dict_dfs(graph: dict[int, list[int]], start: int=0) -> list[int]:
    """
    :param dict[int, list[int]] graph: the adjacency list of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> iterative_adjacency_dict_dfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
    [0, 1, 2]
    >>> iterative_adjacency_dict_dfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
    [0, 1, 2, 3]
    """
    vis = set()
    res = []
    q = deque([start])

    while q:
        v = q.pop()
        if v in vis:
            continue
        vis.add(v)
        res.append(v)
        for u in reversed(graph[v]):
            if u not in vis:
                q.append(u)
    return res


def iterative_adjacency_matrix_dfs(graph: list[list[int]], start: int=0) -> list[int]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> iterative_adjacency_matrix_dfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
    [0, 1, 2]
    >>> iterative_adjacency_matrix_dfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
    [0, 1, 2, 3]
    """

    vis = [False] * len(graph)
    res = []
    st = [start]

    while len(st) > 0:
        v = st.pop()
        if vis[v]:
            continue
        vis[v] = True
        res.append(v)
        # з кінця, щоб першим вийшов найменший сусід
        for u in range(len(graph) - 1, -1, -1):
            if graph[v][u] == 1 and not vis[u]:
                st.append(u)

    return res


def recursive_adjacency_dict_dfs(graph: dict[int, list[int]], start: int=0) -> list[int]:
    """
    :param dict[int, list[int]] graph: the adjacency list of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> recursive_adjacency_dict_dfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
    [0, 1, 2]
    >>> recursive_adjacency_dict_dfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
    [0, 1, 2, 3]
    """

    vis = []
    res = []

    def go(v):
        vis.append(v)
        res.append(v)
        for u in graph[v]:
            if u not in vis:
                go(u)

    go(start)
    return res



def recursive_adjacency_matrix_dfs(graph: list[list[int]], start: int=0) -> list[int]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the dfs traversal of the graph
    >>> recursive_adjacency_matrix_dfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
    [0, 1, 2]
    >>> recursive_adjacency_matrix_dfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
    [0, 1, 2, 3]
    """

    vis = [False] * len(graph)
    res = []

    def go(v):
        vis[v] = True
        res.append(v)
        for u in range(len(graph)):
            if graph[v][u] == 1 and not vis[u]:
                go(u)

    go(start)
    return res



def iterative_adjacency_dict_bfs(graph: dict[int, list[int]], start: int=0) -> list[int]:
    """
    :param dict[int, list[int]] graph: the adjacency list of a given graph
    :param int start: start vertex of search
    :returns list[int]: the bfs traversal of the graph
    >>> iterative_adjacency_dict_bfs({0: [1, 2], 1: [0, 2], 2: [0, 1]}, 0)
    [0, 1, 2]
    >>> iterative_adjacency_dict_bfs({0: [1, 2], 1: [0, 2, 3], 2: [0, 1], 3: []}, 0)
    [0, 1, 2, 3]
    """
    vis = [start]
    res = []
    q = [start]

    while len(q) > 0:
        v = q.pop(0)
        res.append(v)
        for u in graph[v]:
            if u not in vis:
                vis.append(u)
                q.append(u)
    return res


def iterative_adjacency_matrix_bfs(graph: list[list[int]], start: int=0) -> list[int]:
    """
    :param list[list[int]] graph: the adjacency matrix of a given graph
    :param int start: start vertex of search
    :returns list[int]: the bfs traversal of the graph
    >>> iterative_adjacency_matrix_bfs([[0, 1, 1], [1, 0, 1], [1, 1, 0]], 0)
    [0, 1, 2]
    >>> iterative_adjacency_matrix_bfs([[0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 0], [0, 0, 0, 0]], 0)
    [0, 1, 2, 3]
    """

    vis = [False] * len(graph)
    vis[start] = True
    res = []
    q = [start]

    while len(q) > 0:
        v = q.pop(0)
        res.append(v)
        for u in range(len(graph)):
            if graph[v][u] == 1 and not vis[u]:
                vis[u] = True
                q.append(u)
    return res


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

    for i in range(len(graph)):
        vertix = i
        distance = {vertix:0}
        queue = deque([vertix])
        while queue:
            el = queue.popleft()
            for v in range(len(graph)):
                if graph[el][v] == 1 and v not in distance:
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
