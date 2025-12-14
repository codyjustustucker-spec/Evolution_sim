from . import config, spatial_grid, behaviour
import random
import pygame
import math


class Organism:

    def __init__(self, world, id, x, y, genome, energy, health, age):
        self.genome = genome
        self.world = world
        self.id = id
        self.x = x
        self.y = y
        self.genome = genome
        self.energy = energy
        self.health = health
        self.age = age
        self.dead = False

    # Things and organism does passivly
    def check_die(self):
        if self.health <= 0:
            self.dead = True

    def update_rect(self):
        self.rect.x = self.x - self.radius
        self.rect.y = self.y - self.radius


class Plant(Organism):

    def __init__(self, world, id, x, y, genome, energy, health, age):
        super().__init__(world, id, x, y, genome, energy, health, age)
        self.radius = 8
        self.baby_distance = (self.radius)
        self.max_energy = 600
        self.max_health = 10
        self.mass = 1
        self.ready_to_clone = False
        self.clone_cost = 500

        self.update_radius()

        self.rect = pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius * 2,
            self.radius * 2
        )

    # Core Update
    def update(self, dt):
        self.think(dt)
        self.gain_energy()
        self.check_die()
        self.update_radius()

    # Things that plant does passivly

    def update_radius(self):
        self.radius = 8

    def gain_energy(self):
        if self.energy < self.max_energy:
            self.energy += config.sun_intensity * random.randint(0, 3)

    def think(self, dt):
        if self.energy > 500:
            self.ready_to_clone = True
        else:
            self.ready_to_clone = False

        if self.ready_to_clone == True:
            behaviour.clone_self(self, dt)


class Animal(Organism):
    baby_rate = 2

    def __init__(self, world, id, x, y, genome, energy, health, age):
        super().__init__(world, id, x, y, genome, energy, health, age)
        self.genome = genome

        # Genetic attributes
        self.max_energy = 10000 * (genome[16][0] + genome[16][1]) // 510
        self.max_health = 1000 * (genome[16][1] + genome[16][2]) // 510
        self.mass = 10 * (genome[16][0] + genome[16][1]) // 510
        self.radius = 15 * (genome[16][1] + genome[16][2]) // 510
        self.search_radius = 600 * (genome[16][0] + genome[16][1] +
                                    genome[18][0] + genome[18][1]) // 1020
        self.speed = 30 * (genome[17][0] + genome[17]
                           [1] + genome[17][2]) // 765
        self.color = (genome[18][0], genome[18][1], genome[18][2])
        self.mate_cost = config.animal_mate_cost

        # emmergent genetic attributes
        self.energy_loss = (
            self.radius/7 + self.speed/15 + self.mass/5)
        self._death_age = config.animal_death_age
        self.range = self.radius
        self.baby_distance = (self.radius * 2 + 1)
        self.reaction_cooldown = 5
        self.sex = round(random.randint(0, 1))

        # Behavioural attributes
        self.target = None
        self.intention = None
        self.ready_to_mate = False
        self.busy = False
        self.board = False
        self.hungry = False
        self.starving = False

        self.rect = pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius * 2,
            self.radius * 2
        )

    # Class Methods ===

    # Core Update

    def update(self, dt):

        self.think(dt)
        self.spend_energy()
        self.check_die()
        self.update_rect()
        self.update_color()

    # Things animal does passivly
    def update_color(self):
        return

    def spend_energy(self):
        # Regular energy loss
        self.energy -= self.energy_loss
        self.age += 1

        # Heal with energy if hurt
        if self.health < self.max_health * config.animal_max_heal:
            self.health += config.animal_heal_amount
            self.energy -= config.animal_heal_cost

        # Die if out of energy or too old
        if self.energy <= 0 or self.age > self._death_age:
            self.dead = True
            return

    def think(self, dt):

        # If busy don't act
        if self.reaction_cooldown > 0:
            self.busy = True
            self.reaction_cooldown -= 1
            return
        self.busy = False

        # --- Energy state ---
        energy = self.energy
        max_e = self.max_energy

        # Mate readiness
        if energy > max_e * config.mate_on:
            self.ready_to_mate = True
        elif energy < max_e * config.mate_off:
            self.ready_to_mate = False

        # Hunger / starving
        if energy < max_e * config.starving_on:
            self.starving = False
        elif energy > max_e * config.starving_off:
            self.starving = False

        if energy < max_e * config.hunger_on:
            self.hungry = True
        elif energy > max_e * config.hunger_off:
            self.hungry = False

        self.board = False

        # --- Starving: eat anything, closest first ---
        if self.starving:
            food_plant = behaviour.look_for_food_plant(self)
            food_animal = behaviour.look_for_food_animal(self)

            candidates = [f for f in (food_plant, food_animal) if f]
            if not candidates:
                return
            else:
                def dist2(target):
                    dx = target.x - self.x
                    dy = target.y - self.y
                    return dx*dx + dy*dy

                _food = min(candidates, key=dist2)

                if behaviour.check_reach(self, _food):
                    behaviour.eat(self, _food)
                    return
                else:
                    behaviour.move_towards(self, _food.x, _food.y, dt)
                    return

        # --- Try to mate ---
        elif self.ready_to_mate:
            mate = behaviour.look_for_mate(self)

            if mate:
                # make sure check_reach returns a bool; if it returns a tuple, fix it there
                if behaviour.check_reach(self, mate):
                    behaviour.mate(self.world, self, mate)
                    return
                else:
                    behaviour.move_towards(self, mate.x, mate.y, dt)
                    return
            else:
                self.board = True

        # --- Hungry but not starving: only plants ---
        elif self.hungry:
            food_plant = behaviour.look_for_food_plant(self)

            if food_plant:
                if behaviour.check_reach(self, food_plant):
                    behaviour.eat(self, food_plant)
                    return
                else:
                    behaviour.move_towards(
                        self, food_plant.x, food_plant.y, dt)
                    return
            else:
                self.board = True

        # --- Nothing to do ---
        else:
            self.board = True

        if self.board:
            behaviour.wander(self, dt)
