import math


class IShape:
    def calculate_area(self) -> float:
        raise NotImplementedError

    def calculate_volume(self) -> float:
        raise NotImplementedError


class Sphere(IShape):
    def __init__(self, radius: float):
        self.radius = radius

    def calculate_area(self) -> float:
        return 4 * math.pi * self.radius**2

    def calculate_volume(self) -> float:
        return (4/3) * math.pi * self.radius**3


class Cylinder(IShape):
    def __init__(self, radius: float, height: float):
        self.radius = radius
        self.height = height

    def calculate_area(self) -> float:
        return 2 * math.pi * self.radius * (self.radius + self.height)

    def calculate_volume(self) -> float:
        return math.pi * self.radius**2 * self.height


class Rectangle(IShape):
    def __init__(self, length: float, width: float):
        self.length = length
        self.width = width

    def calculate_area(self) -> float:
        return self.length * self.width

    def calculate_volume(self) -> float:
        return 0.0


class Cube(IShape):
    def __init__(self, side: float):
        self.side = side

    def calculate_area(self) -> float:
        return 6 * self.side**2

    def calculate_volume(self) -> float:
        return self.side**3