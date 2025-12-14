# Evolution Simulation (EvoSim)

A Python-based evolutionary simulation exploring emergent behavior, adaptation, and population dynamics in a grid-based world. EvoSim models simple organisms with heritable traits interacting with an environment, producing complex systems from minimal rules.

---

## What This Is

EvoSim is a **systems-first simulation** focused on:

* Evolution via mutation + selection
* Emergent behavior from local rules
* Clear separation between world, agents, genetics, and rendering

It is not a game. It is a sandbox for studying **how complexity emerges**.

---

## Core Concepts

* **World Grid** – Discrete spatial environment with resources and constraints
* **Agents (Organisms)** – Entities that move, consume, reproduce, and die
* **Genetics** – Heritable parameters (speed, perception, metabolism, etc.)
* **Mutation** – Small stochastic variation during reproduction
* **Selection Pressure** – Survival determined by environment + traits

---

## Features

* Grid-based spatial simulation
* Energy-based life cycle (eat → move → reproduce → die)
* Genetic inheritance with mutation
* Population-level statistics tracking
* Deterministic tick-based simulation loop
* Real-time visualization (Pygame)

---

## Project Structure

```
evolution_sim/
├── src/
│   ├── world/
│   │   ├── grid.py
│   │   └── environment.py
│   ├── agents/
│   │   ├── organism.py
│   │   └── genetics.py
│   ├── simulation/
│   │   ├── engine.py
│   │   └── stats.py
│   ├── rendering/
│   │   └── pygame_renderer.py
│   └── config/
│       └── settings.yaml
├── tests/
├── main.py
└── README.md
```

---

## How It Works (High Level)

1. Initialize world grid + population
2. Each tick:

   * Agents sense local environment
   * Actions consume or gain energy
   * Reproduction occurs if thresholds met
   * Death removes failed strategies
3. Statistics are aggregated per generation
4. Visualization renders current state

---

## Running the Simulation

```bash
python main.py
```

Optional configuration via `config/settings.yaml`.

---

## Why This Project Exists

This project demonstrates:

* Strong systems thinking
* Simulation architecture design
* Modeling real-world evolutionary dynamics
* Clean separation of concerns in Python

It is intended as a **portfolio-grade simulation**, not a toy script.

---

## Future Work (Intentional Gaps)

* Headless batch runs for data analysis
* CSV / Parquet exports for population metrics
* Multi-species ecosystems
* Environmental change over time
* ML-driven agent policies

---

## Tech Stack

* Python
* Pygame
* NumPy (optional / partial)

