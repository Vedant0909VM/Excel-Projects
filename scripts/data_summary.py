"""
Excel Dashboards KPI Verification & Data Summary Script
-------------------------------------------------------
Programmatically validates headline KPIs, regional breakdowns, and cohort
aggregations for both Excel business intelligence workbooks:
  1. Excel 1 Dashboard.xlsx (Financial & Sales Performance)
  2. Excel 2 Dashboard.xlsx (Manufacturing & Production Operations)
"""

import pandas as pd


def summarize_financial_dashboard(filepath: str = "Excel 1 Dashboard.xlsx") -> None:
    """Compute and display core financial KPIs from the Sales & Finance dataset."""
    df = pd.read_excel(filepath, sheet_name="Data")

    total_revenue = df["Revenue"].sum()
    total_expenses = df["Expenses"].sum()
    total_profit = df["Profit"].sum()
    profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0.0
    avg_discount = df["Discount"].mean() * 100

    print("=" * 65)
    print("FINANCIAL & SALES DASHBOARD KPI SUMMARY (Excel 1 Dashboard)")
    print("=" * 65)
    print(f"Total Transactions : {len(df):,}")
    print(f"Total Revenue      : {total_revenue:,.2f}")
    print(f"Total Expenses     : {total_expenses:,.2f}")
    print(f"Total Profit       : {total_profit:,.2f}")
    print(f"Net Profit Margin  : {profit_margin:.2f}%")
    print(f"Average Discount   : {avg_discount:.2f}%")

    print("\n--- Revenue & Profit by Region ---")
    region_summary = (
        df.groupby("Region")[["Revenue", "Expenses", "Profit"]]
        .sum()
        .sort_values(by="Profit", ascending=False)
    )
    print(region_summary.to_string())

    print("\n--- Profit by Customer Segment & Department ---")
    segment_summary = (
        df.groupby(["Customer_Segment", "Department"])["Profit"]
        .sum()
        .unstack(fill_value=0)
    )
    print(segment_summary.to_string())


def summarize_production_dashboard(filepath: str = "Excel 2 Dashboard.xlsx") -> None:
    """Compute and display operational KPIs from the Production dataset."""
    df = pd.read_excel(filepath, sheet_name="Production Dataset")

    total_units = df["UnitsProduced"].sum()
    total_cost = df["TotalCost"].sum()
    avg_unit_cost = (total_cost / total_units) if total_units else 0.0

    print("\n" + "=" * 65)
    print("MANUFACTURING & PRODUCTION KPI SUMMARY (Excel 2 Dashboard)")
    print("=" * 65)
    print(f"Production Batches : {len(df):,}")
    print(f"Total Units Made   : {total_units:,}")
    print(f"Total Cost         : {total_cost:,.2f}")
    print(f"Avg Cost per Unit  : {avg_unit_cost:,.2f}")

    print("\n--- Production Output & Cost by Product Type ---")
    product_summary = (
        df.groupby("ProductType")[["UnitsProduced", "TotalCost"]]
        .sum()
        .assign(CostPerUnit=lambda x: (x["TotalCost"] / x["UnitsProduced"]).round(2))
        .sort_values(by="UnitsProduced", ascending=False)
    )
    print(product_summary.to_string())

    print("\n--- Units Produced by Workforce Age Group & Region ---")
    cohort_summary = (
        df.groupby(["Age Groups", "Region"])["UnitsProduced"]
        .sum()
        .unstack(fill_value=0)
    )
    print(cohort_summary.to_string())


if __name__ == "__main__":
    summarize_financial_dashboard()
    summarize_production_dashboard()
