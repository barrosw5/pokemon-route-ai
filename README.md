# Pokémon Route – AI Decision System with Prolog and Fuzzy Logic

## Overview

**Pokémon Route** is an Artificial Intelligence project that simulates an autonomous Pokémon navigating through a route of enemies. The system combines **logic programming (Prolog)** and **Fuzzy Logic** to make strategic decisions about which Pokémon to attack next.

The player selects a starter Pokémon and the game automatically progresses. At each step, the Pokémon evaluates its neighboring opponents and decides which one to attack based on:

- Level difference
- Attack type effectiveness
- Fuzzy logic rules that estimate the probability of winning

The game continues until the Pokémon either defeats all opponents in the route or loses a battle.

This project demonstrates the integration of **symbolic AI (Prolog knowledge bases)** with **approximate reasoning (Fuzzy Logic)** to simulate intelligent decision-making.

---

## Features

- Interactive graphical interface for selecting the starter Pokémon
- Visual representation of the Pokémon route
- Integration between **Python and Prolog**
- Fuzzy logic decision system for battle probability
- Automatic navigation and battle decisions
- Dynamic Pokémon level progression
- AI-based strategy selection

---

## Technologies Used

- **Python 3**
- **Prolog (SWI-Prolog)**
- **Tkinter** – graphical user interface
- **Fuzzy Logic** – decision system
- **Logic Programming** – knowledge base and reasoning

---

## Project Structure

```
pokemon_route_students_v2/
│
├── main.py
│
├── game/
│   ├── pokemon_game.py
│   └── pokemon_fuzzy.py
│
├── gui/
│   ├── pokemon_gui.py
│   └── starter_gui.py
│
├── prolog/
│   ├── pokemon_route.pl
│   ├── pokemon_game.pl
│   ├── pokemon_info_attacks.pl
│   └── pokemon_list.pl
│
└── images/
    ├── bulbasaur.png
    ├── charmander.png
    ├── squirtle.png
    ├── pidgey.png
    └── rattata.png
```

### Description of Components

#### `main.py`
Entry point of the application.  
Responsible for initializing the starter selection interface and starting the game engine.

#### `game/`
Contains the core logic of the game.

- `pokemon_game.py`  
  Implements the game engine, battle evaluation, and interaction with Prolog.

- `pokemon_fuzzy.py`  
  Implements the fuzzy inference system used to estimate the probability of winning a battle.

#### `gui/`
Contains the graphical user interfaces.

- `starter_gui.py` – starter Pokémon selection screen  
- `pokemon_gui.py` – visual interface showing the route and battles

#### `prolog/`
Contains the knowledge base and rules used by the AI.

- `pokemon_route.pl` – defines the route grid
- `pokemon_game.pl` – rules for exploring the route
- `pokemon_info_attacks.pl` – attack effectiveness data
- `pokemon_list.pl` – information about Pokémon species and types

#### `images/`
Sprites used in the graphical interface.

---

## How the Game Works

1. The player selects a **starter Pokémon** from the GUI.
2. The Pokémon starts at level **4** at the starting position of the route.
3. The system evaluates the **neighboring Pokémon** (up, down, left, right).
4. For each possible opponent, the system calculates:

   - Level difference
   - Best attack type effectiveness
   - Probability of victory using fuzzy logic

5. The Pokémon automatically attacks the opponent with the **highest probability of winning**.
6. If the battle is won:

   - The Pokémon may **gain a level** depending on the opponent's level.

7. The process repeats until:

   - The Pokémon **loses a battle**, or
   - The route is **fully completed**.

---

## Fuzzy Logic Decision System

The fuzzy system estimates the probability of winning a battle using two inputs:

### Inputs

**Level Difference**

```
level_input = player_level - enemy_level
```

**Attack Effectiveness**

Computed from Pokémon type interactions using the knowledge base.

Possible values:

```
0, 0.25, 0.5, 1, 2, 4
```

### Output

```
Probability of winning ∈ [0, 1]
```

The fuzzy inference system uses:

- Membership functions
- Rule-based reasoning
- Defuzzification to produce the final probability.

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/pokemon-route.git
cd pokemon-route
```

---

## Dependencies

The project requires:

- Python 3.8+
- SWI-Prolog
- pyswip (Python-Prolog interface)

---

## Running the Project

After installing all dependencies, run the game with:

```bash
python main.py
```

This will open the **starter selection interface**, followed by the **route gameplay window**.

---

## Educational Context

This project was developed as part of the **Artificial Intelligence course (2025/26)**.

The goal was to demonstrate how different AI paradigms can be combined:

- **Logic programming** for knowledge representation
- **Fuzzy logic** for reasoning under uncertainty
- **Python integration** for system implementation and visualization

---

## Authors

Developed by barrosw5 and pecoelho01.

---

## License

This project is intended for **educational purposes**.
