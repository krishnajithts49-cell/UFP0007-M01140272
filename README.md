# UFP0007-M01140272
# PYTHON BASED HOME ENERGY MONITER PROJECT FOR UFP007
........................................PROJECT DISCRIPTION............................................... 
Home Energy Monitor is a console based python program which helps users to monitor the electricity used and cost of their household appliances. Users register their appliances with their power rating, daily usage in hours and electricity rate and the program calculates daily energy usage (kWh) and daily cost. All data is saved to a CSV format so it persists across sessions.The project demonstrates object-oriented programming (inheritance, encapsulation, and polymorphism), input validation, menu-driven design, and file handling
.................................FEATURES OF HOME ENERGY MONITOR...........................
 Add Appliances: Users can easily add household appliances to the system, such as televisions, air conditioners, refrigerators, and washing machines.

View Appliances: Users can view all the appliances they have added, along with how much energy each one uses and its estimated electricity cost.

 Update Appliances: If any appliance details change, users can edit its name, power rating, daily usage hours, or electricity rate.

Search Appliances: Users can quickly find an appliance by typing its name. The system can also find appliances when only part of the name is entered, without worrying about uppercase or lowercase letters.

 Remove Appliances: Users can remove an appliance from the list whenever it is no longer needed.

 Daily Energy Report: The system provides a daily report showing how much energy each appliance consumes and how much it costs. It also calculates the total daily energy consumption and electricity cost for all appliances.

 Automatic Saving and Loading: All appliance details are saved automatically in a file named appliances.csv. Whenever the program is opened again, the saved information is loaded, so users do not have to enter everything again.

 Input Validation: The system checks the information entered by users to make sure it is correct. For example, it does not allow empty names, negative power values, usage hours below 0 or above 24, negative electricity rates, or invalid numbers.

 Error Handling: The system is designed to handle errors without suddenly closing. If some information in the saved file is incorrect, those records are skipped while the valid ones are kept. Any problems with opening or saving the file are also reported to the user
 ..............................How to Run............................
Download or clone the repository and make sure all files are in the same folder
Open a terminal in that folder
Run the program!!!
Use the menu by typing the number of an option and press enter
Choosing Exit saves your data automatically before closing
## File Structure
home-energy-monitor
|.. appliance.py      # Appliance parent class and child classes
|.. main.py           # Menu, user input, file handling, and reports
|.. README.md         # Project documentation

