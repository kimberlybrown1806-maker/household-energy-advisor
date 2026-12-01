import unittest

from modules.what_if import simulate_usage_reduction

class TestWhatIf(unittest.TestCase):

    def setUp(self):

        self.appliances = [

            {

                "Appliance": "Air Conditioner",

                "Power (Watts)": 1500,

                "Hours Per Day": 8,

                "Quantity": 1

            }

        ]

    def test_reduction_saves_energy(self):

        result = simulate_usage_reduction(

            self.appliances, "Air Conditioner", 2

        )

        self.assertEqual(result["monthly_kwh_saved"], 90.0)

    def test_original_data_unchanged(self):

        original = self.appliances[0]["Hours Per Day"]

        simulate_usage_reduction(

            self.appliances, "Air Conditioner", 2

        )

        self.assertEqual(

            self.appliances[0]["Hours Per Day"], original

        )

    def test_reduction_too_large(self):

        with self.assertRaises(ValueError):

            simulate_usage_reduction(

                self.appliances, "Air Conditioner", 10

            )

    def test_unknown_appliance(self):

        with self.assertRaises(ValueError):

            simulate_usage_reduction(

                self.appliances, "Microwave", 2

            )

if __name__ == "__main__":

    unittest.main()