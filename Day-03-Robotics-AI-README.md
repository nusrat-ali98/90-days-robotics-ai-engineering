# Day 03 — Python Functions, Loops, and Sensor Processing

## Learning objectives
- Write reusable functions.
- Process sensor readings with loops.
- Count obstacle detections.
- Implement threshold-based robot decisions.
- Organize sensor logic in a Python class.
- Recognize limitations of simple rule-based controllers.

## 1. Functions — calculating distance

```python
import numpy as np

def calculate_distance(x, y):
    position = np.array([x, y], dtype=float)
    return np.linalg.norm(position)

print(calculate_distance(3, 4))  # 5.0
```

This calculates distance from the origin:

\[
d = \sqrt{x^2+y^2}
\]

For two arbitrary points:

```python
def distance_between_points(x1, y1, x2, y2):
    return np.linalg.norm(
        np.array([x2 - x1, y2 - y1], dtype=float)
    )
```

## 2. Loops — processing sensor readings

```python
def obstacle_detector(sensor_readings):
    count = 0
    for distance in sensor_readings:
        if distance < 30:
            count += 1
    return count

sensor_readings = [10, 25, 40, 15, 60, 20]
print("Total obstacles detected:", obstacle_detector(sensor_readings))
```

Expected result: `4`.

## 3. Rule-based decisions

```python
def robot_decision(distance):
    if distance < 20:
        return "STOP"
    elif 20 <= distance < 40:
        return "SLOW DOWN"
    else:
        return "MOVE FORWARD"

for reading in [15, 30, 50]:
    print(reading, robot_decision(reading))
```

| Distance | Decision |
|---:|---|
| 15 | STOP |
| 30 | SLOW DOWN |
| 50 | MOVE FORWARD |

Boundary values matter: 20 belongs to `SLOW DOWN`; 40 belongs to `MOVE FORWARD`.

## 4. Multiple sensor decisions

Sensor order: `[front, left, right]`.

```python
def robot_decision(sensors):
    if sensors[0] < 30:
        return "STOP"
    elif sensors[1] < 30:
        return "TURN RIGHT"
    elif sensors[2] < 30:
        return "TURN LEFT"
    else:
        return "MOVE FORWARD"

tests = [
    [30, 20, 60],
    [10, 40, 15],
    [60, 50, 40]
]

for readings in tests:
    print(readings, "->", robot_decision(readings))
```

The order of `if`/`elif` establishes priority. If both front and left detect an obstacle, the front condition wins.

## 5. Object-oriented sensor controller

```python
import numpy as np

class RobotController:

    def __init__(self, name, forward=0, left=0, right=0):
        self.name = name
        self.sensors = np.array([forward, left, right], dtype=float)

    def update_sensors(self, forward, left, right):
        self.sensors = np.array([forward, left, right], dtype=float)

    def robot_decision(self):
        if self.sensors[0] < 30:
            return "STOP"
        elif self.sensors[1] < 30:
            return "TURN RIGHT"
        elif self.sensors[2] < 30:
            return "TURN LEFT"
        else:
            return "MOVE FORWARD"

    def show_display(self):
        print("Robot:", self.name)
        print("Front sensor:", self.sensors[0])
        print("Left sensor:", self.sensors[1])
        print("Right sensor:", self.sensors[2])
        print("Decision:", self.robot_decision())


robot = RobotController("Robo-01")
robot.update_sensors(50, 20, 60)
robot.show_display()

robot.update_sensors(15, 50, 60)
robot.show_display()

robot.update_sensors(50, 60, 50)
robot.show_display()
```

## 6. Engineering notes and limitations

This is a learning controller, not a complete safety-certified navigation system.

- **Priority:** The first matching `if`/`elif` condition determines the decision. Multiple obstacles may be hidden by that priority.
- **Sensor validity:** Real readings can be missing, invalid, stale, or noisy.
- **NaN:** `np.nan < 30` evaluates to `False`. Without validation, an invalid reading could be mistaken for a clear path.
- **Safety:** A real robot should define safe behavior for invalid or conflicting data, consider braking distance and speed, and use appropriate filtering or sensor fusion.
- **Naming:** Descriptive names such as `sensor_readings` are clearer than reusing `x`.

A basic validity check:

```python
def readings_are_valid(sensors):
    values = np.asarray(sensors, dtype=float)
    return values.shape == (3,) and np.all(np.isfinite(values))
```

## Day 03 progress

Topics practised: functions, loops, Euclidean distance, threshold logic, multiple sensors, and a class-based robot controller. The exercises were reviewed and the reference implementations above consolidate the corrected versions.

## Next

**Day 04 — Python data structures, sensor streams, and robust data handling for robotics.**
