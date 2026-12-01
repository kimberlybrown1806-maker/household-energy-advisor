# modules/recommendations.py

from config import BASELINE_TIPS, RECOMMENDATION_RULES, TOP_APPLIANCES

from modules.calculations import calculate_household_totals

def get_baseline_tips():

    """Return the general energy-saving tips."""

    return BASELINE_TIPS.copy()

def get_personalized_recommendations(appliances):

    """

    Identify the highest-consuming appliances and

    provide relevant energy-saving recommendations.

    """

    household = calculate_household_totals(appliances)

    ranked_appliances = sorted(

        household["appliances"],

        key=lambda item: item["Monthly Usage (kWh)"],

        reverse=True

    )

    recommendations = []

    for appliance in ranked_appliances[:TOP_APPLIANCES]:

        appliance_name = appliance["Appliance"]

        search_name = appliance_name.lower()

        matched_tips = []

        for keyword, tips in RECOMMENDATION_RULES.items():

            if keyword in search_name:

                matched_tips.extend(tips)

        if not matched_tips:

            matched_tips = [

                "Reduce unnecessary operating hours.",

                "Switch off the appliance when it is not needed."

            ]

        recommendations.append({

            "appliance": appliance_name,

            "monthly_kwh": appliance["Monthly Usage (kWh)"],

            "tips": list(dict.fromkeys(matched_tips))

        })

    return recommendations