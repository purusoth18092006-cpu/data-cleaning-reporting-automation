"""
Data Cleaning & Reporting Automation Pipeline
-------------------------------------------
Automatically cleans messy CSV data (missing values, duplicates, inconsistent casing/dates),
generates structured CSV/Markdown/Excel reports, and exports visual summaries.
"""

import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def parse_mixed_dates(series: pd.Series) -> pd.Series:
    """Parse heterogeneous date strings cleanly across pandas versions."""
    cleaned = series.astype(str).str.strip().str.replace(".", "-", regex=False)
    try:
        return pd.to_datetime(cleaned, format="mixed", errors="coerce")
    except (TypeError, ValueError):
        return pd.to_datetime(cleaned, errors="coerce")


def clean_dataset(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean raw orders dataset and return cleaned DataFrame plus audit statistics."""
    df = raw_df.copy()

    # Coerce numeric columns first so invalid strings like "N/A" are counted as missing
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")

    audit = {
        "raw_rows": len(df),
        "raw_missing_cells": int(df.isna().sum().sum()),
        "raw_duplicate_rows": int(df.duplicated(subset=["Order_ID"]).sum()),
    }

    # 1. Remove duplicate order records
    df = df.drop_duplicates(subset=["Order_ID"], keep="first").reset_index(drop=True)

    # 2. Standardize text formatting and whitespace
    for col in ["Customer_Name", "Category", "Region", "Order_Status"]:
        df[col] = df[col].astype("string").str.strip().str.title()
    df["Customer_Email"] = df["Customer_Email"].astype("string").str.strip().str.lower()

    # 3. Parse and normalize dates
    df["Order_Date"] = parse_mixed_dates(df["Order_Date"])
    df = df.dropna(subset=["Order_Date"]).sort_values("Order_Date").reset_index(drop=True)

    # 4. Fix negative quantities and impute missing numeric & categorical values
    df["Quantity"] = df["Quantity"].abs()
    df["Region"] = df["Region"].fillna(df["Region"].mode().iloc[0])

    df["Quantity"] = df["Quantity"].fillna(
        df.groupby("Category")["Quantity"].transform("median")
    ).fillna(df["Quantity"].median())

    df["Unit_Price"] = df["Unit_Price"].fillna(
        df.groupby("Category")["Unit_Price"].transform("median")
    ).fillna(df["Unit_Price"].median())

    df["Quantity"] = df["Quantity"].round().astype(int)
    df["Unit_Price"] = df["Unit_Price"].round(2)
    df["Total_Revenue"] = (df["Quantity"] * df["Unit_Price"]).round(2)

    audit["clean_rows"] = len(df)
    audit["clean_missing_cells"] = int(df.isna().sum().sum())
    audit["clean_duplicate_rows"] = int(df.duplicated(subset=["Order_ID"]).sum())
    return df, audit


def generate_reports(df: pd.DataFrame, audit: dict, output_dir: str = "reports") -> dict:
    """Create summary CSVs, optional Excel workbook, and Markdown report."""
    os.makedirs(output_dir, exist_ok=True)

    cleaned_path = os.path.join(output_dir, "cleaned_orders_data.csv")
    df.to_csv(cleaned_path, index=False)

    category_summary = (
        df.groupby("Category", as_index=False)
        .agg(
            Total_Orders=("Order_ID", "count"),
            Total_Units=("Quantity", "sum"),
            Total_Revenue=("Total_Revenue", "sum"),
            Avg_Order_Value=("Total_Revenue", "mean"),
        )
        .sort_values("Total_Revenue", ascending=False)
        .round(2)
    )
    category_summary.to_csv(os.path.join(output_dir, "category_summary_report.csv"), index=False)

    region_summary = (
        df.groupby("Region", as_index=False)
        .agg(
            Total_Orders=("Order_ID", "count"),
            Total_Revenue=("Total_Revenue", "sum"),
        )
        .sort_values("Total_Revenue", ascending=False)
        .round(2)
    )
    region_summary.to_csv(os.path.join(output_dir, "region_summary_report.csv"), index=False)

    # Optional Excel export if openpyxl is installed
    excel_path = os.path.join(output_dir, "automated_summary_report.xlsx")
    try:
        with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
            df.to_excel(writer, sheet_name="Cleaned_Data", index=False)
            category_summary.to_excel(writer, sheet_name="Category_Summary", index=False)
            region_summary.to_excel(writer, sheet_name="Region_Summary", index=False)
    except ImportError:
        print("Note: openpyxl not installed; skipped .xlsx export (CSV & Markdown reports saved).")

    # Automated Markdown summary report
    total_revenue = df["Total_Revenue"].sum()
    top_category = category_summary.iloc[0]["Category"]
    top_region = region_summary.iloc[0]["Region"]

    md_lines = [
        "# Automated Data Quality & Sales Summary Report",
        "",
        "## 1. Data Cleaning Audit",
        f"- **Raw Rows:** {audit['raw_rows']} -> **Cleaned Rows:** {audit['clean_rows']}",
        f"- **Duplicate Rows Removed:** {audit['raw_duplicate_rows']}",
        f"- **Missing Cells Handled:** {audit['raw_missing_cells']} -> {audit['clean_missing_cells']} remaining",
        "",
        "## 2. Key Business Metrics",
        f"- **Total Clean Orders:** {len(df)}",
        f"- **Total Revenue:** ${total_revenue:,.2f}",
        f"- **Top Performing Category:** {top_category}",
        f"- **Top Performing Region:** {top_region}",
        "",
        "## 3. Revenue by Category",
        category_summary.to_string(index=False),
    ]
    md_path = os.path.join(output_dir, "data_quality_summary.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")

    return {"category_summary": category_summary, "region_summary": region_summary}


def generate_visualizations(
    category_summary: pd.DataFrame,
    region_summary: pd.DataFrame,
    audit: dict,
    output_dir: str = "reports",
) -> None:
    """Export automated PNG charts summarizing revenue and data quality improvements."""
    os.makedirs(output_dir, exist_ok=True)

    # 1. Revenue by Category
    plt.figure(figsize=(8, 4.8))
    plt.bar(category_summary["Category"], category_summary["Total_Revenue"], color="#2563eb")
    plt.title("Total Revenue by Product Category", fontsize=13, fontweight="bold")
    plt.xlabel("Category")
    plt.ylabel("Total Revenue ($)")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "revenue_by_category.png"), dpi=150)
    plt.close()

    # 2. Revenue by Region
    plt.figure(figsize=(8, 4.8))
    plt.bar(region_summary["Region"], region_summary["Total_Revenue"], color="#10b981")
    plt.title("Total Revenue by Region", fontsize=13, fontweight="bold")
    plt.xlabel("Region")
    plt.ylabel("Total Revenue ($)")
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "revenue_by_region.png"), dpi=150)
    plt.close()

    # 3. Data Quality Before vs After
    labels = ["Missing Cells", "Duplicate Rows"]
    before = [audit["raw_missing_cells"], audit["raw_duplicate_rows"]]
    after = [audit["clean_missing_cells"], audit["clean_duplicate_rows"]]
    x = range(len(labels))
    width = 0.35

    plt.figure(figsize=(7.5, 4.5))
    plt.bar([i - width / 2 for i in x], before, width=width, label="Before Cleaning", color="#ef4444")
    plt.bar([i + width / 2 for i in x], after, width=width, label="After Cleaning", color="#22c55e")
    plt.xticks(list(x), labels)
    plt.title("Data Quality Audit: Before vs After Automation", fontsize=13, fontweight="bold")
    plt.ylabel("Count")
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "data_quality_before_after.png"), dpi=150)
    plt.close()


def main() -> None:
    raw_df = pd.read_csv("raw_orders_data.csv")
    cleaned_df, audit = clean_dataset(raw_df)
    summaries = generate_reports(cleaned_df, audit, output_dir="reports")
    generate_visualizations(
        summaries["category_summary"], summaries["region_summary"], audit, output_dir="reports"
    )
    print("Automation completed successfully!")
    print(f"Audit Summary: {audit}")
    print("Reports and charts saved in ./reports/")


if __name__ == "__main__":
    main()
