from . import config, spatial_grid, genetics
from sim_engine.agents import Plant, Animal, Organism
import random
import csv
from dataclasses import dataclass, asdict


class World():

    def __init__(self):
        self.organisms = []
        self.plants = []
        self.animals = []
        self.plant_grid = spatial_grid.SpatialGrid(cell_size=config.plant_grid)
        self.animal_grid = spatial_grid.SpatialGrid(
            cell_size=config.animal_grid)
        self.mate_grid = spatial_grid.SpatialGrid(cell_size=config.mate_grid)

    # World updates
    def update(self, dt):

        # Remove the dead before anything else
        self.plants = [p for p in self.plants if not p.dead]
        self.animals = [a for a in self.animals if not a.dead]

        # Update everything that’s alive
        for plant in self.plants:
            plant.update(dt)

        for animal in self.animals:
            animal.update(dt)

        # Now rebuild spatial grids from alive only
        self.plant_grid.rebuild(self.plants)
        self.animal_grid.rebuild(self.animals)

        # Rebuild grid again after movement
        self.plant_grid.rebuild(self.plants)
        self.animal_grid.rebuild(self.animals)

        # Push animals so they don't overlap
        self.plant_grid.resolve_collisions(self)
        self.animal_grid.resolve_collisions(self)

        # Rebuild grid again after separation
        self.plant_grid.rebuild(self.plants)
        self.animal_grid.rebuild(self.animals)

    # region Function initiation ===

    def init_spawn_plants(self):

        num_plants = config.starting_plants
        plant_id = 0

        for plant_id in range(num_plants):
            plant_spawn_x = round(random.randint(config.SIM_LEFT_WALL +
                                                 config.plant_spawn_distance, config.SIM_RIGHT_WALL - config.plant_spawn_distance))
            plant_spawn_y = round(random.randint(config.SIM_TOP_WALL +
                                                 config.plant_spawn_distance, config.SIM_BOTTOM_WALL - config.plant_spawn_distance))

            # Plant is id, x, y, genome, energy, health, age
            plant = Plant(self, plant_id, plant_spawn_x,
                          plant_spawn_y, "Plant Genome", config.plant_init_energy, config.plant_init_health, 0)
            self.plants.append(plant)

            num_plants -= 1
            plant_id += 1

    def init_spawn_animals(self):

        num_animals = config.starting_animals
        animal_id = 0

        for animal_id in range(num_animals):
            animal_spawn_x = round(random.randint(
                config.SIM_LEFT_WALL + config.animal_spawn_distance, config.SIM_RIGHT_WALL - config.animal_spawn_distance))
            animal_spawn_y = round(random.randint(
                config.SIM_TOP_WALL + config.animal_spawn_distance, config.SIM_BOTTOM_WALL - config.animal_spawn_distance))

            # animal is id, x, y, genome, energy, health, age
            animal = Animal(self, animal_id, animal_spawn_x,
                            animal_spawn_y, genetics.animal_genome_initilizer(genetics.base_animal_genome, genetics.gene_directory), config.animal_init_energy, config.animal_init_health, 0)
            self.animals.append(animal)

            num_animals -= 1
            animal_id += 1

    # Plant and animal structure is (id, x, y, genome, energy, health, age)
    def spawn_new_plant(self, x, y, energy, health):
        if len(self.plants) < config.max_plants:
            plant_id = len(self.plants)
            plant = Plant(self, plant_id, x, y, "Plant Genome", config.plant_init_energy,
                          config.plant_init_health, 0)
            self.plants.append(plant)
            plant_id += 1

    def spawn_animal_baby(self, animal, target):
        if len(self.animals) < config.max_animals:

            # Run genetic compiler
            baby_genetics = genetics.genetic_compiler(
                animal.genome, target.genome)

            animal_id = len(self.animals)
            animal = Animal(self, animal_id, animal.x,
                            animal.y, baby_genetics, config.animal_init_energy, config.animal_init_health, 0)
            self.animals.append(animal)
            animal_id += 1

            return

    # Find the closet plant

    def find_closest_plant(self, animal):
        closest_plant = self.plant_grid.find_closest_where(
            animal.x, animal.y, animal.search_radius, animal, None)
        return closest_plant

    # Find the closet animal
    def find_closest_animal(self, animal):
        closest_animal = self.animal_grid.find_closest_where(
            animal.x, animal.y, animal.search_radius, animal, None)
        return closest_animal

    def find_closest_mate(self, animal):
        return self.animal_grid.find_closest_where(
            animal.x,
            animal.y,
            animal.search_radius,
            animal,
            lambda other: (
                other.ready_to_mate
                and other.sex != animal.sex
            ),
        )

    # endregion
