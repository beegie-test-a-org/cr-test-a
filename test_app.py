import math
import sys
import unittest

from app import add


class AddTests(unittest.TestCase):
    def test_finite_float_sum(self):
        self.assertEqual(add(sys.float_info.max, 0.0), sys.float_info.max)
        self.assertEqual(add(2, 0.5), 2.5)

    def test_large_integer_sum_stays_exact(self):
        large = 10**400
        self.assertEqual(add(large, large), 2 * large)

    def test_float_overflow_raises(self):
        largest = sys.float_info.max
        for a, b in ((largest, largest), (-largest, -largest), (int(largest), largest)):
            with self.subTest(a=a, b=b):
                with self.assertRaises(OverflowError):
                    add(a, b)

    def test_explicit_infinity_and_nan_keep_normal_semantics(self):
        self.assertEqual(add(math.inf, 1), math.inf)
        self.assertTrue(math.isnan(add(math.inf, -math.inf)))
