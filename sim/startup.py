# startup.py
from sim_engine import config


def apply_settings(settings_dict):
    config.starting_plants = settings_dict["starting_plants"]
    config.starting_animals = settings_dict["starting_animals"]
