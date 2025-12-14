
# Represents one tile in the grid.
class Cell:
    # limits attributes for memory + speed
    __slots__ = ("humidity", "altitude", "blocked")

    def __init__(self, humidity=0, altitude=0, blocked=False):
        # How wet the tile is
        self.humidity = humidity
        # Height of the terrain tile
        self.altitude = altitude
        # If true, animals cannot walk here
        self.blocked = blocked


# Handles storage, access, and neighbor lookup.
class WorldGrid:
    def __init__(self, width, height):
        # Grid dimensions in cells
        self.width = width
        self.height = height

        # Create a 2D array: grid[x][y]
        # Each entry is a new Cell object with default values
        self.cells = [
            [Cell() for i in range(height)]  # each column's rows
            for i in range(width)            # all columns
        ]

    # Returns True if (x, y) is inside the grid
    def in_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    # Safe retrieval of a cell at (x, y)
    # Returns None if the coordinates are invalid
    def get(self, x, y):
        if not self.in_bounds(x, y):
            return None
        return self.cells[x][y]

    # Sets the cell object at (x, y) if in range
    def set(self, x, y, cell):
        if self.in_bounds(x, y):
            self.cells[x][y] = cell

    # Returns the valid 4-direction neighbors of (x, y)
    # Used for pathfinding, terrain spreading, etc.
    def neighbors(self, x, y):
        out = []
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # right, left, down, up
            nx, ny = x + dx, y + dy
            if self.in_bounds(nx, ny):
                out.append(self.cells[nx][ny])
        return out

        # convert world-space pixels → grid indices
    def world_to_grid(self, px, py, cell_size):
        gx = int(px // cell_size)
        gy = int(py // cell_size)
        return gx, gy

    # convert grid indices → world-space pixel center
    def grid_to_world(self, gx, gy, cell_size):
        px = gx * cell_size + cell_size / 2
        py = gy * cell_size + cell_size / 2
        return px, py
