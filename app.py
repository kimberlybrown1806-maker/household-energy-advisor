import streamlit as st
import pandas as pd
import plotly.express as px
import base64
import re
from datetime import datetime
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    pdfplumber = None

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Household Energy Advisor",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load the background image. A built-in SVG fallback keeps the app running
# even if background.svg has not been copied into the project folder.
background_path = Path(__file__).parent / "background.svg"
if background_path.exists():
    background_bytes = background_path.read_bytes()
else:
    fallback_background = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 900'>
    <defs><linearGradient id='bg' x1='0' y1='0' x2='1' y2='1'>
    <stop offset='0%' stop-color='#061b1b'/><stop offset='55%' stop-color='#003c3b'/>
    <stop offset='100%' stop-color='#020d10'/></linearGradient></defs>
    <rect width='1600' height='900' fill='url(#bg)'/>
    <path d='M1040 -30 L950 180 L1040 205 L870 480 L980 510 L800 930'
    fill='none' stroke='#8afcff' stroke-width='5' opacity='.7'/></svg>"""
    background_bytes = fallback_background.encode('utf-8')

encoded_background = base64.b64encode(background_bytes).decode('utf-8')

# -----------------------------------
# CUSTOM DESIGN
# -----------------------------------

st.markdown(f"""
<style>

/* ===== GLOBAL APPLICATION BACKGROUND ===== */
.stApp {{
    background-image:
        linear-gradient(rgba(0, 20, 20, 0.48), rgba(0, 15, 18, 0.62)),
        url("data:image/svg+xml;base64,{encoded_background}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    background-repeat: no-repeat;
}}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"] {{
    background: transparent !important;
}}

/* ===== SIDEBAR ===== */
[data-testid="stSidebar"] {{
    background: rgba(2, 35, 33, 0.96) !important;
    border-right: 1px solid rgba(0, 220, 180, 0.4);
}}

[data-testid="stSidebar"] * {{
    color: #effffb !important;
}}

/* ===== GENERAL TEXT ON THE DARK BACKGROUND ===== */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stApp h6,
.stApp p,
.stApp li,
.stApp label,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] span,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] * {{
    color: #f2fffc !important;
}}

/* Captions remain bright enough to read */
.stApp small,
.stApp [data-testid="stCaptionContainer"] * {{
    color: #d4e9e4 !important;
}}

/* ===== TEXT INPUTS: DARK TEXT ON WHITE INPUT SURFACES ===== */
.stApp input,
.stApp textarea,
.stApp [data-baseweb="input"] input,
.stApp [data-baseweb="textarea"] textarea {{
    background-color: #ffffff !important;
    color: #102a2a !important;
    -webkit-text-fill-color: #102a2a !important;
    caret-color: #087f5b !important;
    border-color: #8da9a3 !important;
}}

.stApp input::placeholder,
.stApp textarea::placeholder {{
    color: #647b78 !important;
    -webkit-text-fill-color: #647b78 !important;
    opacity: 1 !important;
}}

/* Number-input +/- controls */
.stApp [data-testid="stNumberInput"] button {{
    background: #edf7f3 !important;
    color: #075e50 !important;
}}
.stApp [data-testid="stNumberInput"] button *,
.stApp [data-testid="stNumberInput"] button svg {{
    color: #075e50 !important;
    fill: #075e50 !important;
    stroke: #075e50 !important;
}}

/* Select boxes: dark selected text on white */
.stApp [data-baseweb="select"] > div {{
    background: #ffffff !important;
    border-color: #8da9a3 !important;
}}
.stApp [data-baseweb="select"] *,
.stApp [data-baseweb="select"] input {{
    color: #102a2a !important;
    -webkit-text-fill-color: #102a2a !important;
}}
.stApp [role="listbox"],
.stApp [role="option"] {{
    background: #ffffff !important;
    color: #102a2a !important;
}}

/* ===== STREAMLIT ALERTS: DARK SURFACE + WHITE TEXT ===== */
.stApp [data-testid="stAlert"],
.stApp [data-testid="stAlert"] > div,
.stApp [data-testid="stAlert"] [role="alert"],
.stApp div[role="alert"] {{
    background: rgba(4, 48, 45, 0.97) !important;
    color: #ffffff !important;
    border: 1px solid rgba(0, 220, 180, 0.42) !important;
    border-radius: 12px !important;
}}

.stApp [data-testid="stAlert"] *,
.stApp [data-testid="stAlert"] p,
.stApp [data-testid="stAlert"] span,
.stApp [data-testid="stAlert"] li,
.stApp div[role="alert"] * {{
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}}

/* ===== EXPANDERS AND BORDERED CONTAINERS ===== */
.stApp [data-testid="stExpander"] {{
    background: rgba(4, 48, 45, 0.90) !important;
    border: 1px solid rgba(0, 220, 180, 0.32) !important;
    border-radius: 12px !important;
}}
.stApp [data-testid="stExpander"] summary,
.stApp [data-testid="stExpander"] summary *,
.stApp [data-testid="stExpander"] [data-testid="stMarkdownContainer"] *,
.stApp [data-testid="stVerticalBlockBorderWrapper"] {{
    color: #ffffff !important;
}}

/* ===== METRIC CARDS ===== */
.stApp [data-testid="stMetric"] {{
    background: rgba(4, 48, 45, 0.90) !important;
    border: 1px solid rgba(0, 220, 180, 0.30) !important;
    border-radius: 14px !important;
    padding: 15px !important;
}}
.stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricLabel"] *,
.stApp [data-testid="stMetricValue"],
.stApp [data-testid="stMetricValue"] * {{
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}}

/* Metric delta badges, such as "Illustrative data".
   Hide Streamlit's delta icon to prevent it appearing as a white square. */
.stApp [data-testid="stMetricDelta"] {{
    background: rgba(8, 127, 91, 0.42) !important;
    border: 1px solid rgba(127, 255, 212, 0.45) !important;
    border-radius: 999px !important;
    padding: 5px 10px !important;
    width: fit-content !important;
}}
.stApp [data-testid="stMetricDelta"] svg {{
    display: none !important;
}}
.stApp [data-testid="stMetricDelta"] *,
.stApp [data-testid="stMetricDelta"] {{
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}}

/* Supporting caption below the overview cards */
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stCaptionContainer"] * {{
    color: #e0f5ef !important;
    -webkit-text-fill-color: #e0f5ef !important;
}}

/* ===== DATA TABLES ===== */
.stApp [data-testid="stDataFrame"],
.stApp [data-testid="stTable"] {{
    background: #ffffff !important;
    border-radius: 10px !important;
}}

/* ===== ENERGY INSIGHT CARDS ===== */
.energy-insight-card {{
    background: rgba(4, 48, 45, 0.96) !important;
    border: 1px solid rgba(0, 220, 180, 0.40);
    border-radius: 14px;
    padding: 20px;
    min-height: 145px;
    margin-bottom: 10px;
}}
.energy-insight-card h4 {{
    color: #7fffd4 !important;
    margin-top: 0;
    margin-bottom: 15px;
}}
.energy-insight-card p {{
    color: #ffffff !important;
    font-size: 16px;
    line-height: 1.6;
}}

/* ===== PROTOTYPE BANNER ===== */
.prototype-banner {{
    background: rgba(4, 48, 45, 0.94) !important;
    border: 1px solid rgba(0, 220, 180, 0.35);
    border-radius: 10px;
    color: #ffffff !important;
    padding: 12px 16px;
    margin-bottom: 20px;
}}

/* ===== BUTTONS ===== */
.stApp .stButton > button,
.stApp .stFormSubmitButton > button {{
    background: #087f5b !important;
    color: #ffffff !important;
    border: 1px solid #12a879 !important;
    border-radius: 10px !important;
}}
.stApp .stButton > button *,
.stApp .stFormSubmitButton > button * {{
    color: #ffffff !important;
}}
.stApp .stButton > button:hover,
.stApp .stFormSubmitButton > button:hover {{
    background: #06a66d !important;
    color: #ffffff !important;
}}

/* ===== RADIO BUTTONS, CHECKBOXES AND SLIDERS ===== */
.stApp [data-testid="stRadio"] label,
.stApp [data-testid="stCheckbox"] label,
.stApp [data-testid="stSlider"] label,
.stApp [data-testid="stSlider"] [data-testid="stMarkdownContainer"] * {{
    color: #ffffff !important;
}}

/* ===== CHAT ASSISTANT ===== */
.stApp [data-testid="stChatMessage"] {{
    background: rgba(4, 48, 45, 0.88) !important;
    border: 1px solid rgba(0, 220, 180, 0.25) !important;
    border-radius: 12px !important;
}}
.stApp [data-testid="stChatMessage"] *,
.stApp [data-testid="stChatInput"] label {{
    color: #ffffff !important;
}}

/* Chat input is a light field, so use dark text inside it */
.stApp [data-testid="stChatInput"] textarea {{
    background: #ffffff !important;
    color: #102a2a !important;
    -webkit-text-fill-color: #102a2a !important;
}}

/* ===== EXTRACTED PDF TEXT PREVIEW ===== */
.stApp [data-testid="stCode"] pre,
.stApp [data-testid="stCode"] code,
.stApp [data-testid="stCode"] *,
.stApp pre,
.stApp code {{
    color: #f2fffc !important;
    -webkit-text-fill-color: #f2fffc !important;
    background-color: #062f2d !important;
    opacity: 1 !important;
}}

.stApp [data-testid="stExpander"] {{
    color: #f2fffc !important;
}}

</style>
""", unsafe_allow_html=True)


# -----------------------------------
# BILL HISTORY HELPER FUNCTIONS
# -----------------------------------

def extract_pdf_text(uploaded_file):
    """Extract selectable text from every page of an uploaded PDF."""
    if pdfplumber is None:
        raise ImportError(
            "pdfplumber is not installed. Run: pip install pdfplumber"
        )

    uploaded_file.seek(0)

    pages = []
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            pages.append(page.extract_text() or "")

    return "\n".join(pages)


def find_kwh_values(text):
    """Find possible kWh values. Results must be checked by the user."""
    patterns = [
        r"(?:energy|electricity|total|consumption|usage)"
        r"[^\n]{0,50}?(\d+(?:,\d{3})*(?:\.\d+)?)\s*kwh",
        r"(\d+(?:,\d{3})*(?:\.\d+)?)\s*kwh"
    ]

    values = []

    for pattern in patterns:
        matches = re.findall(pattern, text, flags=re.IGNORECASE)
        for match in matches:
            try:
                value = float(match.replace(",", ""))
                if value > 0 and value not in values:
                    values.append(value)
            except (ValueError, AttributeError):
                continue

    return values


def find_date_range(text):
    """Try common numeric date formats and return a possible date range."""
    date_pattern = (
        r"(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})"
        r"\s*(?:to|through|-|–|—)\s*"
        r"(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})"
    )

    match = re.search(date_pattern, text, flags=re.IGNORECASE)

    if not match:
        return None, None

    date_formats = [
        "%d/%m/%Y", "%d-%m-%Y",
        "%m/%d/%Y", "%m-%d-%Y",
        "%d/%m/%y", "%d-%m-%y",
        "%m/%d/%y", "%m-%d-%y"
    ]

    parsed_dates = []

    for date_text in match.groups():
        parsed_date = None

        for date_format in date_formats:
            try:
                parsed_date = datetime.strptime(
                    date_text, date_format
                ).date()
                break
            except ValueError:
                continue

        if parsed_date is None:
            return None, None

        parsed_dates.append(parsed_date)

    return parsed_dates[0], parsed_dates[1]


# -----------------------------------
# CALCULATION SETTINGS AND SHARED HELPERS
# -----------------------------------

DAYS_PER_MONTH = 30
TARIFF_JMD_PER_KWH = 50.00  # Fictional demonstration rate, not an official JPS rate.
CURRENCY = "JMD"
TOP_APPLIANCES = 5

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
    "tv": ["Turn off the television when it is not being used."],
    "washing machine": ["Wash full loads where practical.", "Use cold-water settings where suitable."],
    "washer": ["Wash full loads where practical.", "Avoid running the machine for very small loads."],
    "dryer": ["Air-dry clothes when practical.", "Clean the lint filter regularly."],
    "water heater": ["Use the water heater only when needed.", "Reduce unnecessary hot-water use."],
    "light": ["Switch off lights in empty rooms.", "Use LED bulbs."],
    "bulb": ["Use LED bulbs.", "Switch off lights when they are not needed."],
    "fan": ["Switch off fans in unoccupied rooms.", "Use natural ventilation when comfortable."],
    "computer": ["Enable power-saving settings.", "Shut down the computer when it is not in use."],
    "laptop": ["Use power-saving settings.", "Unplug the charger when charging is complete where practical."]
}


def get_appliance_values(appliance):
    """Read appliance details from either the original app or standard keys."""
    name = appliance.get("name", appliance.get("Appliance"))
    watts = appliance.get("watts", appliance.get("Power (Watts)"))
    hours = appliance.get("hours", appliance.get("Hours Per Day"))
    quantity = appliance.get("quantity", appliance.get("Quantity"))
    if not name:
        raise ValueError("Appliance name is required.")
    try:
        watts, hours, quantity = float(watts), float(hours), int(quantity)
    except (TypeError, ValueError):
        raise ValueError("Watts, hours and quantity must be valid numbers.")
    if watts <= 0:
        raise ValueError("Appliance watts must be greater than zero.")
    if hours < 0 or hours > 24:
        raise ValueError("Daily usage hours must be between 0 and 24.")
    if quantity <= 0:
        raise ValueError("Appliance quantity must be greater than zero.")
    return name, watts, hours, quantity


def calculate_appliance_usage(appliance):
    """Calculate daily and monthly kWh for one appliance."""
    name, watts, hours, quantity = get_appliance_values(appliance)
    daily_kwh = watts * hours * quantity / 1000
    monthly_kwh = daily_kwh * DAYS_PER_MONTH
    result = appliance.copy()
    result.update({
        "name": name, "watts": watts, "hours": hours, "quantity": quantity,
        "daily_kwh": round(daily_kwh, 2),
        "monthly_kwh": round(monthly_kwh, 2),
        "Daily Usage (kWh)": round(daily_kwh, 2),
        "Monthly Usage (kWh)": round(monthly_kwh, 2)
    })
    return result


def calculate_household_totals(appliances):
    """Calculate appliance-level and total household energy usage.

    Appliance rows are rounded for display, but household totals are calculated
    from the original unrounded values to avoid accumulating rounding errors.
    """
    if not isinstance(appliances, list):
        raise ValueError("Appliances must be provided as a list.")

    calculated = [calculate_appliance_usage(item) for item in appliances]

    exact_daily_total = 0.0
    exact_monthly_total = 0.0
    for appliance in appliances:
        _name, watts, hours, quantity = get_appliance_values(appliance)
        exact_daily = watts * hours * quantity / 1000
        exact_daily_total += exact_daily
        exact_monthly_total += exact_daily * DAYS_PER_MONTH

    return {
        "appliances": calculated,
        "total_daily_kwh": round(exact_daily_total, 2),
        "total_monthly_kwh": round(exact_monthly_total, 2)
    }


def estimate_cost(monthly_kwh, tariff=None):
    """Estimate monthly cost using the app's clearly labelled fictional tariff."""
    if tariff is None:
        tariff = TARIFF_JMD_PER_KWH
    try:
        monthly_kwh, tariff = float(monthly_kwh), float(tariff)
    except (TypeError, ValueError):
        raise ValueError("Usage and tariff must be valid numbers.")
    if monthly_kwh < 0 or tariff < 0:
        raise ValueError("Usage and tariff cannot be negative.")
    return round(monthly_kwh * tariff, 2)


def get_baseline_tips():
    """Return a fresh copy of the general energy-saving tips."""
    return BASELINE_TIPS.copy()


def get_personalized_recommendations(appliances):
    """Rank the highest-consuming appliances and match them with rules-based tips."""
    household = calculate_household_totals(appliances)
    ranked = sorted(household["appliances"], key=lambda item: item["monthly_kwh"], reverse=True)
    recommendations = []
    for appliance in ranked[:TOP_APPLIANCES]:
        appliance_name = appliance["name"]
        search_name = appliance_name.lower()
        matched = []
        for keyword, tips in RECOMMENDATION_RULES.items():
            if keyword in search_name:
                matched.extend(tips)
        if not matched:
            matched = ["Reduce unnecessary operating hours.", "Switch off the appliance when it is not needed."]
        recommendations.append({
            "appliance": appliance_name,
            "monthly_kwh": appliance["monthly_kwh"],
            "tips": list(dict.fromkeys(matched))
        })
    return recommendations


# -----------------------------------
# METER-READING HELPERS FOR BILL HISTORY
# -----------------------------------

def load_meter_readings(uploaded_csv):
    """Validate cumulative meter readings from a CSV (date,meter_reading)."""
    try:
        uploaded_csv.seek(0)
        data = pd.read_csv(uploaded_csv)
    except Exception as error:
        raise ValueError(f"Unable to read CSV file: {error}")
    required = {"date", "meter_reading"}
    if not required.issubset(data.columns):
        raise ValueError("CSV must contain date and meter_reading columns.")
    if data.empty:
        raise ValueError("The CSV file contains no meter readings.")
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data["meter_reading"] = pd.to_numeric(data["meter_reading"], errors="coerce")
    if data["date"].isna().any():
        raise ValueError("Invalid or missing dates found in the CSV.")
    if data["meter_reading"].isna().any():
        raise ValueError("Invalid or missing meter readings found in the CSV.")
    if (data["meter_reading"] < 0).any():
        raise ValueError("Meter readings cannot be negative.")
    data = data.sort_values("date").reset_index(drop=True)
    if data["date"].duplicated().any():
        raise ValueError("Duplicate meter-reading dates found.")
    if len(data) < 2:
        raise ValueError("At least two readings are required to calculate usage.")
    differences = data["meter_reading"].diff()
    if (differences.dropna() < 0).any():
        raise ValueError("Cumulative meter readings cannot decrease between readings.")
    data["consumption_kwh"] = differences
    return data


def calculate_meter_trend(data):
    """Summarize consumption calculated from cumulative meter readings."""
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



# -----------------------------------
# LOCAL KNOWLEDGE RETRIEVAL FOR THE AI ASSISTANT
# -----------------------------------

ENERGY_KNOWLEDGE = [
    {
        "title": "Reduce Excessive Air-Conditioner Use",
        "text": "Set the air conditioner temperature to approximately 25–26°C where comfortable and avoid cooling rooms that are not being used. This tip is relevant when an air conditioner is one of the highest energy users or is used for more than 6 hours per day. Air conditioners can contribute significantly to household electricity use.",
        "source": "JPS – Understanding Your JPS Bill / Summer Energy-Saving Guidance"
    },
    {
        "title": "Use Fans to Support Cooling",
        "text": "Use a ceiling or standing fan to circulate air where practical instead of relying on multiple air conditioners. Fans generally require considerably less electricity than air-conditioning systems. This applies when air-conditioning use is high and a fan is available.",
        "source": "JPS – Energy-saving guidance"
    },
    {
        "title": "Clean Air-Conditioner Filters",
        "text": "Clean or maintain air-conditioner filters regularly according to the manufacturer's instructions. Dirty filters can make an air conditioner work harder to cool a room.",
        "source": "JPS – Summer Energy-Saving Guidance"
    },
    {
        "title": "Reduce Electric Water-Heater Operating Time",
        "text": "Use a timer so the electric water heater heats water only when needed. Shorter showers may also reduce hot-water demand. Electric water heating can contribute substantially to household electricity consumption. The project tip is triggered when a water heater is used for 2 or more hours per day or ranks among the household's highest energy users.",
        "source": "JPS – Energy Saving Toolkit"
    },
    {
        "title": "Air-Dry Clothes Where Practical",
        "text": "Use a clothesline or drying rack instead of an electric dryer when weather and circumstances allow. Air-drying avoids the electricity required to produce heat and tumble clothes in a dryer.",
        "source": "JPS Energy Saving Toolkit; ENERGY STAR Clothes Washer guidance"
    },
    {
        "title": "Wash Full Loads",
        "text": "Wait until there is a full load before running the washing machine where practical. Washing machines use a similar amount of energy for small and full loads, so fuller loads can reduce the number of cycles required.",
        "source": "ENERGY STAR – Clothes Washers: Savings Tips"
    },
    {
        "title": "Use Cold Water for Everyday Laundry",
        "text": "Use a cold-water washing cycle for ordinary clothing where appropriate. Heating water is a major component of the energy used during clothes washing.",
        "source": "ENERGY STAR – Clothes Washers: Savings Tips"
    },
    {
        "title": "Keep the Refrigerator Door Closed",
        "text": "Decide what you need before opening the refrigerator and avoid leaving the door open longer than necessary. Opening the refrigerator allows cold air to escape, requiring the appliance to work to restore its internal temperature.",
        "source": "JPS Energy Management Tips; ENERGY STAR Refrigerator guidance"
    },
    {
        "title": "Check Refrigerator Door Seals and Airflow",
        "text": "Ensure refrigerator door seals are airtight and allow adequate ventilation around the appliance. Poor seals allow cold air to escape, while restricted airflow can make the refrigerator work harder.",
        "source": "ENERGY STAR – Refrigerators: Saving Tips"
    },
    {
        "title": "Turn Off Unused Lights and Use LEDs",
        "text": "Turn off lights when rooms are not being used and use LED bulbs where possible. Reducing unnecessary lighting hours lowers electricity consumption, and LEDs use less energy than traditional incandescent lighting.",
        "source": "JPS – Energy Saving Toolkit"
    },
    {
        "title": "Enable Sleep Mode on Computers",
        "text": "Enable sleep or hibernate mode when a computer is not being actively used. A computer can continue consuming electricity when left fully powered while idle.",
        "source": "JPS – Energy Saving Toolkit"
    },
    {
        "title": "Switch Off Unused Electronics and Chargers",
        "text": "Turn off or unplug chargers and electronics when they are not needed, where safe and practical. Some electronics and chargers continue drawing electricity while idle or left connected.",
        "source": "JPS – Energy Management Tips"
    },
    {
        "title": "How Household Energy Is Estimated",
        "text": "Daily energy in kilowatt-hours is estimated by multiplying appliance wattage by quantity and hours used per day, then dividing by 1000. Monthly energy in this prototype is estimated using 30 days. The result is an estimate, not actual metered consumption.",
        "source": "Household Energy Advisor – Data & Content Lead Information, Household Energy Calculation"
    },
    {
        "title": "Understanding the Prototype Tariff",
        "text": "The current app estimates cost using a flat fictional demonstration rate of JMD 50 per kWh. This is not an official JPS tariff and does not reproduce a real electricity bill, which may include energy charges, fuel charges, customer charges, foreign-exchange adjustments and taxes.",
        "source": "Household Energy Advisor – Data & Content Lead Information; current app calculation setting"
    },
    {
        "title": "Limits of Household Estimates",
        "text": "Estimates depend on user-entered operating hours and reference wattages. Actual use varies by appliance model, age, efficiency, settings, household behaviour and operating conditions. Appliances may not draw constant power. Recommendations are general guidance and savings are not guaranteed. The prototype does not connect to a JPS smart meter or customer account.",
        "source": "Household Energy Advisor – Data & Content Lead Information, Known Limitations"
    }
]


def _assistant_tokens(text):
    """Tokenise text for a small, dependency-free local retrieval index."""
    return re.findall(r"[a-z0-9]+", str(text).lower())


def retrieve_energy_knowledge(question, limit=3):
    """Rank approved knowledge passages using TF-IDF cosine similarity."""
    documents = [item["title"] + " " + item["text"] for item in ENERGY_KNOWLEDGE]
    query_tokens = _assistant_tokens(question)
    if not query_tokens:
        return []

    tokenised_docs = [_assistant_tokens(doc) for doc in documents]
    vocabulary = set(query_tokens)
    for tokens in tokenised_docs:
        vocabulary.update(tokens)

    doc_freq = {
        term: sum(1 for tokens in tokenised_docs if term in set(tokens))
        for term in vocabulary
    }

    def vector(tokens):
        counts = {}
        for token in tokens:
            counts[token] = counts.get(token, 0) + 1
        total = max(len(tokens), 1)
        return {
            term: (count / total) * (1 + __import__('math').log((1 + len(tokenised_docs)) / (1 + doc_freq.get(term, 0))))
            for term, count in counts.items()
        }

    q_vector = vector(query_tokens)
    q_norm = sum(value * value for value in q_vector.values()) ** 0.5
    ranked = []
    for item, tokens in zip(ENERGY_KNOWLEDGE, tokenised_docs):
        d_vector = vector(tokens)
        d_norm = sum(value * value for value in d_vector.values()) ** 0.5
        dot = sum(value * d_vector.get(term, 0.0) for term, value in q_vector.items())
        score = dot / (q_norm * d_norm) if q_norm and d_norm else 0.0
        ranked.append((score, item))

    ranked.sort(key=lambda pair: pair[0], reverse=True)
    return [
        {**item, "score": round(score, 3)}
        for score, item in ranked[:limit]
        if score >= 0.04
    ]


def build_energy_assistant_reply(question, appliances):
    """Create a grounded response from retrieved guidance and live app data."""
    question_lower = question.lower()
    matches = retrieve_energy_knowledge(question)
    parts = []
    sources = []

    # Use the existing application calculations for personal household answers.
    if appliances:
        try:
            totals = calculate_household_totals(appliances)
            ranked = sorted(
                totals["appliances"],
                key=lambda item: item["monthly_kwh"],
                reverse=True
            )
            if any(word in question_lower for word in [
                "my usage", "my household", "my appliances", "how much", "monthly energy",
                "daily energy", "electricity use", "consume", "consumption", "highest", "most energy",
                "cost", "bill", "expensive"
            ]):
                parts.append(
                    f"Based on the appliances currently entered, your estimated household use is "
                    f"**{totals['total_daily_kwh']:.2f} kWh per day** and "
                    f"**{totals['total_monthly_kwh']:.2f} kWh over 30 days**."
                )
                if ranked:
                    top = ranked[0]
                    parts.append(
                        f"Your highest estimated energy user is **{top['name']}**, at "
                        f"{top['monthly_kwh']:.2f} kWh per month."
                    )
                if any(word in question_lower for word in ["cost", "bill", "expensive"]):
                    estimate = estimate_cost(totals["total_monthly_kwh"])
                    parts.append(
                        f"Using this app's flat fictional rate of JMD $50.00 per kWh, "
                        f"the illustrative monthly cost is **JMD ${estimate:,.2f}**. "
                        "This is not an official JPS bill estimate."
                    )
        except (ValueError, TypeError, KeyError):
            pass

    if matches:
        best = matches[0]
        parts.append(f"**{best['title']}**\n\n{best['text']}")
        sources.extend(item["source"] for item in matches[:2])
        if len(matches) > 1:
            parts.append(
                "Other related guidance: " + "; ".join(item["title"] for item in matches[1:]) + "."
            )
    elif not parts:
        return (
            "I couldn't find a sufficiently relevant answer in the Household Energy Advisor's "
            "approved energy guidance. Try asking about air-conditioning, fans, refrigerators, "
            "water heaters, laundry, lighting, computers, electricity calculations or the "
            "prototype tariff."
        ), []

    if not parts:
        return (
            "I can help with general energy-saving guidance and calculations based on appliances "
            "you have entered. Add your appliances on the Appliances page for a personalised estimate."
        ), []

    reply = "\n\n".join(parts)
    if sources:
        reply += "\n\n**Supporting sources:** " + " | ".join(dict.fromkeys(sources))
    if not appliances and any(word in question_lower for word in ["my", "household", "appliance", "cost", "bill"]):
        reply += "\n\nFor a household-specific calculation, first add your appliances on the Appliances page."
    reply += "\n\n*Note: Advice and estimates are for this educational prototype. Actual consumption and savings vary.*"
    return reply, matches


# -----------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------

st.sidebar.title("⚡9ine Energy Advisor")
st.sidebar.caption("Household Energy Management")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Appliances",
        "Energy Analytics",
        "Bill History",
        "Saving Tips",
        "AI Assistant"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Smart Energy. Better Savings.")

# -----------------------------------
# APPLIANCE DATA STORAGE
# -----------------------------------

if "appliances" not in st.session_state:
    st.session_state.appliances = []

if "bill_history" not in st.session_state:
    st.session_state.bill_history = []

# -----------------------------------
# PROTOTYPE DISCLAIMER
# -----------------------------------

st.markdown("""
<div class="prototype-banner">
Research Prototype: Fictional Tariff and Simulated Data
</div>
""", unsafe_allow_html=True)


# -----------------------------------
# DASHBOARD PAGE
# -----------------------------------

if page == "Dashboard":

    st.title("Welcome to Your Energy Dashboard!")

    st.write(
        "Take control of your household electricity usage. "
        "Monitor consumption, understand your energy costs, "
        "and discover ways to save."
    )

    st.divider()
    st.subheader("Household Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Daily Energy Usage",
            value="12.5 kWh",
            delta="Illustrative data"
        )

    with col2:
        st.metric(
            label="Monthly Energy Usage",
            value="375 kWh",
            delta="Illustrative data"
        )

    with col3:
        st.metric(
            label="Estimated Monthly Cost",
            value="JMD 15,000",
            delta="Illustrative data"
        )

    st.caption(
        "The figures above are sample values for interface testing. "
        "They are not actual household calculations or official JPS rates."
    )

    st.divider()
    st.subheader("Your Energy Consumption")

    appliance_data = {
        "Appliance": [
            "Air Conditioner",
            "Refrigerator",
            "Television",
            "Washing Machine",
            "Lighting"
        ],
        "Energy Usage (kWh)": [150, 90, 55, 45, 35]
    }

    df = pd.DataFrame(appliance_data)

    left_col, right_col = st.columns(2)

    with left_col:
        st.markdown("#### Appliance Usage Breakdown")
        fig = px.pie(
            df,
            names="Appliance",
            values="Energy Usage (kWh)",
            hole=0.5
        )
        fig.update_layout(
            showlegend=True,
            margin=dict(t=20, b=20, l=10, r=10)
        )
        st.plotly_chart(fig, use_container_width=True)

    with right_col:
        st.markdown("#### Highest Energy Consumers")
        fig2 = px.bar(
            df.sort_values(
                by="Energy Usage (kWh)",
                ascending=True
            ),
            x="Energy Usage (kWh)",
            y="Appliance",
            orientation="h",
            text="Energy Usage (kWh)"
        )
        fig2.update_layout(
            xaxis_title="Energy Usage (kWh)",
            yaxis_title="",
            margin=dict(t=20, b=20, l=10, r=10)
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.caption(
        "Sample appliance consumption data for demonstration purposes."
    )

    st.divider()
    st.subheader("Energy Insights")

    insight_col1, insight_col2 = st.columns(2)

    with insight_col1:
        st.markdown("""
        <div class="energy-insight-card">
            <h4>Highest Energy Consumer</h4>
            <p>
                Your air conditioner accounts for the largest share
                of the sample household's electricity usage.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with insight_col2:
        st.markdown("""
        <div class="energy-insight-card">
            <h4>Saving Opportunity</h4>
            <p>
                Reducing unnecessary air-conditioning hours could
                help lower household electricity consumption.
            </p>
        </div>
        """, unsafe_allow_html=True)


# -----------------------------------
# APPLIANCES PAGE
# -----------------------------------

elif page == "Appliances":

    st.title("Appliance Management")
    st.write(
        "Add and manage the electrical appliances "
        "used in your household."
    )
    st.divider()
    st.subheader("Add a New Appliance")

    with st.form("appliance_form"):

        appliance_name = st.text_input(
            "Appliance Name",
            placeholder="e.g. Air Conditioner"
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            watts = st.number_input(
                "Power Rating (Watts)",
                min_value=1,
                value=100,
                step=1
            )

        with col2:
            hours = st.number_input(
                "Hours Used Per Day",
                min_value=0.0,
                max_value=24.0,
                value=1.0,
                step=0.5
            )

        with col3:
            quantity = st.number_input(
                "Quantity",
                min_value=1,
                value=1,
                step=1
            )

        submitted = st.form_submit_button(
            "Add Appliance",
            use_container_width=True
        )

        if submitted:
            if appliance_name.strip() == "":
                st.error("Please enter an appliance name.")
            else:
                new_appliance = {
                    "Appliance": appliance_name.strip(),
                    "Power (Watts)": watts,
                    "Hours Per Day": hours,
                    "Quantity": quantity
                }
                st.session_state.appliances.append(new_appliance)
                st.success(f"{appliance_name} added successfully!")

    st.divider()
    st.subheader("Your Household Appliances")

    if len(st.session_state.appliances) > 0:

        appliance_df = pd.DataFrame(st.session_state.appliances)

        st.dataframe(
            appliance_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Total appliances entered: "
            f"{len(st.session_state.appliances)}"
        )

        st.subheader("Remove an Appliance")

        appliance_options = [
            f"{i + 1}. {item['Appliance']}"
            for i, item in enumerate(st.session_state.appliances)
        ]

        selected_appliance = st.selectbox(
            "Select an appliance to remove",
            appliance_options
        )

        if st.button("Remove Selected Appliance"):
            selected_index = appliance_options.index(selected_appliance)
            removed = st.session_state.appliances.pop(selected_index)
            st.success(f"{removed['Appliance']} removed successfully!")
            st.rerun()

    else:
        st.info(
            "No appliances have been added yet. "
            "Use the form above to add your first appliance."
        )


# -----------------------------------
# ENERGY ANALYTICS PAGE
# -----------------------------------

elif page == "Energy Analytics":

    st.title("Energy Analytics")
    st.write(
        "Explore how much electricity your household "
        "appliances consume."
    )
    st.divider()

    if len(st.session_state.appliances) > 0:

        household_totals = calculate_household_totals(st.session_state.appliances)
        analytics_df = pd.DataFrame([
            {
                "Appliance": item["Appliance"],
                "Daily Usage (kWh)": item["Daily Usage (kWh)"],
                "Monthly Usage (kWh)": item["Monthly Usage (kWh)"]
            }
            for item in household_totals["appliances"]
        ])

        total_daily = household_totals["total_daily_kwh"]
        total_monthly = household_totals["total_monthly_kwh"]
        estimated_monthly_cost = estimate_cost(total_monthly)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Daily Energy Usage",
                f"{total_daily:.2f} kWh"
            )

        with col2:
            st.metric(
                "Estimated Monthly Energy Usage",
                f"{total_monthly:.2f} kWh"
            )

        with col3:
            st.metric(
                "Estimated Monthly Cost (Fictional Rate)",
                f"{CURRENCY} ${estimated_monthly_cost:,.2f}"
            )

        st.caption("Cost uses a fictional demonstration rate of JMD $50.00 per kWh, not an official JPS tariff.")
        st.divider()
        st.subheader("Appliance Energy Breakdown")

        st.dataframe(
            analytics_df.round(2),
            use_container_width=True,
            hide_index=True
        )

        st.divider()
        st.subheader("Daily Energy Consumption by Appliance")

        fig = px.bar(
            analytics_df,
            x="Appliance",
            y="Daily Usage (kWh)",
            color="Appliance",
            title="Daily Energy Usage"
        )
        st.plotly_chart(fig, use_container_width=True)

        st.divider()
        highest_appliance = analytics_df.loc[
            analytics_df["Daily Usage (kWh)"].idxmax()
        ]

        st.subheader("Energy Insight")
        st.info(
            f"{highest_appliance['Appliance']} is your "
            f"highest energy-consuming appliance, using "
            f"{highest_appliance['Daily Usage (kWh)']:.2f} "
            f"kWh per day."
        )

    else:
        st.info(
            "You have not added any appliances yet. "
            "Go to Appliance Management to enter your "
            "household appliances."
        )


# -----------------------------------
# BILL HISTORY PAGE
# -----------------------------------

elif page == "Bill History":

    st.title("Electricity Bill History")
    st.write(
        "Upload your electricity bills to track household energy "
        "consumption and compare usage across billing periods."
    )
    st.divider()

    if pdfplumber is None:
        st.error(
            "The pdfplumber package is not installed. "
            "Install it using: pip install pdfplumber"
        )

    st.subheader("Upload a Bill or Meter-Reading File")
    st.write(
        "Use this single upload area for either a PDF electricity bill or "
        "a CSV file containing cumulative meter readings. The app will "
        "process the file according to its format."
    )

    uploaded_file = st.file_uploader(
        "Choose a PDF bill or meter-reading CSV",
        type=["pdf", "csv"],
        help=(
            "PDF: extracts possible kWh usage and billing dates. "
            "CSV: analyses cumulative meter readings using date and "
            "meter_reading columns."
        ),
        key="bill_history_unified_uploader"
    )

    detected_kwh = None
    detected_start = None
    detected_end = None
    meter_data = None

    if uploaded_file is not None:
        uploaded_name = uploaded_file.name.lower()

        if uploaded_name.endswith(".pdf"):
            st.info("PDF electricity bill detected.")
            if pdfplumber is None:
                st.warning(
                    "PDF reading is unavailable until pdfplumber is installed. "
                    "You can still enter the bill details manually below."
                )
            else:
                try:
                    extracted_text = extract_pdf_text(uploaded_file)

                    with st.expander("View Extracted Bill Text", expanded=True):
                        preview_text = (
                            extracted_text
                            if extracted_text.strip()
                            else "No selectable text was found in this PDF."
                        )
                        # A code block provides a predictable high-contrast
                        # surface for the extracted text preview.
                        st.code(preview_text, language=None)

                    if extracted_text.strip():
                        kwh_values = find_kwh_values(extracted_text)
                        detected_start, detected_end = find_date_range(
                            extracted_text
                        )

                        if kwh_values:
                            st.success(
                                f"Found {len(kwh_values)} possible electricity "
                                "usage value(s). Please verify the correct value "
                                "before saving."
                            )
                            detected_kwh = st.selectbox(
                                "Select the correct detected kWh value",
                                kwh_values,
                                key="detected_kwh_selection"
                            )
                        else:
                            st.warning(
                                "No kWh value could be detected. "
                                "Please enter the value manually."
                            )

                        if detected_start and detected_end:
                            st.success(
                                "A possible billing period was detected. "
                                "Please confirm the dates below."
                            )
                        else:
                            st.warning(
                                "The billing dates could not be detected. "
                                "Please enter them manually."
                            )
                    else:
                        st.warning(
                            "This PDF does not contain selectable text. It may "
                            "be a scanned document. Enter the details manually."
                        )
                except Exception as error:
                    st.error(f"Unable to read this PDF: {error}")

        elif uploaded_name.endswith(".csv"):
            st.info("Cumulative meter-reading CSV detected.")
            try:
                meter_data = load_meter_readings(uploaded_file)
                meter_summary = calculate_meter_trend(meter_data)
                st.dataframe(
                    meter_data, use_container_width=True, hide_index=True
                )
                meter_col1, meter_col2, meter_col3 = st.columns(3)
                meter_col1.metric(
                    "Total Meter Consumption",
                    f"{meter_summary['total_consumption_kwh']:,.2f} kWh"
                )
                meter_col2.metric(
                    "Average Between Readings",
                    f"{meter_summary['average_consumption_kwh']:,.2f} kWh"
                )
                meter_col3.metric(
                    "Consumption Trend", meter_summary["trend"]
                )
                st.caption(
                    "Meter-reading analysis is shown here for comparison. "
                    "It does not automatically create a bill-history record."
                )
            except ValueError as error:
                st.error(str(error))

    st.divider()
    st.subheader("Confirm Bill Information")

    with st.form("bill_history_form"):

        bill_name = st.text_input(
            "Bill Name",
            placeholder="e.g. January 2026 Electricity Bill"
        )

        date_col1, date_col2 = st.columns(2)

        with date_col1:
            start_date = st.date_input(
                "Billing Start Date",
                value=detected_start,
                key="bill_start_date"
            )

        with date_col2:
            end_date = st.date_input(
                "Billing End Date",
                value=detected_end,
                key="bill_end_date"
            )

        energy_value = st.number_input(
            "Electricity Usage (kWh)",
            min_value=0.0,
            value=float(detected_kwh or 0.0),
            step=1.0,
            key="bill_energy_value"
        )

        save_bill = st.form_submit_button(
            "Save Bill Record",
            use_container_width=True
        )

        if save_bill:

            if not bill_name.strip():
                st.error("Please enter a bill name.")

            elif end_date <= start_date:
                st.error(
                    "The billing end date must be after "
                    "the billing start date."
                )

            elif energy_value <= 0:
                st.error(
                    "Please enter a valid electricity usage value."
                )

            else:
                duplicate = any(
                    bill["Start Date"] == str(start_date)
                    and bill["End Date"] == str(end_date)
                    for bill in st.session_state.bill_history
                )

                if duplicate:
                    st.warning(
                        "A bill record for this billing period "
                        "already exists."
                    )
                else:
                    bill_record = {
                        "Bill Name": bill_name.strip(),
                        "Start Date": str(start_date),
                        "End Date": str(end_date),
                        "Energy Usage (kWh)": float(energy_value)
                    }

                    st.session_state.bill_history.append(bill_record)
                    st.success("Bill record saved successfully!")
                    st.rerun()

    # -----------------------------------
    # DISPLAY BILL HISTORY
    # -----------------------------------

    st.divider()
    st.subheader("Your Saved Bill Records")

    if st.session_state.bill_history:

        history_df = pd.DataFrame(st.session_state.bill_history)
        history_df["End Date"] = pd.to_datetime(history_df["End Date"])
        history_df = history_df.sort_values("End Date")

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        metric_col1, metric_col2, metric_col3 = st.columns(3)

        with metric_col1:
            st.metric("Number of Bills", len(history_df))

        with metric_col2:
            st.metric(
                "Total Energy Usage",
                f"{history_df['Energy Usage (kWh)'].sum():,.2f} kWh"
            )

        with metric_col3:
            st.metric(
                "Average Bill Usage",
                f"{history_df['Energy Usage (kWh)'].mean():,.2f} kWh"
            )

        st.divider()
        st.subheader("Electricity Usage Over Time")

        fig = px.line(
            history_df,
            x="End Date",
            y="Energy Usage (kWh)",
            markers=True,
            title="Historical Electricity Consumption"
        )
        fig.update_layout(
            xaxis_title="Billing End Date",
            yaxis_title="Energy Usage (kWh)"
        )
        st.plotly_chart(fig, use_container_width=True)

        if len(history_df) >= 2:

            earliest = history_df.iloc[0]
            latest = history_df.iloc[-1]

            difference = (
                latest["Energy Usage (kWh)"]
                - earliest["Energy Usage (kWh)"]
            )

            st.subheader("Usage Comparison")

            if difference > 0:
                st.warning(
                    f"Your latest bill shows {difference:.2f} kWh more "
                    "usage than your earliest saved bill."
                )
            elif difference < 0:
                st.success(
                    f"Your latest bill shows {abs(difference):.2f} kWh "
                    "less usage than your earliest saved bill."
                )
            else:
                st.info(
                    "Your earliest and latest bills show the same "
                    "electricity consumption."
                )

        csv_data = history_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Bill History (CSV)",
            data=csv_data,
            file_name="electricity_bill_history.csv",
            mime="text/csv"
        )

        st.divider()

        if st.button("Clear All Bill Records"):
            st.session_state.bill_history = []
            st.success("Bill history cleared.")
            st.rerun()

    else:
        st.info(
            "No electricity bills have been saved yet. "
            "Upload your first bill and enter its information above."
        )

    st.caption(
        "Bill records are stored in the active Streamlit session only. "
        "They are not permanently saved and may be lost when the session ends."
    )


# -----------------------------------
# SAVING TIPS PAGE
# -----------------------------------

elif page == "Saving Tips":

    st.title("Household Energy-Saving Tips")
    st.write(
        "Explore practical ways to reduce electricity "
        "consumption based on your household appliances."
    )
    st.divider()

    if len(st.session_state.appliances) > 0:

        appliance_info = []

        for item in st.session_state.appliances:
            name = item["Appliance"].lower()
            watts = item["Power (Watts)"]
            hours = item["Hours Per Day"]
            quantity = item["Quantity"]

            daily_energy = (watts * hours * quantity) / 1000

            appliance_info.append({
                "name": name,
                "hours": hours,
                "quantity": quantity,
                "energy": daily_energy
            })

        has_ac = any(
            "air conditioner" in item["name"]
            or "aircon" in item["name"]
            for item in appliance_info
        )

        has_fan = any("fan" in item["name"] for item in appliance_info)

        has_fridge = any(
            "refrigerator" in item["name"]
            or "fridge" in item["name"]
            for item in appliance_info
        )

        has_water_heater = any(
            "water heater" in item["name"]
            for item in appliance_info
        )

        has_dryer = any("dryer" in item["name"] for item in appliance_info)

        has_washer = any(
            "washing machine" in item["name"]
            or "washer" in item["name"]
            for item in appliance_info
        )

        has_lighting = any(
            "light" in item["name"] or "bulb" in item["name"]
            for item in appliance_info
        )

        has_computer = any(
            "laptop" in item["name"]
            or "computer" in item["name"]
            or "desktop" in item["name"]
            for item in appliance_info
        )

        ac_items = [
            item for item in appliance_info
            if "air conditioner" in item["name"]
            or "aircon" in item["name"]
        ]

        fan_items = [
            item for item in appliance_info if "fan" in item["name"]
        ]

        heater_items = [
            item for item in appliance_info
            if "water heater" in item["name"]
        ]

        dryer_items = [
            item for item in appliance_info if "dryer" in item["name"]
        ]

        light_items = [
            item for item in appliance_info
            if "light" in item["name"] or "bulb" in item["name"]
        ]

        computer_items = [
            item for item in appliance_info
            if "laptop" in item["name"]
            or "computer" in item["name"]
            or "desktop" in item["name"]
        ]

        electronic_items = [
            item for item in appliance_info
            if any(word in item["name"] for word in [
                "television", "tv", "laptop", "computer",
                "desktop", "router", "charger", "console"
            ])
        ]

        ranked_appliances = sorted(
            appliance_info,
            key=lambda item: item["energy"],
            reverse=True
        )

        top_three_names = [
            item["name"] for item in ranked_appliances[:3]
        ]

        ac_is_high = any(
            item["name"] in top_three_names for item in ac_items
        )

        heater_is_high = any(
            item["name"] in top_three_names for item in heater_items
        )

        dryer_is_high = any(
            item["name"] in top_three_names for item in dryer_items
        )

        recommendations = []

        if has_ac and (
            ac_is_high or any(item["hours"] > 6 for item in ac_items)
        ):
            recommendations.append({
                "category": "Cooling",
                "title": "Reduce Excessive Air-Conditioner Use",
                "tip": (
                    "Set the air conditioner to approximately "
                    "25–26°C where comfortable and avoid cooling "
                    "rooms that are not being used."
                ),
                "reason": (
                    "Air conditioners can contribute significantly "
                    "to household electricity use."
                ),
                "source": "JPS – Understanding Your JPS Bill / Summer Energy-Saving Guidance"
            })

        if has_ac and ac_is_high and has_fan:
            recommendations.append({
                "category": "Cooling",
                "title": "Use Fans to Support Cooling",
                "tip": (
                    "Use a ceiling or standing fan to circulate "
                    "air where practical instead of relying on "
                    "multiple air conditioners."
                ),
                "reason": (
                    "Fans generally require considerably less "
                    "electricity than air-conditioning systems."
                ),
                "source": "JPS – Energy-saving guidance"
            })

        if has_ac:
            recommendations.append({
                "category": "Cooling",
                "title": "Clean Air-Conditioner Filters",
                "tip": (
                    "Clean or maintain air-conditioner filters "
                    "regularly according to the manufacturer's "
                    "instructions."
                ),
                "reason": (
                    "Dirty filters can make an air conditioner "
                    "work harder to cool a room."
                ),
                "source": "JPS – Summer Energy-Saving Guidance"
            })

        if has_water_heater and (
            any(item["hours"] >= 2 for item in heater_items)
            or heater_is_high
        ):
            recommendations.append({
                "category": "Water Heating",
                "title": "Reduce Electric Water-Heater Operating Time",
                "tip": (
                    "Use a timer so the water heater heats water "
                    "only when needed. Shorter showers may also "
                    "reduce hot-water demand."
                ),
                "reason": (
                    "Electric water heating can contribute "
                    "substantially to household electricity use."
                ),
                "source": "JPS – Energy Saving Toolkit"
            })

        if has_dryer and (
            any(item["hours"] > 0 for item in dryer_items)
            and dryer_is_high
        ):
            recommendations.append({
                "category": "Laundry",
                "title": "Air-Dry Clothes Where Practical",
                "tip": (
                    "Use a clothesline or drying rack instead "
                    "of an electric dryer when weather and "
                    "circumstances allow."
                ),
                "reason": (
                    "Air-drying avoids the electricity needed "
                    "to produce heat and tumble clothes."
                ),
                "source": "JPS Energy Saving Toolkit; ENERGY STAR Clothes Washer Guidance"
            })

        if has_washer:
            recommendations.append({
                "category": "Laundry",
                "title": "Wash Full Loads",
                "tip": (
                    "Wait until there is a full load before "
                    "running the washing machine where practical."
                ),
                "reason": (
                    "Washing machines use a similar amount of "
                    "energy for small and full loads, so fuller "
                    "loads can reduce the number of cycles."
                ),
                "source": "ENERGY STAR – Clothes Washers: Savings Tips"
            })

        if has_washer:
            recommendations.append({
                "category": "Laundry",
                "title": "Use Cold Water for Everyday Laundry",
                "tip": (
                    "Use a cold-water washing cycle for ordinary "
                    "clothing where appropriate."
                ),
                "reason": (
                    "Heating water is a major component of the "
                    "energy used during clothes washing."
                ),
                "source": "ENERGY STAR – Clothes Washers: Savings Tips"
            })

        if has_fridge:
            recommendations.append({
                "category": "Kitchen",
                "title": "Keep the Refrigerator Door Closed",
                "tip": (
                    "Decide what you need before opening the "
                    "refrigerator and avoid leaving the door "
                    "open longer than necessary."
                ),
                "reason": (
                    "Opening the refrigerator allows cold air "
                    "to escape, requiring the appliance to work "
                    "to restore its internal temperature."
                ),
                "source": "JPS Energy Management Tips; ENERGY STAR Refrigerator Guidance"
            })

        if has_fridge:
            recommendations.append({
                "category": "Kitchen",
                "title": "Check Refrigerator Door Seals and Airflow",
                "tip": (
                    "Ensure refrigerator door seals are airtight "
                    "and allow adequate ventilation around "
                    "the appliance."
                ),
                "reason": (
                    "Poor seals allow cold air to escape, while "
                    "restricted airflow can make the refrigerator "
                    "work harder."
                ),
                "source": "ENERGY STAR – Refrigerators: Saving Tips"
            })

        if has_lighting and (
            any(item["hours"] >= 5 for item in light_items)
            or any(item["quantity"] >= 4 for item in light_items)
        ):
            recommendations.append({
                "category": "Lighting",
                "title": "Turn Off Unused Lights and Use LEDs",
                "tip": (
                    "Turn off lights when rooms are not being "
                    "used and use LED bulbs where possible."
                ),
                "reason": (
                    "Reducing unnecessary lighting hours lowers "
                    "electricity consumption, and LEDs use less "
                    "energy than traditional incandescent lighting."
                ),
                "source": "JPS – Energy Saving Toolkit"
            })

        if has_computer and any(
            item["hours"] > 6 for item in computer_items
        ):
            recommendations.append({
                "category": "Computing",
                "title": "Enable Sleep Mode on Computers",
                "tip": (
                    "Enable sleep or hibernate mode when a "
                    "computer is not being actively used."
                ),
                "reason": (
                    "A computer can continue consuming electricity "
                    "when left fully powered while idle."
                ),
                "source": "JPS – Energy Saving Toolkit"
            })

        if len(electronic_items) >= 3 or any(
            item["hours"] > 6 for item in electronic_items
        ):
            recommendations.append({
                "category": "Electronics",
                "title": "Switch Off Unused Electronics and Chargers",
                "tip": (
                    "Turn off or unplug chargers and electronics "
                    "when they are not needed, where safe and practical."
                ),
                "reason": (
                    "Some electronics and chargers continue drawing "
                    "electricity while idle or left connected."
                ),
                "source": "JPS – Energy Management Tips"
            })

        st.subheader("Recommended Energy-Saving Actions")
        st.write(
            f"Based on your appliance information, "
            f"we found {len(recommendations)} relevant "
            f"recommendation(s)."
        )

        if recommendations:
            for number, recommendation in enumerate(
                recommendations, start=1
            ):
                with st.container(border=True):
                    st.caption(
                        f"{recommendation['category']} | "
                        f"Recommendation {number}"
                    )
                    st.subheader(recommendation["title"])
                    st.write(recommendation["tip"])

                    with st.expander("Why this helps"):
                        st.write(recommendation["reason"])
                        st.caption(
                            f"Source: {recommendation['source']}"
                        )
        else:
            st.info(
                "No specific recommendations were triggered "
                "by the current appliance information. "
                "Try adding more household appliances or "
                "reviewing their daily operating hours."
            )

        st.divider()
        st.caption(
            "These recommendations are general guidance. "
            "Actual electricity consumption and savings vary "
            "by appliance model and household behaviour."
        )

    else:
        st.info(
            "Please add appliances in Appliance Management "
            "before viewing your personalised energy-saving tips."
        )


# -----------------------------------
# AI ASSISTANT PAGE
# -----------------------------------

elif page == "AI Assistant":

    st.title("🤖 9ine Energy Assistant")
    st.write(
        "Ask general questions about household energy or get explanations "
        "based on the appliances you have entered in the app."
    )

    st.info(
        "This assistant uses local TF-IDF text retrieval over the project's "
        "approved energy guidance, together with the app's existing Python "
        "calculations. It does not use a generative AI model or an external API."
    )
    st.caption(
        "The prototype uses a fictional JMD $50.00/kWh demonstration rate. "
        "It is not an official JPS tariff or bill calculator."
    )

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": (
                    "Hello! 👋 I'm 9ine Energy Assistant. I can explain energy-saving tips, "
                    "help you understand electricity estimates, and use the appliances "
                    "you entered to answer household-specific questions. What would you like to know?"
                )
            }
        ]

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask about your appliances, energy use or ways to save..."
    )

    if user_question:
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_question
        })
        with st.chat_message("user"):
            st.markdown(user_question)

        assistant_reply, retrieved_passages = build_energy_assistant_reply(
            user_question,
            st.session_state.get("appliances", [])
        )
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": assistant_reply
        })
        with st.chat_message("assistant"):
            st.markdown(assistant_reply)
            if retrieved_passages:
                with st.expander("View retrieved knowledge passages"):
                    for passage in retrieved_passages:
                        st.markdown(f"**{passage['title']}** · Match score: {passage['score']}")
                        st.write(passage["text"])
                        st.caption(f"Source: {passage['source']}")

    if st.button("Clear Conversation"):
        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": (
                    "Hello! 👋 I'm 9ine Energy Assistant. Ask me about energy use, "
                    "your entered appliances, or practical ways to save electricity."
                )
            }
        ]
        st.rerun()
