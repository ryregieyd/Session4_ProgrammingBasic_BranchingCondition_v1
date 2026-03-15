usagekWh = float(input("Input usage kWh: "))

limit_low = 100
limit_high = 300

priceLow = 0.10
priceMid = 0.15
priceHigh = 0.20

if usagekWh <= limit_low:
    totalCost = usagekWh * priceLow
elif usagekWh <= limit_high:
    totalCost = usagekWh * priceMid
else:
    totalCost = usagekWh * priceHigh

print("_" * 30, "\n")
print(f"Total Usage : {usagekWh} kWh")
print(f"Total Cost  : ${totalCost:.2f}")
print("_" * 30)