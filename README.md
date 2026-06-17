# 📊 Project 2: Exploratory Data Analysis (EDA)
**DecodeLabs Industrial Training | Batch 2026**

---

## 📌 Project Overview

This project is the second milestone of the DecodeLabs Data Analytics Internship.
The goal is to perform an Exploratory Data Analysis (EDA) on a cleaned e-commerce orders dataset to uncover hidden patterns, trends, and outliers — transforming raw numbers into actionable business insights.

---

## 🗂️ Dataset

| Property | Details |
|---|---|
| **File** | `cleaned_dataset.xlsx` |
| **Domain** | E-Commerce Orders |
| **Key Columns** | OrderID, Date, CustomerID, Product, Quantity, UnitPrice, TotalPrice, OrderStatus, PaymentMethod, ReferralSource |

> ⚠️ This dataset was cleaned in Project 1 (Data Cleaning & Preparation) before analysis.

---

## 🎯 Objectives

- Calculate basic descriptive statistics (Mean, Median, Count)
- Detect outliers using the IQR Method
- Analyze trends across products, order statuses, and referral sources
- Measure correlations between numerical variables
- Visualize findings in a clear dashboard

---

## 🛠️ Tools & Libraries

| Tool | Purpose |
|---|---|
| Python 3 | Core language |
| Pandas | Data manipulation |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical plots |
| OpenPyXL | Reading Excel files |

---

## ⚙️ How to Run

**1. Clone the repository**
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

**2. Install dependencies**
```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

**3. Make sure both files are in the same folder**
```
📁 project-folder
   ├── EDA_Project2.py
   ├── cleaned_dataset.xlsx
   └── README.md
```

**4. Run the script**
```bash
python EDA_Project2.py
```

---

## 📈 Key Findings

| # | Observation | Business Insight |
|---|---|---|
| 1 | TotalPrice distribution is right-skewed | Median is a better measure than Mean for pricing strategy |
| 2 | Outliers detected in TotalPrice & UnitPrice | Investigate high-value orders — potential VIP customers or data errors |
| 3 | Top referral sources identified | Focus marketing budget on highest-converting channels |
| 4 | Strong correlation between Quantity and TotalPrice | Expected — confirms data integrity |

---

## 📊 Output

Running the script generates:
- Printed statistics in the terminal
- **`EDA_Dashboard.png`** — a 6-chart visual dashboard including:
  - TotalPrice Distribution (Histogram)
  - Outlier Detection (Boxplot)
  - Orders by Product (Bar Chart)
  - Order Status Distribution (Pie Chart)
  - Referral Sources (Horizontal Bar)
  - Correlation Heatmap

---

## 📁 Project Structure

```
📁 project-folder
   ├── EDA_Project2.py       # Main analysis script
   ├── cleaned_dataset.xlsx  # Input dataset (cleaned in Project 1)
   ├── EDA_Dashboard.png     # Output visualization (generated on run)
   └── README.md             # Project documentation
```

---

## 👤 Author

- **Internship Program:** DecodeLabs Data Analytics — Batch 2026
- **Project:** Milestone 2 — Exploratory Data Analysis

---

*"You are the translator between data and decision." — DecodeLabs*
