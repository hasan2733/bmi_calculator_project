import unittest

from bmi_core import calculate_bmi, classify


class BmiCoreTests(unittest.TestCase):
    def test_original_kg_and_inches_flow(self):
        result = calculate_bmi(70, 68)  # 70 kg, 68 in
        self.assertAlmostEqual(result.bmi, 23.46, places=2)
        self.assertEqual(result.category, "Normal weight")

    def test_metric_and_imperial_agree(self):
        metric = calculate_bmi(70, 172.72, "kg", "cm")
        imperial = calculate_bmi(154.3236, 68, "lb", "in")
        self.assertAlmostEqual(metric.bmi, imperial.bmi, places=3)

    def test_category_boundaries_have_no_gaps(self):
        self.assertEqual(classify(18.49), "Underweight")
        self.assertEqual(classify(18.5), "Normal weight")
        self.assertEqual(classify(24.95), "Normal weight")
        self.assertEqual(classify(25.0), "Overweight")
        self.assertEqual(classify(29.95), "Overweight")
        self.assertEqual(classify(30.0), "Obesity class I")
        self.assertEqual(classify(35.0), "Obesity class II")
        self.assertEqual(classify(40.0), "Obesity class III")

    def test_healthy_range(self):
        result = calculate_bmi(70, 68)
        self.assertLess(result.healthy_min_kg, 70)
        self.assertGreater(result.healthy_max_kg, 70)

    def test_invalid_inputs_raise(self):
        for weight, height in [(0, 68), (-70, 68), (70, 0), (70, -68), (70, 170)]:
            with self.assertRaises(ValueError):
                calculate_bmi(weight, height)
        with self.assertRaises(ValueError):
            calculate_bmi(70, 68, "stone", "in")


if __name__ == "__main__":
    unittest.main()
