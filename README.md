# Mars Rover Navigation System - Andino Labs Coding Challenge 🚀

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Hackathon](https://img.shields.io/badge/Event-Andino%20Labs%20Placement%20Drive-orange.svg)](https://andinolabs.com)
[![Algorithm](https://img.shields.io/badge/Algorithm-Path%20Planning-red.svg)](#algorithm)

## 🌟 Overview

This repository contains my solution for the **Andino Labs Mars Rover Navigation Challenge**, a comprehensive coding hackathon that tests algorithmic thinking, problem-solving skills, and software engineering principles. The challenge simulates real-world space exploration scenarios where a Mars rover must navigate through various terrains while managing power consumption and collecting scientific data.

## 🎯 Challenge Details

### Event Information

- **Company**: Andino Labs
- **Event Type**: Technical Placement Drive
- **Format**: Online Coding Hackathon + Technical Interview
- **Duration**: 4 hours (9:00 AM - 1:00 PM)
- **Platform**: Zoom (mandatory attendance throughout)
- **Language**: Python
- **Difficulty**: Intermediate to Advanced

### Problem Statement Summary

Design and implement a Mars Rover navigation system that can:

- Navigate through a 2D plateau with various terrain types
- Manage power consumption efficiently
- Avoid obstacles and boundaries
- Collect scientific data from anomalies
- Handle charging stations strategically

## 🛠️ Technical Implementation

### Core Features

- **Terrain Navigation**: Multi-terrain support (Normal, Rough, Charging stations, Obstacles)
- **Power Management**: Dynamic power consumption based on actions and terrain
- **Boundary Detection**: Prevents rover from moving outside the plateau
- **Obstacle Avoidance**: Detects and prevents collision with obstacles
- **Data Collection**: Processes scientific anomalies for data gathering
- **Charging System**: Automatic power replenishment at charging stations

### Algorithm Approach

#### 1. **State Management**

```python
# Track rover state including position, direction, power, and collected data
initial_state = {
    "position": [x, y],
    "direction": "N/E/S/W",
    "power": max_power,
    "scientificData": 0
}
```

#### 2. **Command Processing**

- **Movement Commands** (`M`): Calculate new position, validate boundaries, check obstacles
- **Rotation Commands** (`L`, `R`): Change direction with power cost
- **Data Collection** (`P`): Process scientific anomalies

#### 3. **Power Management System**

```python
MOVE_COSTS = {
    'E': 1,    # Easy terrain - low cost
    'R': 2,    # Rough terrain - high cost
    'C': 1,    # Charging station - standard cost
    'A': 1     # Anomaly - standard cost
}
```

#### 4. **Terrain Mapping**

- **Coordinate System**: Bottom-left origin (0,0)
- **Terrain Types**:
  - `E` - Easy terrain (1 power unit)
  - `R` - Rough terrain (2 power units)
  - `C` - Charging station (recharges battery)
  - `X` - Obstacle (impassable)
  - `A` - Scientific anomaly (collectible data)

## 📁 Project Structure

```
Andino-assignment/
├── README.md                                    # This file
├── marsRover.py                                 # Main solution implementation
├── Mars Rover _Problem Statement_AndinoHack.pdf # Original problem statement
└── test_cases/                                  # Test scenarios (if available)
```

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- JSON library (built-in)

### Installation & Usage

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/mars-rover-andino-labs.git
   cd mars-rover-andino-labs
   ```

2. **Run the solution**

   ```bash
   python3 marsRover.py < input.json
   ```

3. **Input Format**

   ```json
   {
     "plateau_map": [
       ["E", "R", "C"],
       ["A", "X", "E"]
     ],
     "initial_state": {
       "position": [0, 0],
       "direction": "N"
     },
     "max_power": 100,
     "charging_rate": 20,
     "command_sequence": ["M", "R", "M", "P"]
   }
   ```

4. **Output Format**
   ```json
   {
     "final_state": {
       "position": [1, 1],
       "direction": "E",
       "power": 85,
       "scientificData": 1
     },
     "status": "Mission Successful"
   }
   ```

## 🧠 Algorithm Complexity

- **Time Complexity**: O(n) where n is the number of commands
- **Space Complexity**: O(1) additional space (excluding input)
- **Optimization**: Single-pass command processing with efficient terrain lookup

## 🎓 Interview Experience

### Technical Interview Topics Covered:

- **Algorithm Explanation**: Detailed walkthrough of the navigation logic
- **Code Architecture**: Discussion of function design and modularity
- **Edge Cases**: Boundary conditions, power depletion scenarios
- **Python OOPs Concepts**:
  - `__init__` method and constructors
  - Abstract classes and inheritance
  - Polymorphism and method overriding
  - Encapsulation and data hiding
  - Class vs instance methods
  - Multiple inheritance and MRO (Method Resolution Order)
  - Magic methods (`__str__`, `__len__`, `__call__`)

### Interview Outcome

Unfortunately, I wasn't selected due to insufficient knowledge in Python Object-Oriented Programming concepts. This experience highlighted the importance of mastering both algorithmic problem-solving and language-specific advanced features.

## 📈 Key Learning Outcomes

1. **Problem Decomposition**: Breaking complex navigation into manageable components
2. **State Management**: Tracking multiple rover attributes simultaneously
3. **Edge Case Handling**: Comprehensive validation and error scenarios
4. **Code Optimization**: Efficient terrain mapping and command processing
5. **Technical Communication**: Explaining complex algorithms clearly
6. **OOPs Mastery**: Identified knowledge gaps in Python advanced concepts

## 🏆 Features Implemented

- ✅ **Multi-terrain Navigation**
- ✅ **Dynamic Power Management**
- ✅ **Boundary Validation**
- ✅ **Obstacle Detection**
- ✅ **Scientific Data Collection**
- ✅ **Automatic Charging**
- ✅ **Comprehensive Error Handling**
- ✅ **JSON Input/Output Processing**

## 🔧 Potential Improvements

- [ ] Object-oriented refactoring for better code structure
- [ ] Unit test coverage for all scenarios
- [ ] Performance optimization for larger maps
- [ ] GUI visualization of rover movement
- [ ] Multi-rover coordination system
- [ ] Advanced pathfinding algorithms (A\*, Dijkstra)

## 🤝 Contributing

This project is part of a coding challenge submission. However, suggestions for improvements are welcome:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -am 'Add improvement'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Create a Pull Request


⭐ **Star this repository** if you found it helpful for your coding interview preparation!

---

**Keywords**: Mars Rover, Andino Labs, Coding Challenge, Python Programming, Algorithm Design, Path Planning, Navigation System, Technical Interview, Placement Drive, Space Exploration, Robotics Programming, Grid Navigation, Power Management, Terrain Mapping
