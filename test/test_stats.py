import unittest

from src.stats import (
    contingency_max,
    cost_per_cuft,
    max_operating_depth,
    total_cuft,
    total_oxygen,
)


class test_costpercuft(unittest.TestCase):
    def test_costpercuft(self):
        total_cost = cost_per_cuft(80, 100) #80 cuft bank tank, $100 to fill the tank
        self.assertEqual(total_cost, 1.25)

class test_contingencymax(unittest.TestCase):
    def test_contingencymax(self):
        cont_depth = contingency_max(32)
        self.assertEqual(cont_depth, 132)

class test_maxoperatingdepth(unittest.TestCase):
    def test_maxoperatingdepth(self):
        max_depth = max_operating_depth(32)
        self.assertEqual(max_depth, 111)

class test_totalcuft(unittest.TestCase):
    def test_totalcuft(self):
        cuft = total_cuft(total_oxygen(32, 2400), 2400, 80)
        self.assertEqual(float(format(cuft,'.2f')), 11.13)

class test_totaloxygen(unittest.TestCase):
    def test_totaloxygen(self):
        oxygen_added = total_oxygen(32, 2400)
        self.assertEqual(oxygen_added, 334)

if __name__ == "__main__":
    unittest.main()
