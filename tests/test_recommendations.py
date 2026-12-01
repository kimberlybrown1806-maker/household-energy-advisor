import unittest

from modules.recommendations import (

    get_baseline_tips,

    get_personalized_recommendations

)

class TestRecommendations(unittest.TestCase):

    def setUp(self):

        self.appliances = [

            {

                "Appliance": "Air Conditioner",

                "Power (Watts)": 1500,

                "Hours Per Day": 8,

                "Quantity": 1

            },

            {

                "Appliance": "Television",

                "Power (Watts)": 100,

                "Hours Per Day": 3,

                "Quantity": 1

            }

        ]

    def test_baseline_tips(self):

        tips = get_baseline_tips()

        self.assertGreaterEqual(len(tips), 10)

    def test_recommendations_exist(self):

        results = get_personalized_recommendations(self.appliances)

        self.assertGreater(len(results), 0)

    def test_highest_user_first(self):

        results = get_personalized_recommendations(self.appliances)

        self.assertEqual(results[0]["appliance"], "Air Conditioner")

    def test_recommendations_have_tips(self):

        results = get_personalized_recommendations(self.appliances)

        for item in results:

            self.assertGreater(len(item["tips"]), 0)

if __name__ == "__main__":

    unittest.main()

