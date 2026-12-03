# main.py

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
