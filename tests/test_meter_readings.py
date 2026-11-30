import unittest

from io import StringIO

from modules.meter_readings import (

    load_meter_readings,

    calculate_meter_trend

)

class TestMeterReadings(unittest.TestCase):

    def setUp(self):

        self.csv_data = StringIO(

            "date,meter_reading\n"

            "2026-07-01,1000\n"

            "2026-08-01,1300\n"

            "2026-09-01,1650\n"

        )

    def test_csv_loads(self):

        result = load_meter_readings(self.csv_data)

        self.assertEqual(len(result), 3)

    def test_consumption_calculated(self):

        self.csv_data.seek(0)

        result = load_meter_readings(self.csv_data)

        self.assertEqual(result["consumption_kwh"].iloc[1], 300)

    def test_trend_summary(self):

        self.csv_data.seek(0)

        data = load_meter_readings(self.csv_data)

        result = calculate_meter_trend(data)

        self.assertEqual(result["total_consumption_kwh"], 650)

    def test_missing_column(self):

        invalid_csv = StringIO("date,usage\n2026-07-01,1000")

        with self.assertRaises(ValueError):

            load_meter_readings(invalid_csv)

if __name__ == "__main__":

    unittest.main()