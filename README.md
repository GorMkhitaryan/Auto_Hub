# 🚗 Car Import Cost Calculator

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Status](https://img.shields.io/badge/status-production--ready-success.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![CLI](https://img.shields.io/badge/interface-command%20line-lightgrey.svg)

---

## 📌 Overview

The **Car Import Cost Calculator** is a Python-based CLI application that estimates the total cost of importing a vehicle from different countries.

It simulates real-world customs logic including:

* Taxes
* Transport fees
* VAT
* Insurance
* Document costs

---

## 🧠 System Flow

```mermaid
flowchart TD
A[Start Program] --> B[Select Country]
B --> C[Enter Car Details]
C --> D[Select Transport Method]
D --> E[Calculate Tax]
E --> F[Apply Discounts]
F --> G[Add VAT + Fees]
G --> H[Compute Total Cost]
H --> I[Show Result]
```

---

## 🚗 Input Flow (User Journey)

```text
1. Choose country
2. Enter car brand & model
3. Enter year of manufacture
4. Enter engine size
5. Choose fuel type
6. Enter car price
7. Select transport method
8. Get final cost breakdown
```

---

## 🖥️ CLI UI Example

```bash
🚗 Car Import Cost Calculator

Select country:
1. USA
2. Germany
3. Japan
4. Georgia

Enter number: 1

Brand: Toyota  
Model: Camry  
Year: 2018  
Engine size (L): 2.0  
Fuel type: petrol  
Price ($): 15000  

Transport method:
1. ship
2. container
3. truck

Enter number: 1
```

---

## 📊 Output Example

```python
{
  "brand": "Toyota",
  "model": "Camry",
  "price": 15000,
  "customs": 2700.0,
  "vat": 3000.0,
  "transport": 3000,
  "insurance": 300.0,
  "documents": 300,
  "total": 24300.0
}
```

---

## ⚙️ Business Logic

### 🧮 Tax Rules

* Engine ≤ 1.6L → 12%
* Engine ≤ 2.5L → 18%
* Engine > 2.5L → 25%

### 📉 Adjustments

* Car age > 10 years → +5% tax
* Electric → 50% discount
* Hybrid → 20% discount

---

## 🌍 Supported Countries

| Country | Transport Options      |
| ------- | ---------------------- |
| USA     | ship, container, truck |
| Germany | ship, container, truck |
| Japan   | ship, container, truck |
| Georgia | truck, train           |

---

## 🏗️ Architecture

```mermaid
flowchart LR
A[Input Layer] --> B[Validation Layer]
B --> C[Calculation Engine]
C --> D[Discount Engine]
D --> E[Output Formatter]
E --> F[Result Display]
```

---

## 📁 Project Structure

```bash
graph.py           # Main application logic
requirements.txt   # Dependencies
README.md          # Documentation
```

---

## 🧾 Key Components

### 1. Input System

Handles all user inputs with validation.

### 2. Calculation Engine

Computes:

* customs tax
* VAT
* transport cost
* insurance
* total price

### 3. Discount Engine

Applies:

* electric discount
* hybrid discount
* age-based tax increase

---

## 🚀 Future Improvements

* 🌐 Web version (Flask / FastAPI)
* 📊 Graph visualization (cost breakdown charts)
* 🤖 AI price prediction model
* 💾 Database history (SQLite)
* 📱 Mobile version

---

## 🧩 Why this project is useful

This project simulates real-world:

* Customs systems
* Import tax calculations
* Logistics pricing models

It can be extended into a real production-level logistics tool.

---

## 👨‍💻 Tech Stack

* Python 3
* Standard Library
* CLI Interface

---

## 📌 Author

Built as a learning + portfolio project for Python development and real-world business logic simulation.

---

## ⭐ If you like this project

Give it a star ⭐ and share it!

