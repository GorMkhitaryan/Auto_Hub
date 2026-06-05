from datetime import datetime

CURRENT_YEAR = datetime.now().year

COUNTRIES = {
    "USA": {"ship": 3000, "container": 4500, "truck": 6000},
    "Germany": {"ship": 2200, "container": 3500, "truck": 4000},
    "Japan": {"ship": 2800, "container": 4200, "truck": 5500},
    "Georgia": {"truck": 800, "train": 1200}
}


def calculate():
    country = input("Country: ")

    if country not in COUNTRIES:
        print("Country not found")
        return None

    brand = input("Brand: ")
    model = input("Model: ")

    year = int(input("Year: "))
    engine = float(input("Engine (L): "))
    fuel = input("Fuel (petrol/diesel/hybrid/electric): ").lower()
    price = float(input("Price ($): "))

    methods = list(COUNTRIES[country].keys())

    print("\nTransport options:")
    for i, m in enumerate(methods, 1):
        print(f"{i}. {m}")

    choice = int(input("Choose: "))
    transport = methods[choice - 1]
    transport_cost = COUNTRIES[country][transport]

    age = CURRENT_YEAR - year

    if engine <= 1.6:
        rate = 0.12
    elif engine <= 2.5:
        rate = 0.18
    else:
        rate = 0.25

    if age > 10:
        rate += 0.05

    customs = price * rate

    if fuel == "electric":
        customs *= 0.5
    elif fuel == "hybrid":
        customs *= 0.8

    vat = price * 0.20
    insurance = price * 0.02
    documents = 300

    total = price + customs + vat + transport_cost + insurance + documents

    return {
        "brand": brand,
        "model": model,
        "price": price,
        "customs": customs,
        "vat": vat,
        "transport": transport_cost,
        "insurance": insurance,
        "documents": documents,
        "total": total
    }