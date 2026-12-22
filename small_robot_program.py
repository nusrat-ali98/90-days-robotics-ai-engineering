import numpy as np

class Sensors:
    def __init__(self):
        self.reading = {
            "front" : 0,
            "right" : 0,
            "left" : 0

        }

    def update(self, front, left, right):
        self.reading["front"] = front
        self.reading["right"] = right
        self.reading["left"] = left

    def get_reading(self):
        return self.reading


class RobotObstacleDetection:
    def __init__(self, threshold=30):
        self.threshold = threshold

    def decide(self, reading):
        front = reading["front"]
        left = reading["left"]
        right = reading["right"]

        value = np.array([front, left, right], dtype="float64")
        if not np.all(np.isfinite(value)):
            return "Stop, Invalid Sensor Data "
        if front < self.threshold:
            return "Stop"
        elif left < self.threshold:
            return "Move left"
        elif right < self.threshold:
            return "Move right"
        else:
            return "Move forward"

class RobotMovement:
    def __init__(self, x = 0, y = 0 , orientation = 0):
        self.x = x
        self.y = y
        self.orientation = orientation

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def rotate(self, angle):
        self.orientation += (self.orientation + angle) % 360

    def display(self):
        print("Move " , self.x, self.y)
        print("Angle" , self.orientation)

robot_sensors = Sensors()
obstacle_detection = RobotObstacleDetection()
robot_movement = RobotMovement()

robot_sensors.update(39,20,60)
decision = obstacle_detection.decide(robot_sensors.get_reading())
print(decision)

if decision == "Move forward":
    robot_movement.move(1, 0)

elif decision == "Move right":
    robot_movement.rotate(-90)
elif decision == "Move left":
    robot_movement.rotate(90)
elif decision == "Stop":
    print("Stop")
robot_movement.display()