import unittest

from modules.calculations import (

    calculate_appliance_usage,

    calculate_household_totals,

    estimate_cost

)

class TestCalculations(unittest.TestCase):

    def setUp(self):

        self.appliance = {

            "Appliance": "Air Conditioner",

            "Power (Watts)": 1200,

            "Hours Per Day": 8,

            "Quantity": 1

        }

    def test_daily_usage(self):

        result = calculate_appliance_usage(self.appliance)

        self.assertEqual(result["Daily Usage (kWh)"], 9.6)

    def test_monthly_usage(self):

        result = calculate_appliance_usage(self.appliance)

        self.assertEqual(result["Monthly Usage (kWh)"], 288.0)

    def test_household_totals(self):

        result = calculate_household_totals([self.appliance])

        self.assertEqual(result["total_daily_kwh"], 9.6)

        self.assertEqual(result["total_monthly_kwh"], 288.0)

    def test_estimated_cost(self):

        self.assertEqual(estimate_cost(288), 14400.0)

    def test_invalid_hours(self):

        invalid = self.appliance.copy()

        invalid["Hours Per Day"] = 25

        with self.assertRaises(ValueError):

            calculate_appliance_usage(invalid)

if __name__ == "__main__":

    unittest.main()