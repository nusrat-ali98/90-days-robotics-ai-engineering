# Day 05 — Object-Oriented Robotics and Modular Software Design

## Learning objectives
- Understand encapsulation and controlled access to object state.
- Use inheritance to specialize robot classes.
- Override methods in child classes.
- Understand polymorphism: one interface, different implementations.
- Use composition to combine sensor, decision, and movement modules.
- Design reusable and testable robotics software.

## 1. Modular architecture in robotics

An autonomous robot commonly contains:
1. **Sensors:** acquire environmental measurements.
2. **Decision controller:** interpret measurements and select an action.
3. **Movement system:** execute commands and track robot state.
4. **Autonomous robot:** coordinate the modules.

```text
AutonomousRobot
├── RobotSensors
├── RobotDecision
└── RobotMovement
```

Separating responsibilities makes software easier to test, maintain, and extend.

## 2. Encapsulation

Encapsulation keeps an object's state together with methods that control it. In Python, a leading underscore (such as `_speed`) is a convention indicating internal use; it does not enforce strict privacy.

```python
class RobotSpeed:
    def __init__(self, speed, max_speed=100):
        self.max_speed = max_speed
        self.set_speed(speed)

    def set_speed(self, speed):
        if not isinstance(speed, (int, float)):
            raise TypeError("Speed must be numeric")
        if speed < 0 or speed > self.max_speed:
            raise ValueError(
                f"Speed must be between 0 and {self.max_speed}"
            )
        self._speed = speed

    def get_speed(self):
        return self._speed

    def display_speed(self):
        print("Current robot speed:", self._speed)


robot_speed = RobotSpeed(20)
robot_speed.set_speed(30)
robot_speed.display_speed()
```

To handle an invalid update:

```python
try:
    robot_speed.set_speed(150)
except (TypeError, ValueError) as error:
    print("Invalid speed:", error)
```

Use `raise ValueError("message")`, not `raise "message"`: Python exceptions must be exception objects.

**Robotics connection:** Validating speed helps prevent values outside permitted operating limits. A physical robot also needs acceleration limits, hardware limits, and safety interlocks.

## 3. Inheritance

Inheritance allows a specialized class to reuse behavior from a parent class.

```python
class Robot:
    def __init__(self, name):
        self.name = name

    def identify(self):
        print("Robot:", self.name)


class WheeledRobot(Robot):
    def move(self):
        print("Wheeled robot moves using wheels")


class FlyingRobot(Robot):
    def move(self):
        print(self.name, "moves using propellers")


class UnderwaterRobot(Robot):
    def move(self):
        print(self.name, "swims underwater")


wheeled = WheeledRobot("Wheeli")
flying = FlyingRobot("Flyu")
underwater = UnderwaterRobot("Aqua")

wheeled.identify()
flying.identify()
underwater.identify()
```

The child classes inherit `identify()` and implement their own movement behavior.

## 4. Method overriding and polymorphism

Method overriding occurs when a child class provides its own implementation of an inherited method. Polymorphism allows different object types to be used through the same interface.

```python
robots = [
    WheeledRobot("Wheeli"),
    FlyingRobot("Flyu"),
    UnderwaterRobot("Aqua")
]

for robot in robots:
    robot.move()
```

The loop calls `move()` on every object. Python dispatches the call to the implementation belonging to that object's class.

## 5. Abstract base classes

An abstract base class can define a required interface. A concrete class must implement the abstract method before it can be instantiated.

```python
from abc import ABC, abstractmethod


class RobotBase(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def move(self):
        pass


class WheeledRobot(RobotBase):
    def move(self):
        print(self.name, "moves using wheels")


class FlyingRobot(RobotBase):
    def move(self):
        print(self.name, "moves using propellers")
```

This is more explicit than raising `NotImplementedError` in an ordinary parent method when subclasses must implement an operation.

## 6. Composition

Composition builds a larger system from smaller objects. It is useful in robotics because sensing, decision-making, and actuation can evolve independently.

### Sensor module

```python
import numpy as np


class RobotSensors:
    def __init__(self):
        self.readings = {
            "front": np.nan,
            "left": np.nan,
            "right": np.nan
        }

    def update(self, front, left, right):
        self.readings = {
            "front": front,
            "left": left,
            "right": right
        }

    def get_readings(self):
        return self.readings.copy()
```

### Decision module

```python
class RobotDecision:
    def __init__(self, threshold=30):
        self.threshold = threshold

    def decide(self, readings):
        values = np.asarray(
            [readings["front"], readings["left"], readings["right"]],
            dtype=float
        )

        if not np.all(np.isfinite(values)):
            return "STOP - INVALID SENSOR DATA"

        front, left, right = values

        if front < self.threshold:
            return "STOP"
        elif left < self.threshold:
            return "TURN RIGHT"
        elif right < self.threshold:
            return "TURN LEFT"
        else:
            return "MOVE FORWARD"
```

### Movement module

```python
class RobotMovement:
    def __init__(self, x=0.0, y=0.0, orientation=0.0):
        self.x = x
        self.y = y
        self.orientation = orientation % 360

    def translate(self, dx, dy):
        self.x += dx
        self.y += dy

    def rotate(self, angle):
        self.orientation = (self.orientation + angle) % 360

    def get_state(self):
        return {
            "x": self.x,
            "y": self.y,
            "orientation": self.orientation
        }
```

### Autonomous robot — combining the modules

```python
class AutonomousRobot:
    def __init__(self, name):
        self.name = name
        self.sensors = RobotSensors()
        self.controller = RobotDecision()
        self.movement = RobotMovement()

    def update_sensors(self, front, left, right):
        self.sensors.update(front, left, right)

    def make_decision(self):
        return self.controller.decide(self.sensors.get_readings())

    def display_state(self):
        print("Robot:", self.name)
        print("Sensors:", self.sensors.get_readings())
        print("Decision:", self.make_decision())
        print("Movement state:", self.movement.get_state())


robot = AutonomousRobot("Rover-01")
robot.update_sensors(front=50, left=20, right=60)
robot.display_state()
```

Expected decision: `TURN RIGHT`.

The autonomous robot delegates sensor storage, decision-making, and movement-state management to separate components.

## 7. Important design distinction

| Concept | Main idea | Robotics example |
|---|---|---|
| Encapsulation | Control access to object state | Validate robot speed |
| Inheritance | Reuse and specialize a parent class | Wheeled robot inherits from Robot |
| Overriding | Replace inherited behavior | Each robot implements `move()` |
| Polymorphism | Same method call, different behavior | Call `move()` on different robot types |
| Composition | Build a system from components | Robot contains sensors, controller, movement |

**Inheritance versus composition:** Inheritance expresses an “is-a” relationship (a wheeled robot is a robot). Composition expresses a “has-a” relationship (an autonomous robot has a sensor module).

## 8. Engineering considerations
- Keep each class focused on a clear responsibility.
- Validate inputs at module boundaries.
- Never interpret invalid critical sensor data as a clear path.
- Separate a decision from physical actuation. Returning `TURN RIGHT` is not the same as successfully commanding motors to turn.
- A physical robot needs a hardware interface and feedback to verify motion.
- Test modules independently before testing the integrated system.

## 9. Day 05 Exercise E — Safe autonomous robot: reassessment

The submitted `AutonomusRobot` implementation was reassessed. It shows meaningful progress from the earlier attempt: it now stores the robot state, checks sensor values for finiteness, uses the correct obstacle-direction mapping, updates position by displacement, and wraps orientation into the range 0–359 degrees.

### Reassessment score

<text>This score is based on the submitted code, not on the reference implementation.</text>

| Assessment area | Score |
|---|---:|
| Class structure and robot state | 6/6 |
| Sensor storage and validation | 5/10 |
| Obstacle decision logic | 8/8 |
| Translation and rotation | 7/7 |
| Display and integration | 1/4 |
| Testing, robustness and modular design | 0/5 |
| **Total** | **27/40** |

### What is correct

- `front < threshold` correctly returns a stop decision.
- `right < threshold` correctly indicates turning left.
- `left < threshold` correctly indicates turning right.
- `np.isfinite()` detects `NaN`, positive infinity and negative infinity.
- `translation()` correctly adds displacement to the current position.
- `rotation()` correctly updates orientation using modulo 360.

### Problems to fix

1. **`display()` calls `self.decision()` without its required `readings` argument.** This raises a `TypeError`. Pass the readings to `decision()`, or store the latest decision when the readings are updated.
2. **Negative readings are not rejected.** A distance sensor cannot normally report a negative distance; validate this explicitly.
3. **Input conversion can raise an uncontrolled exception.** Non-numeric values can fail during `np.array(..., dtype=float)`. Catch and handle `TypeError` or `ValueError`.
4. **Missing sensor keys are not handled.** Accessing `readings["front"]` will raise `KeyError` if the key is absent.
5. **The code does not yet execute movement based on the decision.** It returns a command string, but does not connect that command to a movement action.
6. **The architecture is still one combined class.** The original exercise asked for separate sensor, decision and movement responsibilities, ideally composed inside the autonomous robot.
7. **No test cases are included yet.** Test normal readings, each obstacle direction, and invalid readings.

### A corrected minimum validation pattern

```python
def validate_readings(self, readings):
    required = ("front", "left", "right")

    if not all(key in readings for key in required):
        raise KeyError("A required sensor reading is missing")

    try:
        values = np.asarray(
            [readings["front"], readings["left"], readings["right"]],
            dtype=float
        )
    except (TypeError, ValueError) as error:
        raise ValueError("Sensor readings must be numeric") from error

    if not np.all(np.isfinite(values)):
        raise ValueError("Sensor readings must be finite")

    if np.any(values < 0):
        raise ValueError("Sensor distances cannot be negative")

    return values
```

Use this as a pattern to improve your own class. Do not treat invalid readings as an ordinary obstacle-free path; stop safely and report the fault.

### Updated Day 05 exercise progress

| Topic | Reviewed result |
|---|---:|
| Encapsulation — `RobotSpeed` | 9/10 |
| Inheritance — wheeled and flying robot classes | 15/15 |
| Polymorphism | Pending |
| Composition | Pending |
| Exercise E — autonomous robot reassessment | **27/40** |

The inheritance example was initially labelled Exercise A, but it implements the inheritance task. The `RobotSpeed` example implements encapsulation. Exercise E has improved from the earlier 19/40 assessment to 27/40, but still needs validation, integration and testing work.

## Next

**Day 06 — Exception handling, debugging and unit testing for robotics.**
