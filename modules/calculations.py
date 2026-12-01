# modules/calculations.py

from config import DAYS_PER_MONTH, TARIFF_JMD_PER_KWH

# -----------------------------------

# HELPER FUNCTION

# -----------------------------------

def get_appliance_values(appliance):

    """

    Read appliance information.

    Supports both the original app.py format

    and the standard lowercase format.

    """

    name = appliance.get("name", appliance.get("Appliance"))

    watts = appliance.get("watts", appliance.get("Power (Watts)"))

    hours = appliance.get("hours", appliance.get("Hours Per Day"))

    quantity = appliance.get("quantity", appliance.get("Quantity"))

    if not name:

        raise ValueError("Appliance name is required.")

    try:

        watts = float(watts)

        hours = float(hours)

        quantity = int(quantity)

    except (TypeError, ValueError):

        raise ValueError(

            "Watts, hours and quantity must be valid numbers."

        )

    if watts <= 0:

        raise ValueError("Appliance watts must be greater than zero.")

    if hours < 0 or hours > 24:

        raise ValueError("Daily usage hours must be between 0 and 24.")

    if quantity <= 0:

        raise ValueError("Appliance quantity must be greater than zero.")

    return name, watts, hours, quantity

# -----------------------------------

# CALCULATE INDIVIDUAL APPLIANCE USAGE

# -----------------------------------

def calculate_appliance_usage(appliance):

    """

    Calculate daily and monthly electricity consumption.

    Daily kWh = Watts x Hours x Quantity / 1000

    Monthly kWh = Daily kWh x Days per month

    """

    name, watts, hours, quantity = get_appliance_values(appliance)

    daily_kwh = (watts * hours * quantity) / 1000

    monthly_kwh = daily_kwh * DAYS_PER_MONTH

    result = appliance.copy()

    result.update({

        "name": name,

        "watts": watts,

        "hours": hours,

        "quantity": quantity,

        # Standard lowercase keys

        "daily_kwh": round(daily_kwh, 2),

        "monthly_kwh": round(monthly_kwh, 2),

        # Keys used by the tests and recommendations

        "Daily Usage (kWh)": round(daily_kwh, 2),

        "Monthly Usage (kWh)": round(monthly_kwh, 2)

    })

    return result

# -----------------------------------

# CALCULATE TOTAL HOUSEHOLD USAGE

# -----------------------------------

def calculate_household_totals(appliances):

    """

    Calculate total daily and monthly household usage.

    """

    if not isinstance(appliances, list):

        raise ValueError("Appliances must be provided as a list.")

    calculated_appliances = []

    for appliance in appliances:

        calculated = calculate_appliance_usage(appliance)

        calculated_appliances.append(calculated)

    total_daily_kwh = sum(

        item["daily_kwh"] for item in calculated_appliances

    )

    total_monthly_kwh = sum(

        item["monthly_kwh"] for item in calculated_appliances

    )

    return {

        "appliances": calculated_appliances,

        "total_daily_kwh": round(total_daily_kwh, 2),

        "total_monthly_kwh": round(total_monthly_kwh, 2)

    }

# -----------------------------------

# ESTIMATE ELECTRICITY COST

# -----------------------------------

def estimate_cost(monthly_kwh, tariff=None):

    """

    Estimate monthly electricity cost.

    Estimated Cost = Monthly kWh x Tariff

    The default tariff is a fictional demonstration rate,

    not an official JPS electricity rate.

    """

    if tariff is None:

        tariff = TARIFF_JMD_PER_KWH

    try:

        monthly_kwh = float(monthly_kwh)

        tariff = float(tariff)

    except (TypeError, ValueError):

        raise ValueError("Usage and tariff must be valid numbers.")

    if monthly_kwh < 0:

        raise ValueError("Monthly kWh cannot be negative.")

    if tariff < 0:

        raise ValueError("Tariff cannot be negative.")

    estimated_cost = monthly_kwh * tariff

    return round(estimated_cost, 2)