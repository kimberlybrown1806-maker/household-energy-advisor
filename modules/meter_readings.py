# modules/meter_readings.py

import pandas as pd

def load_meter_readings(file):

    """

    Load meter readings from a CSV file.

    Required columns:

    date

    meter_reading

    """

    try:

        data = pd.read_csv(file)

    except Exception as error:

        raise ValueError(f"Unable to read CSV file: {error}")

    required_columns = {"date", "meter_reading"}

    if not required_columns.issubset(data.columns):

        raise ValueError(

            "CSV must contain date and meter_reading columns."

        )

    if data.empty:

        raise ValueError("The CSV file contains no meter readings.")

    data["date"] = pd.to_datetime(data["date"], errors="coerce")

    data["meter_reading"] = pd.to_numeric(

        data["meter_reading"], errors="coerce"

    )

    if data["date"].isna().any():

        raise ValueError("Invalid or missing dates found.")

    if data["meter_reading"].isna().any():

        raise ValueError("Invalid or missing meter readings found.")

    if (data["meter_reading"] < 0).any():

        raise ValueError("Meter readings cannot be negative.")

    data = data.sort_values("date").reset_index(drop=True)

    if data["date"].duplicated().any():

        raise ValueError("Duplicate meter reading dates found.")

    if len(data) < 2:

        raise ValueError("At least two readings are required.")

    differences = data["meter_reading"].diff()

    if (differences.dropna() < 0).any():

        raise ValueError(

            "Meter readings cannot decrease between readings."

        )

    data["consumption_kwh"] = differences

    return data

def calculate_meter_trend(data):

    """Calculate a simple summary of meter consumption trends."""

    if "consumption_kwh" not in data.columns:

        raise ValueError("Consumption data is missing.")

    consumption = data["consumption_kwh"].dropna()

    if consumption.empty:

        raise ValueError("Not enough readings to calculate a trend.")

    average = consumption.mean()

    if len(consumption) >= 2:

        if consumption.iloc[-1] > consumption.iloc[0]:

            trend = "Increasing"

        elif consumption.iloc[-1] < consumption.iloc[0]:

            trend = "Decreasing"

        else:

            trend = "Stable"

    else:

        trend = "Insufficient data"

    return {

        "total_consumption_kwh": round(consumption.sum(), 2),

        "average_consumption_kwh": round(average, 2),

        "trend": trend

    }