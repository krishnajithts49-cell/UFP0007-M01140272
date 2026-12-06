# Home Energy Monitor - Test Plan

| No. | What I tested | Type | What I typed | What should happen | What happened | Result |
|-----|---------------|------|--------------|--------------------|---------------|--------|
| 1 | Adding a TV | Normal | Add > Television > "Living Room TV" > power 100 > 5 hours > rate 2 | TV gets added and saved to the file | Message "Appliance added successfully." and the TV was in the file | Pass |
| 2 | Daily report with 4 saved appliances | Normal | Menu choice 6 | Energy and cost for each appliance, then totals of 16.6 kWh and 9.8 cost | Totals matched: 16.6 kWh and 9.8 cost | Pass |
| 3 | Search using part of a name in capitals | Normal | Search > KITCHEN | Finds "Kitchen Fridge" even in capitals | "Appliance found!" and it showed Kitchen Fridge, Refrigerator, 3.6 kWh, cost 1.8 | Pass |
| 4 | Changing an appliance's power | Normal | Update > appliance 1 > "2. Update power" > 200 | Power becomes 200 and is saved | "Appliance updated successfully." and the file showed 200.0 | Pass |
| 5 | Removing an appliance from the middle | Normal | Remove > appliance 2 | Bedroom AC is removed, the rest stay | "Bedroom AC removed successfully." and 3 rows were left in the file | Pass |
| 6 | Data still there after restarting | Normal | Add > Television > "Persist TV" > 100 > 5 > rate 2, close the program, reopen, choose 2 (View appliances) | Saved appliance loads again | "Saved data loaded successfully." and Persist TV was in the list | Pass |
| 7 | 24 hours per day (maximum) | Boundary | Add > Television > TV > power 100 > 24 hours > rate 1 | 24 is accepted | Appliance was added | Pass |
| 8 | 25 hours per day (over the maximum) | Boundary | Add > Television > TV > power 100 > 25 (refused), then retry with 5 > rate 2 | 25 is refused and it asks again | "Value is too large." It asked again and accepted 5 | Pass |
| 9 | Power of 0 | Boundary | Add > Television > TV > power 0 (refused), then retry with 100 > 5 hours > rate 2 | 0 is refused and it asks again | "Value is too small." It asked again | Pass |
| 10 | Negative number, then letters, as the power | Invalid | Add > Television > TV > power -5 > abc > 100 > 5 hours > rate 2 | -5 and abc are both refused, 100 is accepted | -5 gave "Value is too small.", abc gave "Please enter a valid number.", then the appliance was added | Pass |
| 11 | Empty appliance name | Invalid | Add > Television > press Enter with no name > power 100 > 5 hours > rate 2 | Name is refused, nothing is added | "Error: Name cannot be empty." Nothing was saved | Pass |
| 12 | Wrong menu choice | Invalid | abc | Error message, then the menu shows again | "Invalid choice. Please try again." | Pass |
| 13 | 24.1 hours per day (just over the maximum) | Boundary | Add > Television > TV > power 100 > 24.1 (refused), then retry with 24 > rate 1 | 24.1 is refused and it asks again | "Value is too large." It asked for the hours again and accepted 24 | Pass |
| 14 | Search for a name that does not exist | Invalid | Search > zzzz | "Appliance not found." and no crash | "Appliance not found." and the menu came back | Pass |
| 15 | Report when the list is empty | Invalid | Start with no appliances, then choose 6 | "No appliances registered." and no crash | "No appliances registered." and the menu came back | Pass |
| 16 | Remove and Update with a number out of range | Invalid | Remove > 99, then Update > 0 | "Invalid appliance number." both times, nothing changes | "Invalid appliance number." both times and the appliance was unchanged | Pass |
| 17 | Start the program with no appliances.csv | Invalid | Rename appliances.csv, run the program | Menu appears with an empty list, no crash | The menu appeared and View appliances said "No appliances registered." | Pass |
| 18 | Adding a different appliance type | Normal | Add > Air Conditioner > "Bedroom AC" > power 1500 > 8 hours > rate 2, then choose 2 (View appliances) | AC is added and shows as Air Conditioner, Energy 12.0 kWh, Cost 24.0 | Type: Air Conditioner, Energy: 12.0 kWh, Cost: 24.0 | Pass |