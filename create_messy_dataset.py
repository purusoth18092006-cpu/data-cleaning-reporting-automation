"""Generate a sample messy sales orders CSV dataset for cleaning and reporting automation."""

import pandas as pd


def create_messy_dataset(output_path: str = "raw_orders_data.csv") -> pd.DataFrame:
    """Create raw_orders_data.csv containing duplicates, missing values, and formatting inconsistencies."""
    rows = [
        ("ORD-1001", "2025-01-05", "  aarav sharma ", "AARAV@EXAMPLE.COM", " electronics ", "north", 2, 450.00, "completed"),
        ("ORD-1002", "01/08/2025", "Priya Nair", "priya.nair@example.com", "HOME & KITCHEN", "South ", 1, 180.50, "Completed"),
        ("ORD-1003", "2025-01-10", "Rohan Verma", "rohan@example.com", "Fashion", "East", None, 75.00, "PENDING"),
        ("ORD-1004", "2025.01.12", "Meera Iyer", "meera@example.com", "ELECTRONICS", "west", 3, 320.00, "Completed"),
        ("ORD-1005", "2025-01-15", "Karthik Raj", "karthik@example.com", "groceries", None, 5, 24.00, "completed"),
        ("ORD-1002", "01/08/2025", "Priya Nair", "priya.nair@example.com", "HOME & KITCHEN", "South ", 1, 180.50, "Completed"),
        ("ORD-1006", "2025-01-18", "Ananya Das", "ananya@example.com", " fashion ", "North", -2, 85.00, "Cancelled"),
        ("ORD-1007", "2025-01-20", "Vikram Singh", "vikram@example.com", "Electronics", "SOUTH", 1, "N/A", "Completed"),
        ("ORD-1008", "2025-01-22", "Sneha Patel", "sneha@example.com", "home & kitchen", "East", 4, 150.00, "Pending"),
        ("ORD-1009", "01/25/2025", "Arjun Menon", "arjun@example.com", "Groceries", "West", 6, 18.50, "COMPLETED"),
        ("ORD-1010", "2025-01-28", "Divya Krishnan", "divya@example.com", "Fashion", "north", 2, 110.00, "Completed"),
        ("ORD-1011", "2025-02-02", "Siddharth Rao", "sid@example.com", "Electronics", "East", 1, 699.00, "completed"),
        ("ORD-1012", "2025-02-05", "Neha Gupta", "neha@example.com", "  groceries ", "South", 8, 22.00, "Completed"),
        ("ORD-1013", "2025.02.09", "Rahul Joshi", "rahul@example.com", "Home & Kitchen", "West", None, 210.00, "pending"),
        ("ORD-1014", "2025-02-12", "Pooja Mehta", "pooja@example.com", "FASHION", "South", 3, 95.00, "Completed"),
        ("ORD-1015", "2025-02-14", "Amitabh Roy", "amitabh@example.com", "Electronics", "North", 2, 520.00, "Completed"),
        ("ORD-1011", "2025-02-02", "Siddharth Rao", "sid@example.com", "Electronics", "East", 1, 699.00, "completed"),
        ("ORD-1016", "02/18/2025", "Kavya Reddy", "kavya@example.com", "Groceries", "East", 10, 15.00, "completed"),
        ("ORD-1017", "2025-02-21", "Manish Kumar", "manish@example.com", "Home & Kitchen", None, 2, 260.00, "Completed"),
        ("ORD-1018", "2025-02-24", "Nandini Bose", "nandini@example.com", "fashion", "West", 4, 65.00, "Cancelled"),
        ("ORD-1019", "2025-03-01", "Varun Kapoor", "varun@example.com", "Electronics", "South", 1, 850.00, "Completed"),
        ("ORD-1020", "2025-03-04", "Ritu Malhotra", "ritu@example.com", "Groceries", "North", 7, None, "Completed"),
        ("ORD-1021", "2025-03-07", "Deepak Chopra", "deepak@example.com", "Home & Kitchen", "East", 3, 195.00, "completed"),
        ("ORD-1022", "03/11/2025", "Swati Desai", "swati@example.com", "Fashion", "South", 2, 130.00, "Pending"),
        ("ORD-1023", "2025-03-14", "Nikhil Sen", "nikhil@example.com", "electronics", "West", 2, 410.00, "Completed"),
        ("ORD-1024", "2025-03-18", "Aishwarya Nair", "aish@example.com", "Groceries", "South", 9, 19.00, "Completed"),
        ("ORD-1025", "2025.03.22", "Harish Bhat", "harish@example.com", "Home & Kitchen", "North", 1, 310.00, "Completed"),
    ]
    columns = [
        "Order_ID",
        "Order_Date",
        "Customer_Name",
        "Customer_Email",
        "Category",
        "Region",
        "Quantity",
        "Unit_Price",
        "Order_Status",
    ]
    df = pd.DataFrame(rows, columns=columns)
    df.to_csv(output_path, index=False)
    print(f"Generated {output_path} with {len(df)} rows.")
    return df


if __name__ == "__main__":
    create_messy_dataset()
