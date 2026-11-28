
import numpy as np

# =====================================
# 1. GENERATE RANDOM TEMPERATURE DATA
# =====================================

# Generate 50 random temperatures between -10 and 50 °C
temperatures = np.random.uniform(-10, 50, 50)

# Round temperatures to 2 decimal places
temperatures = np.round(temperatures, 2)


# =====================================
# 2. DISPLAY ORIGINAL DATA
# =====================================

print("TEMPERATURE MONITORING SYSTEM")
print("=" * 40)

print("\nOriginal temperature measurements:")

for i, temperature in enumerate(temperatures, start=1):
    print(f"Measurement {i}: {temperature} °C")


# =====================================
# 3. CALCULATE STATISTICS
# =====================================

average_temperature = np.mean(temperatures)
minimum_temperature = np.min(temperatures)
maximum_temperature = np.max(temperatures)


# =====================================
# 4. SORT TEMPERATURE VALUES
# =====================================

# =====================================
# 4. TEMPERATURE CONVERSIONS
# =====================================

# Convert Celsius to Fahrenheit
temperatures_f = temperatures * 9/5 + 32

# Convert Celsius to Kelvin
temperatures_k = temperatures + 273.15

# Round converted values to 2 decimal places
temperatures_f = np.round(temperatures_f, 2)
temperatures_k = np.round(temperatures_k, 2)


sorted_temperatures = np.sort(temperatures)


# =====================================
# 5. DISPLAY RESULTS
# =====================================

print("\nTEMPERATURE CONVERSIONS")
print("=" * 40)

for i in range(50):
    print(
        f"Measurement {i+1}: "
        f"{temperatures[i]} °C | "
        f"{temperatures_f[i]} °F | "
        f"{temperatures_k[i]} K"
    )


print("\nTEMPERATURE STATISTICS")
print("=" * 40)

print(f"Average temperature: {average_temperature:.2f} °C")
print(f"Minimum temperature: {minimum_temperature:.2f} °C")
print(f"Maximum temperature: {maximum_temperature:.2f} °C")

print("\nSorted temperatures (lowest to highest):")

print(sorted_temperatures)
