import math
from collections import defaultdict


class SpatialGrid:
    def __init__(self, cell_size: float):
        self.cell_size = cell_size
        self.cells = defaultdict(list)  # (cx, cy) -> [objects]

    def _cell_coords(self, x: float, y: float):
        return int(x // self.cell_size), int(y // self.cell_size)

    def clear(self):
        self.cells.clear()

    def add(self, obj):
        cx, cy = self._cell_coords(obj.x, obj.y)
        self.cells[(cx, cy)].append(obj)

    def rebuild(self, objects):
        """Call once per frame after all movement."""
        self.clear()
        for obj in objects:
            self.add(obj)

    def resolve_collisions(self, world):

        # --- animal vs animal ---
        for a in world.animals:
            cell_x, cell_y = world.animal_grid._cell_coords(a.x, a.y)

            for gx in range(cell_x - 1, cell_x + 2):
                for gy in range(cell_y - 1, cell_y + 2):
                    for b in world.animal_grid.cells.get((gx, gy), []):
                        if b is a:
                            continue
                        # avoid resolving the same pair twice
                        if id(b) <= id(a):
                            continue

                        dx = b.x - a.x
                        dy = b.y - a.y
                        dist2 = dx*dx + dy*dy
                        min_dist = a.radius + b.radius

                        if dist2 < min_dist * min_dist:
                            dist = math.sqrt(dist2) if dist2 > 0 else 0.001
                            overlap = min_dist - dist

                            # push each half the overlap
                            push_x = dx / dist * (overlap / 2)
                            push_y = dy / dist * (overlap / 2)

                            a.x -= push_x
                            a.y -= push_y
                            b.x += push_x
                            b.y += push_y

        # --- animal vs plant (plants immovable) ---
        for a in world.animals:
            cell_x, cell_y = world.plant_grid._cell_coords(a.x, a.y)

            for gx in range(cell_x - 1, cell_x + 2):
                for gy in range(cell_y - 1, cell_y + 2):
                    for p in world.plant_grid.cells.get((gx, gy), []):
                        dx = p.x - a.x
                        dy = p.y - a.y
                        dist2 = dx*dx + dy*dy
                        min_dist = a.radius + p.radius

                        if dist2 < min_dist * min_dist:
                            dist = math.sqrt(dist2) if dist2 > 0 else 0.001
                            overlap = min_dist - dist

                            # push only the animal away from plant
                            push_x = dx / dist * overlap
                            push_y = dy / dist * overlap

                            a.x -= push_x
                            a.y -= push_y

    def find_closest_where(self, x, y, radius, skip_self, predicate):
        cx, cy = self._cell_coords(x, y)
        cell_radius = math.ceil(radius / self.cell_size)
        radius2 = radius * radius

        best = None
        best_d2 = radius2

        for gx in range(cx - cell_radius, cx + cell_radius + 1):
            for gy in range(cy - cell_radius, cy + cell_radius + 1):
                for obj in self.cells.get((gx, gy), []):
                    if obj is skip_self:
                        continue

                    # Only apply predicate if it exist
                    if predicate is not None and not predicate(obj):
                        continue

                    dx = obj.x - x
                    dy = obj.y - y
                    d2 = dx*dx + dy*dy

                    if d2 < best_d2:
                        best_d2 = d2
                        best = obj

        return best
