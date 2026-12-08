# Day 01 --- Python Fundamentals for Robotics

**Programme:** 90-Day Robotics + AI Engineering Preparation\
**Module:** Python for Robotics\
**Topics:** Object-Oriented Programming, sensor data, conditional logic,
and distance calculations

## Learning objectives

By completing Day 1, I practised how to:

-   Explain the relationship between Python classes and objects.
-   Represent a mobile robot using a Python class.
-   Store and access sensor readings using a dictionary.
-   Make simple obstacle-avoidance decisions using conditional
    statements.
-   Calculate the Euclidean distance between two positions.
-   Combine these concepts in a basic robot simulation.

------------------------------------------------------------------------

## Exercise A --- Conceptual understanding

### 1. What is the difference between a class and an object?

A **class** is a blueprint that defines the attributes and methods that
its objects can have. An **object** is an instance of that class.

For example, `Robot` can be a class, while `robot1` is an object created
from it.

### 2. Why do robots need sensors?

Sensors collect information about the robot's surroundings and, in some
cases, its internal state. Examples include cameras, LiDAR, ultrasonic
sensors, IMUs, and wheel encoders.

### 3. Rule-based decision-making vs Machine Learning

A **rule-based system** follows conditions explicitly written by a
programmer. For example, a robot may stop whenever its front sensor
detects an obstacle closer than 30 cm.

A **Machine Learning system** learns patterns from training data and
uses the learned model to make predictions on new data. Its performance
depends on the quality of the data, model, training, and evaluation; it
does not automatically make better decisions.

### 4. What is Euclidean distance used for?

Euclidean distance measures the straight-line distance between two
points. In robotics, it can be used to estimate the distance between a
robot's current position and a target position.

For two points in 2D:

\[ d = `\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}`{=tex} \]

### 5. What does `self` mean in Python?

`self` is the conventional name for the reference to the current object
instance. It allows an instance method to access or modify that object's
attributes and other methods.

------------------------------------------------------------------------

## Exercise B --- Create a `MobileRobot` class

**Task:** Create a robot with a name and initial coordinates. Add
methods to update and display its position.

``` python
class MobileRobot:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y

    def move(self, x, y):
        self.x = x
        self.y = y

    def show_position(self):
        print(f"The position of {self.name} is ({self.x}, {self.y})")


robot = MobileRobot("Robot-1", 0, 0)
robot.move(5, 3)
robot.show_position()
```

**Expected output:**

``` text
The position of Robot-1 is (5, 3)
```

**Learning note:** This `move()` method sets an absolute position. It
does not add a displacement to the current position.

------------------------------------------------------------------------

## Exercise C --- Sensor-based obstacle detection

**Task:** Use three sensor readings to decide what the robot should do.

Rules:

-   If the front distance is below 30 cm, return `STOP`.
-   Otherwise, if the left distance is below 30 cm, return `TURN RIGHT`.
-   Otherwise, if the right distance is below 30 cm, return `TURN LEFT`.
-   Otherwise, return `MOVE FORWARD`.

``` python
def detect_obstacle(sensors):
    if sensors["front"] < 30:
        return "STOP"
    elif sensors["left"] < 30:
        return "TURN RIGHT"
    elif sensors["right"] < 30:
        return "TURN LEFT"
    else:
        return "MOVE FORWARD"


sensors = {
    "left": 15,
    "front": 100,
    "right": 80
}

decision = detect_obstacle(sensors)
print(decision)
```

**Expected output:**

``` text
TURN RIGHT
```

**Learning note:** The order of the conditions matters. A front obstacle
has priority in this simple rule set. A real robot must also check that
its intended turning path is clear before turning.

------------------------------------------------------------------------

## Exercise D --- Calculate Euclidean distance

**Task:** Calculate the straight-line distance from the robot's current
position `(3, 4)` to the destination `(9, 12)`.

### Manual calculation

\[ d = `\sqrt{(9-3)^2 + (12-4)^2}`{=tex} \]

\[ d = `\sqrt{6^2 + 8^2}`{=tex} \]

\[ d = `\sqrt{36 + 64}`{=tex} = `\sqrt{100}`{=tex} = 10 \]

### Python implementation

``` python
import math

x1, y1 = 3, 4
x2, y2 = 9, 12

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print("Distance:", distance)
```

**Expected output:**

``` text
Distance: 10.0
```

------------------------------------------------------------------------

## Exercise E --- Basic autonomous robot simulation

**Task:** Combine a robot class, sensor-based decisions, position
updates, and distance calculation.

``` python
import math


class RobotSimulation:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y

    def obstacle_decision(self, forward, left, right):
        if forward < 30:
            return "STOP"
        elif left < 30:
            return "TURN RIGHT"
        elif right < 30:
            return "TURN LEFT"
        else:
            return "MOVE FORWARD"

    def move(self, x, y):
        self.x = x
        self.y = y

    def show_position(self):
        print(f"Robot Name: {self.name}")
        print(f"Current Position: ({self.x}, {self.y})")

    def calculate_distance(self, target_x, target_y):
        distance = math.sqrt(
            (target_x - self.x)**2 +
            (target_y - self.y)**2
        )
        return distance


# Create a robot at the origin
robot = RobotSimulation("BMW-Robot", 0, 0)

# Sensor readings in centimetres
forward = 100
left = 15
right = 80

# Make an obstacle-avoidance decision
decision = robot.obstacle_decision(forward, left, right)

# Display initial state and decision
robot.show_position()
print("Obstacle Decision:", decision)

# Calculate distance to destination (10, 10)
distance = robot.calculate_distance(10, 10)
print("Distance to Destination:", round(distance, 2))

# Set the robot's new position
robot.move(5, 3)

print("\\nAfter Movement:")
robot.show_position()

# Calculate remaining straight-line distance
distance = robot.calculate_distance(10, 10)
print("Remaining Distance:", round(distance, 2))
```

**Expected output:**

``` text
Robot Name: BMW-Robot
Current Position: (0, 0)
Obstacle Decision: TURN RIGHT
Distance to Destination: 14.14

After Movement:
Robot Name: BMW-Robot
Current Position: (5, 3)
Remaining Distance: 8.60
```

### Important limitation

This is a basic educational simulation, not a complete autonomous
navigation system. The `move()` method directly sets the robot's
coordinates. It does not simulate wheel motion, turning angles,
collision checking, or a physical robot controller. The
obstacle-avoidance rules are illustrative and would need additional
safety checks in a real robot.

------------------------------------------------------------------------

## Key concepts learned

  Concept                  Application in robotics
  ------------------------ --------------------------------------------
  Classes and objects      Represent robots and their state
  Attributes               Store robot name and position
  Methods                  Define robot behaviour
  Dictionaries             Store sensor readings
  Conditional statements   Implement simple decision rules
  Euclidean distance       Measure straight-line distance to a target
  `math.sqrt()`            Calculate square roots

## Reflection

Day 1 introduced the programming foundations for representing a mobile
robot and implementing simple sensor-based decisions. The next step is
to strengthen the mathematical and numerical foundations needed for
robotics, including NumPy arrays, vectors, matrices, and coordinate
transformations.

## Repository information

Suggested location:

``` text
90-days-robotics-ai-engineering/
└── Week-01-Python-for-Robotics/
    └── Day-01/
        └── README.md
```

**Suggested commit message:**

``` text
Day 01: Python OOP, sensor logic and robot simulation
```
