from dataclasses import dataclass
import math


@dataclass
class TickStats:
    tick: int
    num_animals: int
    num_plants: int
    avg_energy: float
    avg_animal_age: float
    avg_animal_speed: float
    avg_animal_radius: float
    avg_animal_search_radius: float
    avg_animal_mass: float
    avg_animal_energy_loss: float


@dataclass
class BabyStats:
    tick: int
    animal_id: int
    sex: int

    max_energy: float
    max_health: float
    mass: float
    radius: float
    search_radius: float
    speed: float
    energy_loss: float

    color: tuple[int, int, int]
    genome: list  # list[(r, g, b)]


class StatCollector:
    def __init__(self, sample_rate=1, print_rate=500, warmup_ticks=100):
        self.tick = 0
        self.sample_rate = sample_rate
        self.print_rate = print_rate
        self.warmup_ticks = warmup_ticks

        self.stats_log: list[TickStats] = []
        self.baby_log: list[BabyStats] = []

        # internal
        self._seen_animal_ids: set[int] = set()

    # ---------------- MAIN ---------------- #

    def collect(self, world):
        """Collect stats from the world every sample_rate ticks."""
        self.tick += 1

        animals = [a for a in world.animals if not a.dead]
        plants = [p for p in world.plants if not p.dead]

        # detect new animals (babies)
        self._collect_new_babies(animals)

        # Skip if not a sample tick for aggregate stats
        if self.tick % self.sample_rate != 0:
            return

        if animals:
            avg_energy = sum(a.energy for a in animals) / len(animals)
            avg_age = sum(a.age for a in animals) / len(animals)
            avg_speed = sum(a.speed for a in animals) / len(animals)
            avg_radius = sum(a.radius for a in animals) / len(animals)
            avg_search = sum(a.search_radius for a in animals) / len(animals)
            avg_mass = sum(a.mass for a in animals) / len(animals)
            avg_loss = sum(a.energy_loss for a in animals) / len(animals)
        else:
            avg_energy = avg_age = avg_speed = 0.0
            avg_radius = avg_search = avg_mass = avg_loss = 0.0

        if self.tick % self.print_rate == 0:
            self.stats_log.append(
                TickStats(
                    tick=self.tick,
                    num_animals=len(animals),
                    num_plants=len(plants),
                    avg_energy=avg_energy,
                    avg_animal_age=avg_age,
                    avg_animal_speed=avg_speed,
                    avg_animal_radius=avg_radius,
                    avg_animal_search_radius=avg_search,
                    avg_animal_mass=avg_mass,
                    avg_animal_energy_loss=avg_loss,
                )
            )

    # ------------- BABY GENOME LOGGING ------------- #

    def _collect_new_babies(self, animals):
        """
        Any animal id we haven't seen before is treated as a new baby.
        If you want to ignore the initial spawn, you can pre-fill
        self._seen_animal_ids once after init.
        """
        for a in animals:
            if a.id not in self._seen_animal_ids:
                self._seen_animal_ids.add(a.id)

                # ignore anything that appears before warmup period
                if self.tick < self.warmup_ticks:
                    continue

                self._log_baby(a)

    def _log_baby(self, a):
        """Capture genetics + derived traits of a newborn animal."""
        b = BabyStats(
            tick=self.tick,
            animal_id=a.id,
            sex=getattr(a, "sex", -1),

            max_energy=a.max_energy,
            max_health=a.max_health,
            mass=a.mass,
            radius=a.radius,
            search_radius=a.search_radius,
            speed=a.speed,
            energy_loss=a.energy_loss,

            color=a.color,
            genome=list(a.genome),  # copy to be safe
        )
        self.baby_log.append(b)

    # ------------- EXPORTS ------------- #

    def export_stats(self, filename="stats.txt"):
        """Write stats to a readable fixed-width table."""
        if not self.stats_log:
            return

        with open(filename, "w") as f:
            headers = [
                "tick",
                "animals",
                "plants",
                "energy",
                "age",
                "speed",
                "radius",
                "search",
                "mass",
                "loss",
            ]

            widths = [6, 8, 8, 10, 8, 8, 8, 8, 8, 10]

            # Header
            line = " ".join(h.ljust(w) for h, w in zip(headers, widths))
            f.write(line + "\n")
            f.write("-" * len(line) + "\n")

            # Rows
            for s in self.stats_log:
                row = [
                    s.tick,
                    s.num_animals,
                    s.num_plants,
                    f"{s.avg_energy:.2f}",
                    f"{s.avg_animal_age:.2f}",
                    f"{s.avg_animal_speed:.2f}",
                    f"{s.avg_animal_radius:.2f}",
                    f"{s.avg_animal_search_radius:.2f}",
                    f"{s.avg_animal_mass:.2f}",
                    f"{s.avg_animal_energy_loss:.2f}",
                ]
                line = " ".join(str(x).ljust(w) for x, w in zip(row, widths))
                f.write(line + "\n")

    def export_babies(self, filename="babies.txt"):
        """
        Write baby genetics to a text file.
        One block per baby, with traits and full genome listing.
        """
        if not self.baby_log:
            return

        with open(filename, "w") as f:
            for i, b in enumerate(self.baby_log):
                f.write(
                    f"=== Baby {i} | tick {b.tick} | id {b.animal_id} ===\n")
                f.write(f"sex: {b.sex}\n")
                f.write(
                    f"max_energy: {b.max_energy:.1f}  "
                    f"max_health: {b.max_health:.1f}  "
                    f"mass: {b.mass:.1f}  "
                    f"radius: {b.radius:.1f}\n"
                )
                f.write(
                    f"search_radius: {b.search_radius:.1f}  "
                    f"speed: {b.speed:.1f}  "
                    f"energy_loss: {b.energy_loss:.2f}\n"
                )
                r, g, c_b = b.color
                f.write(f"color: ({r}, {g}, {c_b})\n")
                f.write("genome:\n")

                # genome lines: index + RGB in columns
                # e.g. "00: 145  43  12"
                for idx, (r, g, c_b) in enumerate(b.genome):
                    f.write(f"  {idx:02d}: {r:3d} {g:3d} {c_b:3d}\n")

                f.write("\n")  # blank line between babies
