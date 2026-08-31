# Evolution Simulator

My Python evolution sim, it explores emergent behavior, adaptation, and population dynamics in a grid-based world. EvoSim models simple organisms with heritable traits interacting with an environment, producing complex systems from minimal rules.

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
   * Agents notice local environment
   * Actions consume or gain energy
   * Reproduction if well fed
   * Death removes failed strategies
3. Statistics for seeing how different numbers impact emergent properties
4. Visualization renders current state

---

## Run the Simulation

### Windows

1. Click **Code → Download ZIP**.
2. Extract the ZIP.
3. Open the extracted folder.
4. Double-click **`run.bat`**.

The first launch will automatically install any required Python packages, then start the simulation.

## Project goals

* Systems thinking
* Simulation architecture design
* Modeling real-world evolutionary dynamics
* Clean separation of concerns in Python

---

## Future Work (Intentional Gaps)

* batch runs for data analysis
* CSV exports for population metrics
* Environmental change over time
* ML-driven agent policies

---

## Tech Stack

* Python
* Pygame
* NumPy (optional / partial)

