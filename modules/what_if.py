# modules/what_if.py

def simulate_usage_reduction(appliances, appliance_name, hours_reduction):

    """

    Simulate reducing the daily operating hours of an appliance.

    Returns the original and revised household energy usage,

    along with the estimated monthly energy savings.

    """

    if hours_reduction <= 0:

        raise ValueError("Hours reduction must be greater than zero.")

    if not appliances:

        raise ValueError("No appliances were provided.")

    original_appliances = [item.copy() for item in appliances]

    revised_appliances = [item.copy() for item in appliances]

    appliance_found = False

    for appliance in revised_appliances:

        name = appliance.get("Appliance", appliance.get("name"))

        if name.lower() == appliance_name.lower():

            appliance_found = True

            if "Hours Per Day" in appliance:

                hours_key = "Hours Per Day"

            else:

                hours_key = "hours"

            current_hours = float(appliance[hours_key])

            if hours_reduction > current_hours:

                raise ValueError(

                    "The reduction cannot be greater than "

                    "the appliance's current daily usage."

                )

            appliance[hours_key] = current_hours - hours_reduction

            break

    if not appliance_found:

        raise ValueError("Appliance was not found.")

    def calculate_totals(appliance_list):

        daily_total = 0

        for appliance in appliance_list:

            watts = float(

                appliance.get("Power (Watts)", appliance.get("watts"))

            )

            hours = float(

                appliance.get("Hours Per Day", appliance.get("hours"))

            )

            quantity = int(appliance.get("Quantity", appliance.get("quantity")))

            daily_total += (watts * hours * quantity) / 1000

        monthly_total = daily_total * 30

        return {

            "daily_kwh": daily_total,

            "monthly_kwh": monthly_total

        }

    original_totals = calculate_totals(original_appliances)

    revised_totals = calculate_totals(revised_appliances)

    monthly_kwh_saved = (

        original_totals["monthly_kwh"]

        - revised_totals["monthly_kwh"]

    )

    return {

        "original_totals": original_totals,

        "revised_totals": revised_totals,

        "revised_appliances": revised_appliances,

        "monthly_kwh_saved": monthly_kwh_saved

    }