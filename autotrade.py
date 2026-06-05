from datetime import datetime

CURRENT_YEAR = datetime.now().year

COUNTRIES = {
    "USA": {
        "ship": 3000,
        "container": 4500,
        "truck": 6000
    },
    "Germany": {
        "ship": 2200,
        "container": 3500,
        "truck": 4000
    },
    "Japan": {
        "ship": 2800,
        "container": 4200,
        "truck": 5500
    },
    "Georgia": {
        "truck": 800,
        "train": 1200
    }
}


def calculate_car():
    print("\n=== CAR IMPORT CALCULATOR ===\n")

    country = input("Country: ")

    if country not in COUNTRIES:
        print("Country not found.")
        return None

    brand = input("Brand: ")
    model = input("Model: ")

    year = int(input("Year: "))
    engine = float(input("Engine (L): "))

    fuel = input(
        "Fuel (petrol/diesel/hybrid/electric): "
    ).lower()

    price = float(input("Car price ($): "))

    print("\nAvailable transport methods:")

    methods = list(COUNTRIES[country].keys())

    for i, method in enumerate(methods, start=1):
        print(f"{i}. {method}")

    choice = int(input("Choose: "))

    transport_method = methods[choice - 1]
    transport_cost = COUNTRIES[country][transport_method]

    age = CURRENT_YEAR - year

    # customs
    if engine <= 1.6:
        customs_rate = 0.12
    elif engine <= 2.5:
        customs_rate = 0.18
    else:
        customs_rate = 0.25

    if age > 10:
        customs_rate += 0.05

    customs_fee = price * customs_rate

    # eco discounts
    if fuel == "electric":
        customs_fee *= 0.50
    elif fuel == "hybrid":
        customs_fee *= 0.80

    vat = price * 0.20

    insurance = price * 0.02

    documents = 300

    total = (
        price
        + customs_fee
        + vat
        + insurance
        + documents
        + transport_cost
    )

    result = {
        "country": country,
        "brand": brand,
        "model": model,
        "year": year,
        "engine": engine,
        "fuel": fuel,
        "price": price,
        "transport": transport_method,
        "transport_cost": transport_cost,
        "customs": customs_fee,
        "vat": vat,
        "insurance": insurance,
        "documents": documents,
        "total": total,
    }

    print("\n========== RESULT ==========")
    print(f"Country: {country}")
    print(f"Car: {brand} {model}")
    print(f"Year: {year}")
    print(f"Engine: {engine}L")
    print(f"Fuel: {fuel}")
    print(f"Transport: {transport_method}")
    print(f"Car price: ${price:,.2f}")
    print(f"Customs: ${customs_fee:,.2f}")
    print(f"VAT: ${vat:,.2f}")
    print(f"Insurance: ${insurance:,.2f}")
    print(f"Documents: ${documents:,.2f}")
    print(f"Transport: ${transport_cost:,.2f}")
    print("-----------------------------")
    print(f"TOTAL: ${total:,.2f}")

    return result


def save_result(data):
    if not data:
        return

    filename = (
        f"{data['brand']}_{data['model']}.txt"
    )

    with open(filename, "w", encoding="utf-8") as f:
        f.write("CAR IMPORT REPORT\n")
        f.write("=" * 40 + "\n")
        for key, value in data.items():
            f.write(f"{key}: {value}\n")

    print(f"\nSaved: {filename}")


def compare_cars():
    print("\nCAR #1")
    car1 = calculate_car()

    print("\nCAR #2")
    car2 = calculate_car()

    if not car1 or not car2:
        return

    print("\n========== COMPARISON ==========")

    print(
        f"{car1['brand']} {car1['model']} -> "
        f"${car1['total']:,.2f}"
    )

    print(
        f"{car2['brand']} {car2['model']} -> "
        f"${car2['total']:,.2f}"
    )

    difference = abs(
        car1["total"] - car2["total"]
    )

    if car1["total"] < car2["total"]:
        winner = (
            f"{car1['brand']} {car1['model']}"
        )
    else:
        winner = (
            f"{car2['brand']} {car2['model']}"
        )

    print(f"\nCheaper option: {winner}")
    print(f"Difference: ${difference:,.2f}")


while True:
    print("\n========== MENU ==========")
    print("1. Calculate import cost")
    print("2. Compare two cars")
    print("3. Save last result")
    print("4. Exit")

    option = input("\nChoose option: ")

    if option == "1":
        last_result = calculate_car()

    elif option == "2":
        compare_cars()

    elif option == "3":
        try:
            save_result(last_result)
        except NameError:
            print("No calculation found.")

    elif option == "4":
        print("Goodbye.")
        break

    else:
        print("Invalid option.")