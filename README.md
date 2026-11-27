## household-energy-advisor
AI-assisted household electricity usage and savings advisor.

## 1. Project Overview
Household Energy Advisor is a Python-based application designed to help households understand their electricity consumption and identify opportunities to reduce their electricity bills.

The application allows users to enter household appliances, estimate their electricity usage and costs, and receive recommendations on how to save energy.

The project focuses on making electricity consumption easier to understand through calculations, data visualisations and personalised energy-saving suggestions.

## 2. Project Objectives

The main objectives of the Household Energy Advisor are to:

- Help households understand their electricity consumption.
- Calculate estimated daily and monthly electricity usage.
- Estimate household electricity costs.
- Identify appliances that consume the most electricity.
- Provide practical energy-saving recommendations.
- Allow users to explore how reducing appliance usage can affect their electricity bills.

## 3. Main Features

The application is designed to include the following features:

1. **Appliance Input:** Users can enter appliance names, wattage, hours of use per day and quantity.
2. **Energy Calculations:** Calculates estimated daily and monthly electricity consumption in kilowatt-hours (kWh).
3. **Bill Estimation:** Estimates electricity costs using the selected tariff information.
4. **Data Visualisation:** Displays charts to help users identify their highest energy-consuming appliances.
5. **Energy-Saving Recommendations:** Provides practical tips based on household electricity usage.
6. **What-If Analysis:** Allows users to explore potential savings by reducing appliance usage.
7. **Electricity Bill Checking:** An optional feature for checking information extracted from a sample electricity bill, if enabled.

## 4. Technologies Used

The project uses the following technologies and tools:

- **Python:** Main programming language.
- **Streamlit:** Application interface.
- **Pandas:** Data handling and organisation.
- **Plotly:** Interactive charts and visualisations.
- **Git and GitHub:** Version control and team collaboration.
- **CSV files:** Storage of appliance, tariff and sample household data.

## 5. Installation and Setup

### Requirements

- Python 3 installed.
- Git installed.
- Visual Studio Code or another Python development environment.


### Installation Steps

1. Clone the repository**

```bash
git clone https://github.com/kimberlybrown1806-maker/household-energy-advisor.git
```

2. Enter the project folder**

```bash
cd household-energy-advisor
```

**3. Create a virtual environment**

```bash
python3 -m venv venv
```

4. Activate the virtual environment (Mac/Linux)**

```bash
source venv/bin/activate
```

5. Install dependencies**

```bash
pip install -r requirements.txt
```

6. Run the application**

```bash
streamlit run app.py
```

## 6. Data Sources

The application uses CSV files to organise household appliance information, sample household data and electricity tariff information.

The project includes:

- `data/appliances.csv` – Appliance information.
- `data/sample_households.csv` – Sample household information.
- `data/tariff.csv` – Electricity tariff information.

The specific sources, references and dates for the data will be documented and updated as the research is completed.

## 7. Project Limitations

- Electricity costs are estimates and may differ from actual electricity bills.
- Results depend on the accuracy of the appliance wattage, usage hours and quantity entered by the user.
- Sample household information may not represent every household.
- Recommendations are based on programmed rules and available information.
- The application does not directly monitor household electricity consumption through a smart meter.
- Tariff information must be updated when electricity rates change.
- The optional bill-checking feature may not accurately read scanned or unclear electricity bills.

## 8. Project Status

Household Energy Advisor is currently under development as a team project. Features and documentation may be updated as development, testing and evaluation continue.

## 9. Project Team

This project is developed collaboratively by a five-member team, with responsibilities covering project coordination, documentation, data management, calculations, interface development, AI and testing.
