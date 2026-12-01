# config.py

# -----------------------------------

# HOUSEHOLD ENERGY ADVISOR SETTINGS

# -----------------------------------

# Number of days used for monthly estimates

DAYS_PER_MONTH = 30

# Demonstration electricity tariff.

# This is fictional and is NOT an official JPS rate.

TARIFF_JMD_PER_KWH = 50.00

CURRENCY = "JMD"

# Number of highest-consuming appliances to identify

TOP_APPLIANCES = 5

# -----------------------------------

# GENERAL ENERGY-SAVING TIPS

# -----------------------------------

BASELINE_TIPS = [

    "Turn off lights when leaving a room.",

    "Use LED bulbs instead of traditional bulbs.",

    "Unplug chargers and electronics when not in use.",

    "Avoid leaving appliances running unnecessarily.",

    "Use natural ventilation when weather permits.",

    "Wash full loads of clothes where practical.",

    "Air-dry clothes instead of using an electric dryer.",

    "Keep refrigerator doors closed as much as possible.",

    "Clean air-conditioner filters regularly.",

    "Use energy-efficient appliances where possible."

]

# -----------------------------------

# PERSONALIZED RECOMMENDATION RULES

# -----------------------------------

RECOMMENDATION_RULES = {

    "air conditioner": [

        "Set the air conditioner to approximately 25–26°C where comfortable.",

        "Reduce unnecessary air-conditioning hours.",

        "Clean air-conditioner filters regularly."

    ],

    "aircon": [

        "Reduce unnecessary air-conditioning hours.",

        "Use a fan to support cooling where practical."

    ],

    "refrigerator": [

        "Keep the refrigerator door closed.",

        "Check the door seals regularly.",

        "Allow proper ventilation around the refrigerator."

    ],

    "fridge": [

        "Avoid opening the refrigerator door unnecessarily.",

        "Check the refrigerator door seals."

    ],

    "television": [

        "Turn off the television when nobody is watching.",

        "Avoid leaving the television on standby unnecessarily."

    ],

    "tv": [

        "Turn off the television when it is not being used."

    ],

    "washing machine": [

        "Wash full loads where practical.",

        "Use cold-water cycles for everyday laundry where appropriate."

    ],

    "washer": [

        "Avoid running unnecessary washing cycles.",

        "Wash full loads where practical."

    ],

    "dryer": [

        "Air-dry clothes where weather and circumstances permit.",

        "Avoid running the dryer for longer than necessary."

    ],

    "light": [

        "Turn off unused lights.",

        "Use energy-efficient LED bulbs."

    ],

    "bulb": [

        "Replace traditional bulbs with LED bulbs."

    ],

    "water heater": [

        "Reduce unnecessary water-heater operating time.",

        "Use a timer where appropriate."

    ],

    "fan": [

        "Turn off fans when rooms are not occupied."

    ],

    "computer": [

        "Enable sleep mode when the computer is not being used.",

        "Turn off the computer when it is not needed."

    ],

    "laptop": [

        "Use power-saving settings.",

        "Disconnect the charger when charging is complete, where appropriate."

    ]

}