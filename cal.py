import matplotlib.pyplot as plt

print("=== CAR IMPORT CALCULATOR ===\n")

# INPUTS
country = input("Country: ")
brand = input("Brand: ")
model = input("Model: ")

year = int(input("Year: "))
engine = float(input("Engine (L): "))
fuel = input("Fuel (petrol/diesel/hybrid/electric): ").lower()
price = float(input("Car price ($): "))

# TRANSPORT
print("\nTransport options:")
print("1. Ship ($2500)")
print("2. Truck ($3500)")
print("3. Train ($2800)")

t = input("Choose (1-3): ")

if t == "1":
    transport = 2500
elif t == "2":
    transport = 3500
elif t == "3":
    transport = 2800
else:
    transport = 0

# CUSTOMS
if engine <= 1.6:
    rate = 0.12
elif engine <= 2.5:
    rate = 0.18
else:
    rate = 0.25

customs = price * rate

# ECO BONUS
if fuel == "electric":
    customs *= 0.5
elif fuel == "hybrid":
    customs *= 0.8

vat = price * 0.20
insurance = price * 0.02
documents = 300

total = price + customs + vat + transport + insurance + documents

# RESULT OUTPUT
print("\n========== RESULT ==========")
print(f"Car: {brand} {model}")
print(f"Country: {country}")
print(f"Year: {year}")
print(f"Engine: {engine}L")
print(f"Fuel: {fuel}")

print("\n--- COSTS ---")
print(f"Car Price: ${price:.2f}")
print(f"Customs: ${customs:.2f}")
print(f"VAT: ${vat:.2f}")
print(f"Transport: ${transport:.2f}")
print(f"Insurance: ${insurance:.2f}")
print(f"Documents: ${documents:.2f}")

print("----------------------")
print(f"TOTAL: ${total:.2f}")

# GRAPH
labels = ["Price", "Customs", "VAT", "Transport", "Insurance", "Docs"]

values = [
    price,
    customs,
    vat,
    transport,
    insurance,
    documents
]

plt.figure(figsize=(10, 5))
plt.bar(labels, values)

plt.title(f"{brand} {model} Import Cost Breakdown")
plt.ylabel("USD")
plt.xticks(rotation=30)

plt.tight_layout()
plt.show()