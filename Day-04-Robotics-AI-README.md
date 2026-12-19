# Day 04 — Data Structures, Sensor History, and Robust Data Processing

## Learning objectives
- Store sensor measurements in lists and dictionaries.
- Process time-stamped sensor history.
- Calculate mean, median, standard deviation, minimum, and maximum with NumPy.
- Identify invalid values such as NaN and infinity.
- Build a reusable sensor-monitoring class.

## 1. Lists — filtering sensor readings

```python
import numpy as np

readings = [45, 20, 35, 15, 60, 25, 50]
obstacles = []

for value in readings:
    if np.isfinite(value) and value < 30:
        obstacles.append(value)

print("Obstacle readings:", obstacles)
print("Obstacle count:", len(obstacles))
print("Average reading:", np.mean(readings))
```

Expected results: obstacle readings `[20, 15, 25]`, count `3`, average approximately `35.71`.

The loop variable `value` contains the current measurement, not an index into the list.

## 2. Dictionaries — named sensor measurements

```python
sensors = {
    "front_sensor": 25,
    "left_sensor": 45,
    "right_sensor": 60,
    "rear_sensor": 80
}

for key, value in sensors.items():
    print(f"{key}: {value} cm")

sensors["front_sensor"] = 50
sensors["camera_distance"] = 35

print(sensors)
```

A dictionary stores key-value pairs. Named keys make sensor data easier to read than relying on numeric positions.

## 3. Sensor history — list of dictionaries

```python
data = [
    {"time": 1, "front": 20, "left": 32, "right": 45},
    {"time": 2, "front": 30, "left": 32, "right": 45},
    {"time": 3, "front": 40, "left": 32, "right": 45},
    {"time": 4, "front": 10, "left": 32, "right": 45},
    {"time": 5, "front": 50, "left": 32, "right": 45}
]

for sample in data:
    if sample["front"] < 30:
        print("Obstacle detected at time:", sample["time"])
```

Expected output: obstacle timestamps `1` and `4`. A reading equal to 30 does not satisfy the strict `< 30` condition.

## 4. Statistical analysis with NumPy

```python
import numpy as np

readings = np.array([42, 40, 41, 39, 43, 100])

print("Mean:", np.mean(readings))
print("Median:", np.median(readings))
print("Standard deviation:", np.std(readings))
print("Minimum:", np.min(readings))
print("Maximum:", np.max(readings))
```

| Statistic | Result (approximately) |
|---|---:|
| Mean | 50.83 |
| Median | 41.50 |
| Population standard deviation | 21.91 |
| Minimum | 39 |
| Maximum | 100 |

The unusually large value 100 pulls the mean upward. The median is less sensitive to an extreme value.

Mean:

\[
\bar{x}=\frac{1}{N}\sum_{i=1}^{N}x_i
\]

For an even number of sorted values, the median is the average of the two middle values.

## 5. Detecting invalid sensor values

```python
import numpy as np

readings = np.array([40, 35, np.nan, 28, 50, np.inf])

valid_mask = np.isfinite(readings)
valid_readings = readings[valid_mask]

print("Valid readings:", valid_readings)
print("All readings valid:", np.all(valid_mask))
```

`np.isfinite()` returns `True` for finite values and `False` for NaN and infinities. Do not silently treat an invalid critical sensor reading as a clear path.

## 6. Engineering example — SensorMonitor

This reference implementation stores time-stamped readings, validates them, calculates the average valid front distance, counts front obstacles, and decides based on the latest sample.

```python
import numpy as np


class SensorMonitor:

    def __init__(self):
        self.history = []

    def add_reading(self, time, front, left, right):
        sample = {
            "time": time,
            "front": front,
            "left": left,
            "right": right
        }
        self.history.append(sample)

    def validate_readings(self):
        for sample in self.history:
            values = np.array(
                [sample["front"], sample["left"], sample["right"]],
                dtype=float
            )

            if not np.all(np.isfinite(values)):
                print("Invalid sensor data:", sample)
            else:
                print("Valid sensor data:", sample)

    def calculate_average_front(self):
        valid_front = [
            sample["front"]
            for sample in self.history
            if np.isfinite(sample["front"])
        ]

        if not valid_front:
            return None

        return float(np.mean(valid_front))

    def obstacle_count(self):
        return sum(
            1
            for sample in self.history
            if np.isfinite(sample["front"])
            and sample["front"] < 30
        )

    def robot_decision(self):
        if not self.history:
            return "STOP - NO SENSOR DATA"

        latest = self.history[-1]
        values = np.array(
            [latest["front"], latest["left"], latest["right"]],
            dtype=float
        )

        if not np.all(np.isfinite(values)):
            return "STOP - INVALID SENSOR DATA"

        if latest["front"] < 30:
            return "STOP"
        elif latest["left"] < 30:
            return "TURN RIGHT"
        elif latest["right"] < 30:
            return "TURN LEFT"
        else:
            return "MOVE FORWARD"

    def display_report(self):
        if not self.history:
            print("No sensor history available.")
            return

        latest = self.history[-1]
        print("Latest timestamp:", latest["time"])
        print("Latest readings:", latest)
        print("Average valid front distance:",
              self.calculate_average_front())
        print("Front obstacle count:", self.obstacle_count())
        print("Current decision:", self.robot_decision())


monitor = SensorMonitor()

monitor.add_reading(0, 50, 60, 70)
monitor.add_reading(1, 35, 55, 65)
monitor.add_reading(2, 20, 50, 60)
monitor.add_reading(3, np.nan, 45, 55)

monitor.validate_readings()
monitor.display_report()
```

The latest sample contains an invalid front reading, so the decision is `STOP - INVALID SENSOR DATA`.

## Engineering notes
- Lists are useful for ordered collections of measurements.
- Dictionaries make readings self-describing through named fields.
- Lists of dictionaries can represent time-stamped sensor history.
- Mean summarizes measurements but can be strongly affected by outliers.
- Median is more robust to isolated extreme values.
- Standard deviation describes spread; it does not identify the cause of an unusual reading.
- Validity checks should happen before safety-critical decisions.
- This is a learning example, not a complete safety-certified controller. A real system also needs sensor timeouts, plausibility checks, filtering, braking-distance analysis, and a defined safe state.

## Day 04 progress

| Exercise | Topic | Result |
|---|---|---:|
| A | Lists and filtering | 5/10 |
| B | Dictionaries | 15/15 |
| C | Sensor history | 13/15 |
| D | Statistical analysis | 20/20 |
| **Subtotal** | | **53/60** |

Exercise E — `AdvancedSensorMonitor` — remains to be completed and assessed separately.

## Next
**Day 05 — Object-oriented robotics, modular design, and reusable engineering components.**
