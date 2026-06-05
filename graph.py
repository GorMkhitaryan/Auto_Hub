import matplotlib.pyplot as plt
import base64
from io import BytesIO

def create_graph(data):
    labels = ["Price", "Customs", "VAT", "Transport", "Insurance", "Docs"]

    values = [
        data["price"],
        data["customs"],
        data["vat"],
        data["transport_cost"],
        data["insurance"],
        data["documents"]
    ]

    plt.figure(figsize=(8, 4))
    plt.bar(labels, values)

    buffer = BytesIO()
    plt.savefig(buffer, format="png")
    buffer.seek(0)

    img = base64.b64encode(buffer.getvalue()).decode()
    plt.close()

    return img