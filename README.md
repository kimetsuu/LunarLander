# Lunar Lander Agent and Data Logger

This project implements a rule-based agent for the **Gymnasium LunarLander-v3 environment** and logs gameplay data to an **ARFF dataset** that can be used for machine learning experiments (in Weka, for instance).

The goal is to demonstrate:

* environment interaction with Gymnasium
* modular Python project structure
* rule-based control logic
* dataset generation for supervised learning

---

# Project Structure

environment.py
Wrapper for the Gymnasium LunarLander environment.

agents.py
Contains agent logic that determines which action to take based on the current game state.

logger.py
Logs game state information into an **ARFF dataset** for later analysis or machine learning training.

main.py
Runs the main simulation loop and connects the environment, agent, and logger.

requirements.txt
Python dependencies required to run the project.

---

# Observation Space

The LunarLander environment provides the following state variables:

| Variable          | Description                       |
| ----------------- | --------------------------------- |
| x_position        | Horizontal position of the lander |
| y_position        | Vertical position of the lander   |
| x_velocity        | Horizontal velocity               |
| y_velocity        | Vertical velocity                 |
| angle             | Lander angle                      |
| angular_velocity  | Rotation speed                    |
| left_leg_contact  | 1 if left leg touches ground      |
| right_leg_contact | 1 if right leg touches ground     |

---

# Action Space

The agent can choose between four actions:

| Action | Description                   |
| ------ | ----------------------------- |
| 0      | Do nothing                    |
| 1      | Fire left orientation engine  |
| 2      | Fire main engine              |
| 3      | Fire right orientation engine |

---

# Agent Strategy

The rule-based agent performs three main control tasks:

**1. Descent control**

The agent adjusts vertical velocity to avoid crashing by firing the main engine when falling too quickly.

**2. Horizontal stabilization**

The agent tilts the lander depending on horizontal position and velocity to move toward the landing pad.

**3. Angle stabilization**

The agent corrects orientation to maintain a stable landing posture.

---

# Data Logging

Each timestep logs the following features:

x_position, y_position, x_velocity, y_velocity, angle, angular_velocity, left_leg_contact, right_leg_contact, action

The data is stored in an **ARFF file**, making it directly compatible with:

* Weka
* machine learning pipelines
* classification experiments

This dataset can be used to train models that learn to imitate the rule-based agent.

---

# Installation

Clone the repository and install dependencies:

```bash
git clone https://github.com/yourusername/lunar-lander-agent.git
cd lunar-lander-agent
pip install -r requirements.txt
```

---

# Running the Project

Start the simulation with:

```bash
python main.py
```

The environment window will open and the agent will attempt to land the spacecraft while logging data.

---

# Technologies Used

Python
Gymnasium
Pygame
NumPy
ARFF datasets (Weka compatible)

---

# Possible Extensions

Train a machine learning model using the generated dataset.

Implement different agent types:

* Random agent
* Supervised learning agent
* Reinforcement learning agent

Add visualization and performance metrics.

---

# Author

Denis Novikov
Data Science / Machine Learning Student
