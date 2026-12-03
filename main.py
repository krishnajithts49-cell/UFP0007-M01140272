# main.py
from appliance import TV,AC,Fridge,WashingMachine
import csv
import os



FILE_NAME = "appliances.csv"

# Dictionary for adding appliances through the menu
APPLIANCE_TYPES = {
    "1": TV,
    "2": AC,
    "3": Fridge,
    "4": WashingMachine
}

# Dictionary for loading appliances from the CSV file
SAVED_TYPES = {
    "Television": TV,
    "Air Conditioner": AC,
    "Refrigerator": Fridge,
    "Washing Machine": WashingMachine
}
def load_data(appliances):

    if not os.path.exists(FILE_NAME):
        return

    try:
        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:
                try:
                    # Identify the correct appliance class
                    appliance_class = SAVED_TYPES[row["type"]]

                    appliance = appliance_class(
                        row["name"],
                        float(row["power"]),
                        float(row["usage_time"]),
                        float(row["rate"])
                    )

                    appliances.append(appliance)

                except (ValueError, KeyError):
                    print("Skipped invalid saved record.")

        print("Saved data loaded successfully.")
    
    except (OSError, csv.Error):
        print("Could not load the saved file.")
def save_data(appliances):
    try:
        with open(FILE_NAME, "w", newline="") as file:

            fieldnames = [
                "type", "name", "power",
                "usage_time", "rate"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            for appliance in appliances:

                writer.writerow({
                    "type": appliance.get_type(),
                    "name": appliance.get_name(),
                    "power": appliance.get_power(),
                    "usage_time": appliance.get_usage_time(),
                    "rate": appliance.get_electricity_rate()
                })

        print("Data saved successfully.")

    except (OSError, csv.Error):
        print("Error saving data.")
       # Get a valid number from the user
def get_number(message, minimum, maximum=None):

    while True:
        try:
            number = float(input(message))

            if number < minimum:
                print("Value is too small.")

            elif maximum is not None and number > maximum:
                print("Value is too large.")

            else:
                return number

        except ValueError:
            print("Please enter a valid number.")
            # Add a new appliance
def add_appliance(appliances):

    print("\n--- ADD APPLIANCE ---")
    print("1. Television")
    print("2. Air Conditioner")
    print("3. Refrigerator")
    print("4. Washing Machine")

    choice = input("Choose appliance type: ").strip()

    if choice not in APPLIANCE_TYPES:
        print("Invalid appliance type.")
        return

    name = input("Enter appliance name: ").strip()

    power = get_number("Enter power (Watts): ", 0.01)
    usage = get_number("Daily usage (Hours): ", 0, 24)
    rate = get_number("Electricity rate per kWh: ", 0)

    try:
        appliance = APPLIANCE_TYPES[choice](
            name, power, usage, rate
        )

        appliances.append(appliance)
        save_data(appliances)
        print("Appliance added successfully.")
    
    except ValueError as error:
        print("Error:", error)