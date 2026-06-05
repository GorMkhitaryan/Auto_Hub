import matplotlib.pyplot as plt

def show_graph():
    print("=== CAR COST GRAPH ===")

    price = float(input("Car price: "))
    customs = float(input("Customs: "))
    vat = float(input("VAT: "))
    transport = float(input("Transport: "))
    insurance = float(input("Insurance: "))
    docs = float(input("Documents: "))

    labels = [
        "Price",
        "Customs",
        "VAT",
        "Transport",
        "Insurance",
        "Docs"
    ]

    values = [
        price,
        customs,
        vat,
        transport,
        insurance,
        docs
    ]

    plt.figure(figsize=(10, 5))
    plt.bar(labels, values)

    plt.title("Car Import Cost Graph")
    plt.ylabel("USD")

    plt.xticks(rotation=30)

    plt.show()


show_graph()