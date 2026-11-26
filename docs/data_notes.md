# Household Energy Advisor – Data Notes

## 1. Purpose

The Household Energy Advisor uses reference appliance data, fictional household profiles, a fictional educational electricity tariff, and energy-saving guidance to estimate household electricity use and generate practical recommendations.

The data in this project is intended for educational and prototype use. It should not be treated as an official electricity bill calculator or professional energy audit.

---

## 2. Appliance Reference Data

Appliance information is stored in:

`data/appliances.csv`

The dataset includes:

- Appliance name
- Category
- Reference wattage
- Source name
- Source basis
- Date accessed
- Notes and limitations

### Main Source

Jamaica Public Service (JPS) – *How Much Does Electricity Cost?*

JPS provides illustrative monthly electricity-use examples for common household appliances and explains that electricity consumption depends on both the appliance and the amount of time it is used.

The JPS page states that its figures are illustrative estimates and are not predictions of an individual customer's electricity bill.

### Wattage Calculation

Where JPS provided monthly energy use rather than wattage, an approximate average wattage was derived using:

`Average Wattage = Monthly kWh × 1000 ÷ Monthly Operating Hours`

Example:

A device using 54 kWh per month for 12 hours per day:

`54 × 1000 = 54,000 Wh`

`12 hours × 30 days = 360 hours`

`54,000 ÷ 360 = 150 W`

The resulting value is therefore approximately 150 W.

### Important Limitation

The values in `appliances.csv` are reference or average operating wattages.

They are not guaranteed manufacturer nameplate ratings.

Actual electricity consumption may vary because of:

- Appliance model
- Appliance age
- Energy-efficiency rating
- User settings
- Household behaviour
- Inverter technology
- Appliance size or capacity
- Temperature and environmental conditions
- Appliances cycling on and off

Refrigerators and air conditioners are especially important examples because their power consumption may change during operation.

---

## 3. Household Energy Calculation

The project estimates appliance electricity use using:

`Daily Energy (kWh) = Wattage × Quantity × Hours Used Per Day ÷ 1000`

Example:

A 1,000 W appliance used for 8 hours:

`1000 × 1 × 8 ÷ 1000 = 8 kWh per day`

This calculation produces an estimate and does not represent actual metered consumption.

---

## 4. Fictional Tariff

The project tariff is stored in:

`data/tariff.csv`

### Important Notice

**THE PROJECT TARIFF IS FICTIONAL.**

It is not an official JPS tariff and should never be presented as one.

The fictional tariff exists so the prototype can demonstrate how estimated energy consumption may be converted into estimated cost.

The project currently uses:

- First 100 kWh: J$45 per kWh
- Next 100 kWh: J$50 per kWh
- Above 200 kWh: J$55 per kWh
- Fictional fixed monthly charge: J$500

These values were created specifically for the educational prototype.

### Why a Fictional Tariff Is Used

A real electricity bill is more complicated than multiplying electricity consumption by one fixed rate.

JPS billing may include components such as:

- Energy charges
- Fuel charges
- Independent Power Producer charges
- Customer charges
- Foreign-exchange adjustments
- Taxes or other applicable charges

Some components may also change over time.

For this reason, the prototype uses a simplified fictional tariff rather than claiming to reproduce an official JPS bill.

### User-Facing Disclaimer

The application should display a message similar to:

**Estimated cost based on the Household Energy Advisor's fictional educational tariff. This is not an official JPS bill estimate.**

---

## 5. Sample Household Profiles

Sample test data is stored in:

`data/sample_households.csv`

All households in this file are fictional.

They do not represent real individuals or claim to represent the statistically average Jamaican household.

The profiles were designed to test different application behaviours.

### Test Profiles

**H001 – Low-Use Household**

Purpose:
Tests a household with relatively low appliance use and limited cooling demand.

**H002 – Reference Family Household**

Purpose:
Provides a general project reference profile containing several common household appliances.

The term "Reference Family Household" is a project label and does not mean that the profile represents the average Jamaican family.

**H003 – AC-Heavy Household**

Purpose:
Tests whether high air-conditioner use is identified and whether cooling recommendations are triggered.

**H004 – Water-Heating Household**

Purpose:
Tests recommendations related to electric water heating, clothes drying and laundry.

**H005 – High-Use Household**

Purpose:
Stress-tests the application using several appliances with comparatively high operating hours.

---

## 6. Energy-Saving Recommendations

Recommendations are documented in:

`docs/energy_tips.md`

Sources include guidance from:

- Jamaica Public Service
- ENERGY STAR

The project uses a rules-based recommendation approach for the initial version.

Recommendations may be triggered when:

- An appliance is the highest estimated energy user
- An appliance exceeds a defined daily operating time
- An appliance contributes a large share of household consumption
- A particular appliance is present and has an applicable energy-saving action
- A household's estimated consumption is comparatively high within the project's test data

The trigger conditions are project-designed rules.

They should not be described as rules created or endorsed by JPS or ENERGY STAR unless the source explicitly states that condition.

---

## 7. Recommendation Limitations

The recommendation system does not currently:

- Measure actual household electricity use
- Connect to a JPS smart meter
- Read a customer's real electricity account
- Guarantee a specific amount of savings
- Provide financial advice
- Replace advice from an electrician or qualified energy professional
- Learn automatically from household behaviour

The initial recommendation engine is rules-based.

A more advanced model could be considered later if reliable and appropriately sourced training data becomes available.

---

## 8. Data Privacy

The sample household profiles contain fictional information only.

The prototype should not require users to enter:

- Customer account numbers
- Bank information
- Government identification numbers
- Passwords
- Exact home addresses

Only information needed for the energy estimate should be collected.

Examples include:

- Appliance type
- Quantity
- Wattage
- Hours used per day
- Optional non-sensitive household information

---

## 9. Sources

### Jamaica Public Service

**Source:** Jamaica Public Service  
**Page:** How Much Does Electricity Cost?  
**Purpose:** Appliance electricity-use examples and Jamaican electricity-use context  
**Accessed:** 26 November 2026

**Source:** Jamaica Public Service  
**Page:** Understanding Your JPS Bill  
**Purpose:** General explanation of electricity use, billing and energy-saving guidance  
**Accessed:** 26 November 2026

**Source:** Jamaica Public Service  
**Page:** Payment & Billing  
**Purpose:** Current billing and tax context  
**Accessed:** 26 November 2026

### ENERGY STAR

**Source:** ENERGY STAR  
**Page:** Refrigerators  
**Purpose:** Refrigerator energy-efficiency and usage guidance  
**Accessed:** 26 November 2026

**Source:** ENERGY STAR  
**Page:** Clothes Washers  
**Purpose:** Laundry efficiency, full-load, cold-water and air-drying guidance  
**Accessed:** 26 November 2026

---

## 10. Source and Licensing Notes

The project uses factual information and guidance from publicly accessible reference pages.

No complete external dataset has been copied into the project.

Derived values, fictional household profiles, fictional tariff values and recommendation triggers were created specifically for the Household Energy Advisor prototype.

Before public deployment, the development team should confirm:

- Current source information
- Permission or licence requirements for any external dataset used
- Current electricity tariff information
- Data-protection requirements
- Whether any external API or third-party service imposes additional terms

---

## 11. Known Limitations

The current prototype relies on user-entered operating hours and reference wattages.

Therefore:

1. Estimates depend on the accuracy of user input.
2. Reference wattage may differ from the user's actual appliance.
3. Appliances may not draw constant power while operating.
4. The fictional tariff does not reproduce an actual JPS bill.
5. Recommendations are general energy-saving suggestions.
6. Estimated savings are not guaranteed.
7. Test household profiles are fictional.
8. The system should be described as an educational decision-support prototype rather than an official billing tool.

---

## 12. Last Updated

26 November 2026