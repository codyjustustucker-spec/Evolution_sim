import heapq


def astar(grid, start, goal):
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g = {start: 0}

    w, h = grid.cols, grid.rows

    def neighbors(x, y):
        for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
            if 0 <= nx < w and 0 <= ny < h:
                cell = grid.grid[ny][nx]
                if not cell.blocked:
                    yield nx, ny

    def h_cost(a, b):
        return abs(a[0]-b[0]) + abs(a[1]-b[1])

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        for nb in neighbors(*current):
            new_cost = g[current] + 1
            if nb not in g or new_cost < g[nb]:
                g[nb] = new_cost
                f = new_cost + h_cost(nb, goal)
                heapq.heappush(open_set, (f, nb))
                came_from[nb] = current

    return None  # no path
