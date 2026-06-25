"""Geometry calculations."""

from math import pi


def circle_area(radius: float) -> float:
    """Calculate the area of a circle.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return pi * radius**2


def rectangle_area(width: float, height: float) -> float:
    """Calculate the area of a rectangle.

    Raises:
        ValueError: If width or height is negative.
    """
    if width < 0 or height < 0:
        raise ValueError("Width and height cannot be negative")
    return width * height


def triangle_area(base: float, height: float) -> float:
    """Calculate the area of a triangle.

    Raises:
        ValueError: If base or height is negative.
    """
    if base < 0 or height < 0:
        raise ValueError("Base and height cannot be negative")
    return 0.5 * base * height


def sphere_volume(radius: float) -> float:
    """Calculate the volume of a sphere.

    Raises:
        ValueError: If radius is negative.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return (4 / 3) * pi * radius**3


def cylinder_volume(radius: float, height: float) -> float:
    """Calculate the volume of a cylinder.

    Raises:
        ValueError: If radius or height is negative.
    """
    if radius < 0 or height < 0:
        raise ValueError("Radius and height cannot be negative")
    return pi * radius**2 * height
