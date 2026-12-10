# Day 02 — NumPy, Vectors, Matrices, and 2D Robot Transformations

## Learning objectives

- Create and manipulate NumPy arrays.
- Perform vector addition, subtraction, scalar multiplication, and norm calculations.
- Distinguish element-wise multiplication (`*`) from matrix multiplication (`@`).
- Apply a 2D rotation matrix.
- Model a robot's position and orientation.
- Calculate distance to a destination.
- Combine rotation and translation with a homogeneous transformation matrix.

## 1. NumPy vector operations

```python
import numpy as np

A = np.array([3, 4])
B = np.array([2, 5])

print("Addition:", A + B)
print("Subtraction:", A - B)
print("Scalar multiplication:", 3 * A)
print("Euclidean norm:", np.linalg.norm(A))
```

Expected output:

```text
Addition: [5 9]
Subtraction: [ 1 -1]
Scalar multiplication: [ 9 12]
Euclidean norm: 5.0
```

The Euclidean norm is `sqrt(x**2 + y**2)`. For `[3, 4]`, it equals `5`.

## 2. Robot movement using displacement vectors

A robot starts at `(2, 3)` and makes three movements: `(3, 2)`, `(1, 4)`, and `(-2, 1)`.

```python
import numpy as np

position = np.array([2, 3])
movements = [
    np.array([3, 2]),
    np.array([1, 4]),
    np.array([-2, 1])
]

for movement in movements:
    position += movement

print("Final position:", position)
```

Expected output: `[4 10]`.

## 3. Element-wise multiplication versus matrix multiplication

```python
import numpy as np

A = np.array([[2, 3], [1, 4]])
B = np.array([[5, 2], [3, 1]])

print("Element-wise multiplication:")
print(A * B)

print("Matrix multiplication:")
print(A @ B)
```

Expected output:

```text
Element-wise multiplication:
[[10  6]
 [ 3  4]]

Matrix multiplication:
[[19  7]
 [17  6]]
```

- `A * B` multiplies corresponding elements.
- `A @ B` performs matrix multiplication.
- For shapes `(m × n)` and `(n × p)`, the matrix product has shape `(m × p)`. The inner dimensions must match.

## 4. 2D rotation matrix

The 2D rotation matrix is:

\[
R(\theta)=
\begin{bmatrix}
\cos\theta & -\sin\theta\\
\sin\theta & \cos\theta
\end{bmatrix}
\]

Example: rotate `(2, 0)` counterclockwise by 90 degrees.

```python
import numpy as np

p = np.array([2, 0])
theta = np.radians(90)

R = np.array([
    [np.cos(theta), -np.sin(theta)],
    [np.sin(theta),  np.cos(theta)]
])

rotated_point = R @ p
print(rotated_point)
```

Expected output: `[0. 2.]`.

`np.radians()` converts degrees to radians because NumPy's trigonometric functions expect radians.

## 5. Robot2D class

```python
import numpy as np


class Robot2D:

    def __init__(self, x, y, orientation=0):
        self.position = np.array([x, y], dtype=float)
        self.orientation = orientation

    def move(self, displacement):
        displacement = np.array(displacement, dtype=float)
        self.position += displacement

    def rotate(self, angle):
        self.orientation = (self.orientation + angle) % 360

    def calculate_distance(self, destination):
        destination = np.array(destination, dtype=float)
        return np.linalg.norm(destination - self.position)

    def display(self):
        print("Robot position:", self.position)
        print("Robot orientation:", self.orientation, "degrees")


# Test scenario
robot = Robot2D(0, 0, 0)
robot.move([3, 4])
robot.rotate(90)

destination = [10, 10]
distance = robot.calculate_distance(destination)

robot.display()
print("Distance from destination:", distance)
```

Expected results:

```text
Robot position: [3. 4.]
Robot orientation: 90 degrees
Distance from destination: 9.219544457292887
```

Distance calculation:

\[
d=\sqrt{(10-3)^2+(10-4)^2}=\sqrt{85}\approx9.22
\]

Note: `move()` applies displacement in the global x-y frame. `rotate()` updates orientation; it does not rotate the robot's position around the origin.

## 6. Bonus — homogeneous transformation matrix

A 2D homogeneous transformation combines rotation and translation:

\[
T=
\begin{bmatrix}
\cos\theta & -\sin\theta & t_x\\
\sin\theta & \cos\theta & t_y\\
0 & 0 & 1
\end{bmatrix}
\]

Add these methods inside `Robot2D`:

```python
def transformation_matrix(self):
    theta = np.radians(self.orientation)
    c = np.cos(theta)
    s = np.sin(theta)

    T = np.array([
        [c, -s, self.position[0]],
        [s,  c, self.position[1]],
        [0,  0, 1]
    ])
    return T


def transform_point(self, point):
    homogeneous_point = np.array([point[0], point[1], 1])
    transformed_point = self.transformation_matrix() @ homogeneous_point
    return transformed_point[:2]
```

Test:

```python
print(robot.transformation_matrix())
print(robot.transform_point([1, 0]))
```

Expected output:

```text
[[ 0. -1.  3.]
 [ 1.  0.  4.]
 [ 0.  0.  1.]]

[3. 5.]
```

The local point `(1, 0)` becomes global point `(3, 5)` after rotation by 90 degrees and translation by `(3, 4)`.

## Key concepts

| Concept | Meaning |
|---|---|
| Vector | Represents position or displacement |
| `np.linalg.norm()` | Calculates Euclidean length |
| `*` | Element-wise multiplication |
| `@` | Matrix multiplication |
| Rotation matrix | Rotates a vector in 2D |
| Pose | Position and orientation together |
| Homogeneous transformation | Combines rotation and translation |

## Day 02 progress

Topics studied: NumPy arrays, vector operations, matrix multiplication, 2D rotation, robot position and orientation, Euclidean distance, and homogeneous transformations.

The exercises were practised and reviewed. The `Robot2D` implementation is a reference solution to study and reproduce independently.

## Next

**Day 03 — Python functions, loops, and sensor-data processing for robotics.**
