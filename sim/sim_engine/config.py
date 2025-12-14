

SIM_SPEED = 12
SIM_LEFT_WALL = 260
SIM_RIGHT_WALL = 1280
SIM_TOP_WALL = 60
SIM_BOTTOM_WALL = 720

# Spacial Grid Cell Sizes
plant_grid = 560
animal_grid = 560
mate_grid = 560

# World grid init
world_grid_cell_size = 32
world_grid_width = (SIM_RIGHT_WALL - SIM_LEFT_WALL) // world_grid_cell_size
world_grid_height = (SIM_BOTTOM_WALL - SIM_TOP_WALL) // world_grid_cell_size

# World stats
max_plants = 200
max_animals = 20
sun_intensity = 6

starting_plants = 40
starting_animals = 6

# Plant stats
spawn_buffer = 3
plant_init_energy = 10
plant_init_health = 100

plant_spawn_distance = 8

plant_spawn_mode = "uniform"    # "uniform", "clusters", "edges"

# Animal stats
starving_on = 0.2
starving_off = 0.4
hunger_on = 0.4
hunger_off = 0.9

animal_eat_cooldown = 5
animal_spawn_distance = 15
animal_baby_making_cooldown = 15  # how long between mating
animal_max_heal = 0.8  # Percent of max health that can be recoverd
animal_heal_amount = 5
animal_heal_cost = 2  # in energy
animal_init_energy = 2000
animal_init_health = 1000
animal_death_age = 3500
animal_mate_cost = 3000

mate_on = 0.9
mate_off = 0.6

wander_radius = 20  # distance can choose to wander

animal_spawn_mode = "random"    # "random", "center", "quadrants"
