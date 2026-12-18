"""Geometry and math functions for the Geometry Game."""


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def falls_in_rectangle(self, lowleft, upright):
        """Check if the point falls within the given rectangle."""
        if (self.x > lowleft.x and self.x < upright.x) & (self.y > lowleft.y and self.y < upright.y):
            return True
        else:
            return False

    def distance(self, x, y):
        return ((self.x - x) ** 2 + (self.y - y) ** 2) ** 0.5

    def distance_from_point(self, point):
        return self.distance(point.x, point.y)

class Rectangle:
    def __init__(self, lowleft_point, upright_point):
        """Initialize a rectangle with the given low-left and upright points."""
        self.lowleft = lowleft_point
        self.upright = upright_point

    def area(self):
        """Compute the area of the rectangle."""
        width = self.upright.x - self.lowleft.x
        height = self.upright.y - self.lowleft.y
        return width * height