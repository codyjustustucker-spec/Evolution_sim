from . import config
import random
import math
import pygame


# Plant Functions

def clone_self(self, dt):
    SPAWN_BUFFER = self.radius * config.spawn_buffer

    hyp = int(self.baby_distance) + SPAWN_BUFFER

    adj = random.randint(0, hyp)
    opp = math.sqrt(hyp * hyp - adj * adj)

    if random.choice((True, False)):
        adj = -adj
    if random.choice((True, False)):
        opp = -opp

    baby_x = self.x + adj
    baby_y = self.y + opp

    # --- 1) keep baby fully inside sim walls ---
    if not (
        self.radius + config.SIM_LEFT_WALL <= baby_x <= config.SIM_RIGHT_WALL - self.radius
        and
        self.radius + config.SIM_TOP_WALL <= baby_y <= config.SIM_BOTTOM_WALL - self.radius
    ):
        return

    # 2) don't overlap other plants (circle–circle)
    for p in self.world.plants:
        if p is self:
            continue
        dx = p.x - baby_x
        dy = p.y - baby_y
        min_dist = self.radius + p.radius + SPAWN_BUFFER
        if dx*dx + dy*dy < min_dist * min_dist:
            return  # too close to another plant

    # 3) don't overlap animals (circle–circle)
    for a in self.world.animals:
        dx = a.x - baby_x
        dy = a.y - baby_y
        min_dist = self.radius + a.radius + SPAWN_BUFFER
        if dx*dx + dy*dy < min_dist * min_dist:
            return  # would spawn on top of an animal

    # 3) actually spawn
    self.world.spawn_new_plant(
        baby_x, baby_y, config.plant_init_energy, config.plant_init_health)
    self.energy -= self.clone_cost


# Animal Functions

def look_for_food_plant(animal):
    # return whatever the world finds
    return animal.world.find_closest_plant(animal)


def look_for_food_animal(animal):
    # return whatever the world finds
    return animal.world.find_closest_animal(animal)


def look_for_mate(animal):
    # assuming world.find_closest_mate uses animal.sex / ready_to_mate internally
    return animal.world.find_closest_mate(animal)


def move_towards(animal, target_x, target_y, dt):
    dx = target_x - animal.x
    dy = target_y - animal.y

    dist2 = dx*dx + dy*dy
    if dist2 == 0:
        return animal.x, animal.y

    step = animal.speed * config.SIM_SPEED * dt
    step2 = step * step

    if dist2 <= step2:
        animal.x = target_x
        animal.y = target_y
    else:
        inv_dist = 1.0 / (dist2 ** 0.5)
        dir_x = dx * inv_dist
        dir_y = dy * inv_dist

        animal.x += dir_x * step
        animal.y += dir_y * step

    # clamp position to walls
    r = animal.radius
    animal.x = max(config.SIM_LEFT_WALL + r,
                   min(animal.x, config.SIM_RIGHT_WALL - r))
    animal.y = max(config.SIM_TOP_WALL + r,
                   min(animal.y, config.SIM_BOTTOM_WALL - r))

    return animal.x, animal.y


def check_reach(animal, target):
    dx = target.x - animal.x
    dy = target.y - animal.y
    dist2 = dx*dx + dy*dy

    # “touching” threshold: animal range + both radii
    max_dist = animal.range + animal.radius + target.radius
    return dist2 <= max_dist * max_dist


def eat(animal, target):
    if check_reach(animal, target):
        target.dead = True
        animal.energy += target.energy
        animal.reaction_cooldown += config.animal_eat_cooldown
        # clear current food target if you store one on the animal
        if getattr(animal, "food_target", None) is target:
            animal.food_target = None
    else:
        # out of reach: drop target (or keep chasing, your call)
        if hasattr(animal, "food_target"):
            animal.food_target = None


def mate(world, animal, target):
    if animal.sex == 0 and target.sex == 1:
        animal.energy -= animal.mate_cost
        target.energy -= target.mate_cost
        animal.ready_to_mate = False
        target.ready_to_mate = False
        animal.reaction_cooldown += config.animal_baby_making_cooldown
        world.spawn_animal_baby(animal, target)

    else:
        return


def wander(animal, dt):
    radius = animal.radius
    # if no current target, pick one
    if animal.target is None:
        x = random.uniform(animal.x + radius*config.wander_radius,
                           animal.x - radius*config.wander_radius)
        y = random.uniform(animal.y + radius*config.wander_radius,
                           animal.y - radius*config.wander_radius)
        animal.target = (x, y)

        x = max(config.SIM_LEFT_WALL + radius,
                min(x, config.SIM_RIGHT_WALL - radius))
        y = max(config.SIM_TOP_WALL + radius,
                min(y, config.SIM_BOTTOM_WALL - radius))

        animal.target = (x, y)

    _x, _y = animal.target
    move_towards(animal, _x, _y, dt)

    # if close enough, clear target so next tick we pick a new one
    dx = _x - animal.x
    dy = _y - animal.y
    if dx*dx + dy*dy < animal.radius * animal.radius:
        animal.target = None
