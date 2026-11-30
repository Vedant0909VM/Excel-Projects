# Microsoft Excel Data Analytics & Interactive Dashboards Portfolio
![Microsoft Excel](https://img.shields.io/badge/Microsoft%20Excel-Dashboards-217346?style=flat)
![Power Query](https://img.shields.io/badge/Power%20Query-ETL-107C41?style=flat)
![Pivot Tables](https://img.shields.io/badge/Pivot%20Tables-KPI%20Modeling-2B579A?style=flat)
![Python](https://img.shields.io/badge/Python-pandas-3776AB?style=flat&logo=python&logoColor=white)

A collection of three end-to-end data analysis, ETL cleaning, and executive dashboarding projects built in **Microsoft Excel**. Together, these workbooks demonstrate Power Query data transformation, dynamic formula engineering, multi-dimensional Pivot Tables, interactive Slicers, and KPI visualization across commercial finance, manufacturing operations, and B2B textile sales.

---

## Repository Structure

```text
├── Excel 1 Dashboard.xlsx      # Commercial Revenue, Expense & Profit Interactive Dashboard (2,000 records)
├── Excel 2 Dashboard.xlsx      # Manufacturing & Production Cost Operations Dashboard (120 production runs)
├── Excel Activity.xlsx         # Power Query ETL Cleaning & Daily Textile Payment Analysis (1,636 records)
├── screenshots/                # Dashboard preview images (optional)
└── README.md                   # Project documentation, KPIs & analytical insights
```

---

## Portfolio Summary

| Workbook | Business Domain | Dataset Size | Core Excel Techniques | Headline KPI |
| :--- | :--- | :--- | :--- | :--- |
| **`Excel 1 Dashboard.xlsx`** | Commercial & Financial Analytics | 2,000 transactions (2022–2023) | Multi-sheet Pivot Tables, Slicers, Bar/Line/Area/Pie Charts | **$53.97M** Revenue \| **$20.49M** Profit (37.98% margin) |
| **`Excel 2 Dashboard.xlsx`** | Manufacturing & Operations | 120 production runs (2023–2024) | Nested `IF` segmentation, unit-cost formulas, 3D Pivot Charts | **34,727** Units Produced \| **$3.37M** Production Cost |
| **`Excel Activity.xlsx`** | B2B Textile Sales & ETL | 1,636 cleaned orders (Aug–Sep 2024) | Power Query (`Query1`) ETL, Date × Payment Pivot, Slicers | **$15.80M** Gross Sales \| **900,699** Units Sold |

---

## Project 1: Financial & Commercial Performance Dashboard (`Excel 1 Dashboard.xlsx`)

### Objective
Analyze two years of multi-regional commercial transactions (`2022–2023`) to track revenue, operating expenses, net profit margins, and discount patterns across product lines, departments, customer segments, and payment channels.

### Technical Implementation
* **Data Model (`Data`):** Structured 2,000-row transactional dataset spanning 12 attributes (`Revenue`, `Expenses`, `Profit`, `Category`, `Region`, `Department`, `Product_Line`, `Customer_Segment`, `Payment_Method`, `Discount`).
* **Pivot Architecture (`Pivot 1`–`Pivot 5`, `Sheet2`):** Built 7 Pivot Tables aggregating profit by payment method, revenue by product line, financial P&L by business category, transaction volume by region, average departmental expenses, and Region × Product Line cross-tabulations.
* **Interactive Dashboard (`Dashboard`):** Combined 5 dynamic charts (Bar, Line, Area, and Pie) with interactive Slicers for real-time filtering by department, customer segment, and payment method.

### Key Metrics & Insights
* **Overall P&L:** Generated **$53,965,575** in total revenue against **$33,472,046** in expenses, yielding **$20,493,529** in net profit (**37.98% profit margin**) at a **14.54%** average discount rate.
* **Top Performers:** **Healthcare** led product-line revenue (**$21.86M**), **R&D** generated the highest category profit (**$8.33M**), and **Africa** contributed the highest regional profit (**$8.75M** across 818 transactions).
* **Cost & Payment Mix:** **Cash** payments drove the highest profit (**$9.01M**), while **HR** ($17,352/txn) and **Operations** ($17,174/txn) recorded the highest average departmental expenses.

---

## Project 2: Manufacturing & Production Operations Dashboard (`Excel 2 Dashboard.xlsx`)

### Objective
Evaluate production volume, total manufacturing spend, unit-cost efficiency, manager workload distribution, and workforce demographics across 120 production runs (`September 2023 – September 2024`).

### Technical Implementation
* **Feature Engineering (`Production Dataset`):**
  * **Workforce Age Segmentation:** Classified operators into age brackets (`A1`, `A2`, `A3`) using nested conditional logic: `=IF(I2<=35,"A1",IF(I2<=45,"A2","A3"))`.
  * **Unit Economics:** Computed per-run unit manufacturing cost via `=G2/F2` (`TotalCost / UnitsProduced`).
* **Visual Reporting (`Pivot 1`–`Pivot 4`, `Dashboard`):** Built 4 Pivot Tables feeding 4 3D dashboard charts tracking production cost by product type, task count by manager, monthly/yearly output trends, and average unit cost by product line.

### Key Metrics & Insights
* **Production Scale:** Produced **34,727 units** at a total manufacturing cost of **$3,371,078** (**$132.39** average per-run unit cost; **$97.07** weighted unit cost).
* **Product Line Economics:** **Automobiles** accounted for the highest total spend (**$1.15M** across 46 tasks), while **Furniture** had the highest unit cost (**$180.44/unit**) compared to **Electronics** (**$108.37/unit**).
* **Operational Trends:** **West** region produced **47.6%** of all units (16,523), **Nancy Grey** managed **30.8%** of all tasks (37 of 120), and 2024 output (**23,556 units**) more than doubled late-2023 volume (**11,171 units**).

---

## Project 3: Textile Sales ETL & Payment Trend Analysis (`Excel Activity.xlsx`)

### Objective
Clean raw B2B textile order logs using Power Query and analyze daily revenue inflows across payment methods, fabric categories, regions, and sales representatives.

### Technical Implementation
* **Power Query ETL (`Query1`):** Connected to a 2,000-ID source dataset and filtered out **364** incomplete/duplicate records, producing a clean **1,636-row** analytical table (`August 24, 2024 – September 22, 2024`).
* **Cross-Tabulated Pivot & Slicers (`Sheet2`):** Built a daily time-series Pivot Table breaking down `Sum of TotalAmount` across `Bank Transfer`, `PayPal`, `Credit Card`, and `Cash` with interactive Slicer controls.

### Key Metrics & Insights
* **Sales Volume:** Recorded **$15,798,564.85** in gross revenue across **900,699** fabric units at an average unit price of **$17.40** ($9,656.82 average order value).
* **Product & Regional Demand:** **Woolen Fabric** led revenue (**$5.74M**), **Asia** was the top regional market (**$6.03M**), and **Mike Johnson** led sales performance (**$5.65M**).
* **Payment Breakdown:** **Bank Transfer** (**$4.67M**) and **PayPal** (**$4.59M**) accounted for **58.6%** of total revenue, ahead of **Credit Card** ($3.89M) and **Cash** ($2.65M).

---

## Tools & Skills Demonstrated
* **Microsoft Excel:** Power Query (ETL & Data Cleaning), Pivot Tables, Pivot Charts, Interactive Slicers, Conditional Formulas (`IF`), KPI Dashboard Design
* **Analytical Competencies:** Financial P&L Analysis, Unit-Cost Modeling, Time-Series Trend Tracking, Multi-Dimensional Segmentation

---

## Author
**Vedant Mankar** — [GitHub Profile](https://github.com/Vedant0909VM)
