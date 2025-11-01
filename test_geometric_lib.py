import unittest
import math
from circle import area as circle_area, perimeter as circle_perimeter
from rectangle import area as rectangle_area, perimeter as rectangle_perimeter
from square import area as square_area, perimeter as square_perimeter
from triangle import area as triangle_area, perimeter as triangle_perimeter


class TestCircle(unittest.TestCase):
    """Tests for the circle module."""
    
    def test_area_positive_radius(self):
        """Test circle area with positive radius."""
        self.assertEqual(circle_area(1), math.pi)
        self.assertEqual(circle_area(2), math.pi * 4)
        self.assertEqual(circle_area(0.5), math.pi * 0.25)
    
    def test_area_zero_radius(self):
        """Test circle area with zero radius."""
        self.assertEqual(circle_area(0), 0)
    
    def test_perimeter_positive_radius(self):
        """Test circle perimeter with positive radius."""
        self.assertEqual(circle_perimeter(1), 2 * math.pi)
        self.assertEqual(circle_perimeter(2), 4 * math.pi)
        self.assertEqual(circle_perimeter(0.5), math.pi)
    
    def test_perimeter_zero_radius(self):
        """Test circle perimeter with zero radius."""
        self.assertEqual(circle_perimeter(0), 0)


class TestRectangle(unittest.TestCase):
    """Tests for the rectangle module."""
    
    def test_area_positive_sides(self):
        """Test rectangle area with positive sides."""
        self.assertEqual(rectangle_area(1, 1), 1)
        self.assertEqual(rectangle_area(2, 3), 6)
        self.assertEqual(rectangle_area(5, 4), 20)
    
    def test_area_zero_side(self):
        """Test rectangle area with zero side."""
        self.assertEqual(rectangle_area(0, 5), 0)
        self.assertEqual(rectangle_area(5, 0), 0)
    
    def test_perimeter_positive_sides(self):
        """Test rectangle perimeter with positive sides."""
        self.assertEqual(rectangle_perimeter(1, 1), 4)
        self.assertEqual(rectangle_perimeter(2, 3), 10)
        self.assertEqual(rectangle_perimeter(5, 4), 18)
    
    def test_perimeter_zero_side(self):
        """Test rectangle perimeter with zero side."""
        self.assertEqual(rectangle_perimeter(0, 5), 10)
        self.assertEqual(rectangle_perimeter(5, 0), 10)


class TestSquare(unittest.TestCase):
    """Tests for the square module."""
    
    def test_area_positive_side(self):
        """Test square area with positive side."""
        self.assertEqual(square_area(1), 1)
        self.assertEqual(square_area(2), 4)
        self.assertEqual(square_area(5), 25)
    
    def test_area_zero_side(self):
        """Test square area with zero side."""
        self.assertEqual(square_area(0), 0)
    
    def test_perimeter_positive_side(self):
        """Test square perimeter with positive side."""
        self.assertEqual(square_perimeter(1), 4)
        self.assertEqual(square_perimeter(2), 8)
        self.assertEqual(square_perimeter(5), 20)
    
    def test_perimeter_zero_side(self):
        """Test square perimeter with zero side."""
        self.assertEqual(square_perimeter(0), 0)


class TestTriangle(unittest.TestCase):
    """Tests for the triangle module."""
    
    def test_area_positive_values(self):
        """Test triangle area with positive values."""
        self.assertEqual(triangle_area(2, 3), 3)
        self.assertEqual(triangle_area(4, 5), 10)
        self.assertEqual(triangle_area(6, 8), 24)
    
    def test_area_zero_base(self):
        """Test triangle area with zero base."""
        self.assertEqual(triangle_area(0, 5), 0)
    
    def test_area_zero_height(self):
        """Test triangle area with zero height."""
        self.assertEqual(triangle_area(5, 0), 0)
    
    def test_perimeter_positive_sides(self):
        """Test triangle perimeter with positive sides."""
        self.assertEqual(triangle_perimeter(1, 1, 1), 3)
        self.assertEqual(triangle_perimeter(3, 4, 5), 12)
        self.assertEqual(triangle_perimeter(5, 6, 7), 18)
    
    def test_perimeter_zero_side(self):
        """Test triangle perimeter with zero side."""
        self.assertEqual(triangle_perimeter(0, 2, 3), 5)
        self.assertEqual(triangle_perimeter(2, 0, 3), 5)
        self.assertEqual(triangle_perimeter(2, 3, 0), 5)

