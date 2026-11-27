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
        "What-if Simulator",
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

        analytics_data = []

        for item in st.session_state.appliances:
            daily_energy = (
                item["Power (Watts)"]
                * item["Hours Per Day"]
                * item["Quantity"]
            ) / 1000

            monthly_energy = daily_energy * 30

            analytics_data.append({
                "Appliance": item["Appliance"],
                "Daily Usage (kWh)": daily_energy,
                "Monthly Usage (kWh)": monthly_energy
            })

        analytics_df = pd.DataFrame(analytics_data)

        total_daily = analytics_df["Daily Usage (kWh)"].sum()
        total_monthly = analytics_df["Monthly Usage (kWh)"].sum()

        col1, col2 = st.columns(2)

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
# WHAT-IF SIMULATOR PAGE
# -----------------------------------

elif page == "What-if Simulator":

    st.title("What-if Energy Simulator")
    st.write(
        "Adjust the daily operating hours of your appliances "
        "to explore possible energy savings."
    )
    st.divider()

    if len(st.session_state.appliances) > 0:

        st.subheader("Adjust Appliance Usage")
        st.caption(
            "Move the sliders to change how many hours "
            "each appliance is used per day."
        )

        original_total = 0
        adjusted_total = 0
        comparison_data = []

        for i, item in enumerate(st.session_state.appliances):

            appliance_name = item["Appliance"]
            watts = item["Power (Watts)"]
            original_hours = item["Hours Per Day"]
            quantity = item["Quantity"]

            original_energy = (
                watts * original_hours * quantity
            ) / 1000

            st.write(f"**{appliance_name}**")

            adjusted_hours = st.slider(
                f"Hours per day for {appliance_name}",
                min_value=0.0,
                max_value=24.0,
                value=float(original_hours),
                step=0.5,
                key=f"whatif_{i}"
            )

            adjusted_energy = (
                watts * adjusted_hours * quantity
            ) / 1000

            original_total += original_energy
            adjusted_total += adjusted_energy

            comparison_data.append({
                "Appliance": appliance_name,
                "Before Adjustment": original_energy,
                "After Adjustment": adjusted_energy
            })

            st.caption(
                f"Original: {original_energy:.2f} kWh | "
                f"Adjusted: {adjusted_energy:.2f} kWh"
            )
            st.divider()

        daily_savings = original_total - adjusted_total
        monthly_savings = daily_savings * 30

        if original_total > 0:
            savings_percentage = (
                daily_savings / original_total
            ) * 100
        else:
            savings_percentage = 0

        st.subheader("Your Energy Savings")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Original Daily Usage",
                f"{original_total:.2f} kWh"
            )

        with col2:
            st.metric(
                "Adjusted Daily Usage",
                f"{adjusted_total:.2f} kWh",
                delta=f"{-daily_savings:.2f} kWh"
            )

        with col3:
            st.metric(
                "Estimated Daily Savings",
                f"{daily_savings:.2f} kWh"
            )

        st.metric(
            "Estimated Monthly Savings",
            f"{monthly_savings:.2f} kWh"
        )

        st.write(
            f"Estimated energy usage reduction: "
            f"{savings_percentage:.1f}%"
        )

        st.divider()
        st.subheader("Before and After Comparison")

        comparison_df = pd.DataFrame(comparison_data)

        chart_df = comparison_df.melt(
            id_vars="Appliance",
            value_vars=[
                "Before Adjustment",
                "After Adjustment"
            ],
            var_name="Usage",
            value_name="Energy (kWh)"
        )

        fig = px.bar(
            chart_df,
            x="Appliance",
            y="Energy (kWh)",
            color="Usage",
            barmode="group",
            title="Appliance Energy Usage: Before vs After"
        )
        st.plotly_chart(fig, use_container_width=True)

        if daily_savings > 0:
            st.success(
                "Great! Your adjustments reduce your "
                "estimated household energy consumption."
            )
        elif daily_savings < 0:
            st.warning(
                "Your adjustments increase your estimated "
                "household energy consumption."
            )
        else:
            st.info(
                "Your energy consumption has not changed. "
                "Try adjusting an appliance's usage hours."
            )

    else:
        st.info(
            "Please add appliances in Appliance Management "
            "before using the What-if Simulator."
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

    st.subheader("Upload an Electricity Bill")

    uploaded_file = st.file_uploader(
        "Choose a PDF electricity bill",
        type=["pdf"],
        help="Upload a PDF containing your electricity billing information.",
        key="bill_pdf_uploader"
    )

    detected_kwh = None
    detected_start = None
    detected_end = None

    if uploaded_file is not None:

        if pdfplumber is None:
            st.warning(
                "PDF reading is unavailable until pdfplumber is installed. "
                "You can still enter the bill details manually below."
            )
        else:
            try:
                extracted_text = extract_pdf_text(uploaded_file)

                with st.expander("View Extracted Bill Text"):
                    st.text(
                        extracted_text
                        if extracted_text.strip()
                        else "No selectable text was found in this PDF."
                    )

                if extracted_text.strip():

                    kwh_values = find_kwh_values(extracted_text)
                    detected_start, detected_end = find_date_range(
                        extracted_text
                    )

                    if kwh_values:
                        st.success(
                            f"Found {len(kwh_values)} possible "
                            "electricity usage value(s). Please verify "
                            "the correct value before saving."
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
                        "This PDF does not contain selectable text. "
                        "It may be a scanned document. Enter the details "
                        "manually below."
                    )

            except Exception as error:
                st.error(f"Unable to read this PDF: {error}")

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

    st.title("🤖 Household Energy Assistant")
    st.write(
        "Your personal space for asking questions about "
        "electricity usage and energy-saving practices."
    )

    st.info(
        "Research Prototype: Fictional Tariff and Simulated Data"
    )

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": (
                    "Hello! 👋 Welcome to your Household Energy "
                    "Assistant. Ask me about appliance usage, "
                    "electricity consumption, or ways to save energy."
                )
            }
        ]

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask a question about household energy..."
    )

    if user_question:
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_question
        })

        with st.chat_message("user"):
            st.markdown(user_question)

        assistant_reply = (
            "Thank you for your question! Your message has "
            "been received. AI-generated answers will become "
            "available once the AI functionality has been integrated."
        )

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": assistant_reply
        })

        with st.chat_message("assistant"):
            st.markdown(assistant_reply)

    if st.button("Clear Conversation"):
        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": (
                    "Hello! 👋 Welcome to your Household Energy "
                    "Assistant. How can I help you today?"
                )
            }
        ]
        st.rerun()
