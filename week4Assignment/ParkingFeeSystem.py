w = 40
print("=" * w)
print(f"{'PARKING FEE SYSTEM':^40}")
print("=" * w)


vehicle_type = input("Vehicle Type (motorcycle/car/bus): ").lower()
hours = float(input("Parking Duration (hours): "))

if vehicle_type == "motorcycle":
    first_hour = 1.0
    extra_hour = 0.5
elif vehicle_type == "car":
    first_hour = 2.0
    extra_hour = 1.0
elif vehicle_type == "bus":
    first_hour = 3.0
    extra_hour = 2.0
else:
    first_hour = 0
    extra_hour = 0

if first_hour == 0:
    total_fee = 0
    description = "Invalid Vehicle Type"
else:
    if hours <= 1:
        total_fee = first_hour
    else:
        total_fee = first_hour + (hours - 1) * extra_hour
    description = f"Total for {hours:.1f} hours"

print("_" * w)
print(f"{'PARKING RECEIPT':^40}")
print("-" * w)
print(f" {'Vehicle Type':<20} {vehicle_type.capitalize():>17} ")
print(f" {'Duration':<20} {hours:>12.1f} hours ")
print("-" * w)

if first_hour > 0:
    print(f" {'First Hour Rate':<20} ${first_hour:>16.2f} ")
    print(f" {'Add. Hour Rate':<20} ${extra_hour:>16.2f} ")
    print("-" * w)
    print(f" {'TOTAL FEE':<20} ${total_fee:>16.2f} ")
else:
    print(f"{description:^40}")

print("_" * w)