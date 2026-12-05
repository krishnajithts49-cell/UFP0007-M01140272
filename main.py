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
        # View all appliances
def view_appliances(appliances):

    print("\n--- REGISTERED APPLIANCES ---")

    if not appliances:
        print("No appliances registered.")
        return

    for index, appliance in enumerate(appliances, start=1):

        print("\nAppliance number:", index)
        print("Type:", appliance.get_type())
        print("Name:", appliance.get_name())
        print("Power:", appliance.get_power(), "Watts")
        print("Daily usage:", appliance.get_usage_time(), "Hours")

        print(
            "Energy:",
            round(appliance.calculate_energy(), 2),
            "kWh"
        )

        print(
            "Cost:",
            round(appliance.calculate_cost(), 2)
        )
               # Search for an appliance
def search_appliance(appliances):

    search_name = input(
        "Enter appliance name to search: "
    ).strip().lower()

    if not search_name:
        print("Search name cannot be empty.")
        return

    found = False

    for appliance in appliances:

        if search_name in appliance.get_name().lower():

            print("\nAppliance found!")
            print("Name:", appliance.get_name())
            print("Type:", appliance.get_type())

            print(
                "Energy:",
                round(appliance.calculate_energy(), 2),
                "kWh"
            )

            print(
                "Cost:",
                round(appliance.calculate_cost(), 2)
            )

            found = True

    if not found:
        print("Appliance not found.")
        # Update appliance information
def update_appliance(appliances):

    view_appliances(appliances)

    if not appliances:
        return

    try:
        number = int(
            input("\nEnter appliance number to update: ")
        )

        if number < 1 or number > len(appliances):
            print("Invalid appliance number.")
            return

        appliance = appliances[number - 1]

        print("\n1. Update name")
        print("2. Update power")
        print("3. Update daily usage time")
        print("4. Update electricity rate")

        choice = input("Choose what to update: ").strip()

        if choice == "1":

            name = input("Enter new name: ").strip()
            appliance.update_name(name)

        elif choice == "2":

            power = get_number(
                "Enter new power (Watts): ", 0.01
            )

            appliance.update_power(power)

        elif choice == "3":

            usage = get_number(
                "Enter new daily usage (Hours): ", 0, 24
            )

            appliance.update_usage_time(usage)

        elif choice == "4":

            rate = get_number(
                "Enter new electricity rate: ", 0
            )

            appliance.update_electricity_rate(rate)

        else:
            print("Invalid choice.")
            return

        save_data(appliances)

        print("Appliance updated successfully.")

    except ValueError as error:
        print("Invalid input:", error)
      # Remove an appliance
def remove_appliance(appliances):

    view_appliances(appliances)

    if not appliances:
        return

    try:
        number = int(
            input("\nEnter appliance number to remove: ")
        )

        if number < 1 or number > len(appliances):
            print("Invalid appliance number.")
            return

        removed = appliances.pop(number - 1)

        save_data(appliances)

        print(
            removed.get_name(),
            "removed successfully."
        )

    except ValueError:
        print("Please enter a valid number.")
        # Display daily energy report
def display_report(appliances):

    if not appliances:
        print("No appliances registered.")
        return

    total_energy = 0
    total_cost = 0

    print("\n========== DAILY ENERGY REPORT ==========")

    for appliance in appliances:

        energy = appliance.calculate_energy()
        cost = appliance.calculate_cost()

        total_energy += energy
        total_cost += cost

        # Polymorphism ,,each child class has its own type
        print("\nAppliance:", appliance.get_type())
        print("Name:", appliance.get_name())

        print(
            "Energy:",
            round(energy, 2),
            "kWh"
        )

        print(
            "Cost:",
            round(cost, 2)
        )

    print("\n=========================================")

    print(
        "TOTAL DAILY ENERGY:",
        round(total_energy, 2),
        "kWh"
    )

    print(
        "TOTAL DAILY COST:",
        round(total_cost, 2)
    )

    print("=========================================")
    # Main menu
def main():

    appliances = []

    # Load previously saved data
    load_data(appliances)

    while True:

        print("\n================================")
        print("       HOME ENERGY MONITOR")
        print("================================")

        print("1. Add appliance")
        print("2. View appliances")
        print("3. Update appliance")
        print("4. Search appliance")
        print("5. Remove appliance")
        print("6. Display daily energy report")
        print("7. Save data")
        print("8. Exit")

        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_appliance(appliances)

        elif choice == "2":
            view_appliances(appliances)

        elif choice == "3":
            update_appliance(appliances)

        elif choice == "4":
            search_appliance(appliances)

        elif choice == "5":
            remove_appliance(appliances)

        elif choice == "6":
            display_report(appliances)

        elif choice == "7":
            save_data(appliances)

        elif choice == "8":

            save_data(appliances)

            print(
                "Thank you for using Home Energy Monitor!"
            )

            break

        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()

