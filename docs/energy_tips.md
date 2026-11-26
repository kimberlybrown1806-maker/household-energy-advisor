# Household Energy Advisor – Energy-Saving Tips

These recommendations are used by the Household Energy Advisor to provide practical suggestions based on a household's appliance use.

The trigger conditions are project rules created for the recommendation engine. Actual electricity use and savings will vary by appliance model, household behaviour and operating conditions.

---

## Tip 1 – Reduce Excessive Air-Conditioner Use

**Tip:**  
Set the air conditioner to approximately 25–26°C where comfortable and avoid cooling rooms that are not being used.

**Trigger:**  
Show this recommendation when:
- the air conditioner is one of the household's highest energy-consuming appliances, or
- AC use exceeds 6 hours per day.

**Source:**  
Jamaica Public Service (JPS) – Understanding Your JPS Bill / Summer Energy-Saving Guidance.

**Reason:**  
Air conditioners can contribute significantly to household electricity use, particularly during warmer periods.

---

## Tip 2 – Use Fans to Support Cooling

**Tip:**  
Use a ceiling or standing fan to circulate air where practical instead of relying on multiple air conditioners.

**Trigger:**  
Show this recommendation when:
- air-conditioning use is high, and
- a fan is present in the household appliance list.

**Source:**  
Jamaica Public Service (JPS) – Energy-saving guidance.

**Reason:**  
Fans generally require considerably less electricity than air-conditioning systems.

---

## Tip 3 – Clean Air-Conditioner Filters

**Tip:**  
Clean or maintain air-conditioner filters regularly according to the manufacturer's instructions.

**Trigger:**  
Show this recommendation when:
- an air conditioner is recorded, especially when it is used frequently.

**Source:**  
Jamaica Public Service (JPS) – Summer Energy-Saving Guidance.

**Reason:**  
Dirty filters can make an air conditioner work harder to cool a room.

---

## Tip 4 – Reduce Electric Water-Heater Operating Time

**Tip:**  
Use a timer on an electric water heater so that it heats water only when needed. Shorter showers may also reduce hot-water demand.

**Trigger:**  
Show this recommendation when:
- an electric water heater is present, and
- estimated use is 2 or more hours per day or it ranks among the household's highest energy users.

**Source:**  
Jamaica Public Service (JPS) – Energy Saving Toolkit.

**Reason:**  
Electric water heating can contribute substantially to household electricity consumption.

---

## Tip 5 – Air-Dry Clothes Where Practical

**Tip:**  
Use a clothesline or drying rack instead of an electric dryer when weather and circumstances allow.

**Trigger:**  
Show this recommendation when:
- a clothes dryer is present, and
- it is used regularly or ranks among the household's higher-energy appliances.

**Source:**  
Jamaica Public Service (JPS) Energy Saving Toolkit; ENERGY STAR Clothes Washer guidance.

**Reason:**  
Air-drying avoids the electricity required to produce heat and tumble clothes in a dryer.

---

## Tip 6 – Wash Full Loads

**Tip:**  
Wait until there is a full load before running the washing machine where practical.

**Trigger:**  
Show this recommendation when:
- washing-machine usage is frequent, or
- the household records several washing cycles each week.

**Source:**  
ENERGY STAR – Clothes Washers: Savings Tips.

**Reason:**  
Washing machines use a similar amount of energy for small and full loads, so fuller loads can reduce the number of cycles required.

---

## Tip 7 – Use Cold Water for Everyday Laundry

**Tip:**  
Use a cold-water washing cycle for ordinary clothing where appropriate.

**Trigger:**  
Show this recommendation when:
- the household uses a washing machine, particularly where hot or warm washing is selected frequently.

**Source:**  
ENERGY STAR – Clothes Washers: Savings Tips.

**Reason:**  
Heating water is a major component of the energy used during clothes washing.

---

## Tip 8 – Keep the Refrigerator Door Closed

**Tip:**  
Decide what you need before opening the refrigerator and avoid leaving the door open longer than necessary.

**Trigger:**  
Show this recommendation when:
- a refrigerator is included in the household appliance list.

**Source:**  
Jamaica Public Service (JPS) Energy Management Tips; ENERGY STAR Refrigerator guidance.

**Reason:**  
Opening the refrigerator allows cold air to escape, requiring the appliance to work to restore its internal temperature.

---

## Tip 9 – Check Refrigerator Door Seals and Airflow

**Tip:**  
Ensure refrigerator door seals are airtight and allow adequate ventilation around the appliance.

**Trigger:**  
Show this recommendation when:
- a refrigerator is recorded, especially if its estimated consumption appears unusually high.

**Source:**  
ENERGY STAR – Refrigerators: Saving Tips.

**Reason:**  
Poor seals allow cold air to escape, while restricted airflow can make the refrigerator work harder.

---

## Tip 10 – Turn Off Unused Lights and Use LEDs

**Tip:**  
Turn off lights when rooms are not being used and use LED bulbs where possible.

**Trigger:**  
Show this recommendation when:
- lighting hours are high, or
- multiple household lights contribute noticeably to estimated electricity use.

**Source:**  
Jamaica Public Service (JPS) – Energy Saving Toolkit.

**Reason:**  
Reducing unnecessary lighting hours lowers electricity consumption, and LEDs use less energy than traditional incandescent lighting.

---

## Tip 11 – Enable Sleep Mode on Computers

**Tip:**  
Enable sleep or hibernate mode when a computer is not being actively used.

**Trigger:**  
Show this recommendation when:
- a laptop or desktop computer is used for long periods each day.

**Source:**  
Jamaica Public Service (JPS) – Energy Saving Toolkit.

**Reason:**  
A computer can continue consuming electricity when left fully powered while idle.

---

## Tip 12 – Switch Off Unused Electronics and Chargers

**Tip:**  
Turn off or unplug chargers and electronics when they are not needed, where safe and practical.

**Trigger:**  
Show this recommendation when:
- several electronic devices are listed, or
- long daily usage or standby periods are recorded.

**Source:**  
Jamaica Public Service (JPS) – Energy Management Tips.

**Reason:**  
Some electronics and chargers continue drawing electricity while idle or left connected.

---

# Recommendation Logic Summary

The rules-based recommendation engine may use conditions such as:

- appliance is the household's highest estimated energy user;
- appliance exceeds a defined number of operating hours;
- appliance contributes a high percentage of estimated household consumption;
- appliance is present and has a known energy-saving action;
- the household's estimated usage is above the project's reference household.

These triggers are project assumptions and should be documented in `data_notes.md`.

# Source Register

1. Jamaica Public Service (JPS) – Energy Saving Toolkit.
2. Jamaica Public Service (JPS) – Energy Management Tips.
3. Jamaica Public Service (JPS) – Understanding Your JPS Bill.
4. ENERGY STAR – Room Air Conditioners.
5. ENERGY STAR – Refrigerators.
6. ENERGY STAR – Clothes Washers.
7. ENERGY STAR – Clothes Dryers.

Accessed: 26 November 2026.