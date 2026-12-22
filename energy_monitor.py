
# ENERGY MONITORING SYSTEM
# VLSI DESIGN INTERNSHIP - TASK 1

print("================================")
print("   ENERGY MONITORING SYSTEM")
print("================================")

# Get simulated sensor readings
print("\nEnter Sensor Readings")

voltage = float(input("Enter Voltage (V): "))
current = float(input("Enter Current (A): "))
power_factor = float(input("Enter Power Factor (0 to 1): "))
time_hours = float(input("Enter Operating Time (hours): "))

# Validate input values
if voltage < 0 or current < 0 or time_hours < 0:
    print("Error: Values cannot be negative.")

elif power_factor < 0 or power_factor > 1:
    print("Error: Power factor must be between 0 and 1.")

else:
    # Calculate electrical power
    power = voltage * current * power_factor

    # Calculate energy consumption
    energy = (power * time_hours) / 1000

    # Display results
    print("\n================================")
    print("       MONITORING RESULTS")
    print("================================")

    print("Voltage:", voltage, "V")
    print("Current:", current, "A")
    print("Power Factor:", power_factor)
    print("Operating Time:", time_hours, "hours")

    print("--------------------------------")
    print("Power Consumption:", power, "W")
    print("Energy Consumption:", energy, "kWh")

    print("\nSimulation Completed Successfully!")
