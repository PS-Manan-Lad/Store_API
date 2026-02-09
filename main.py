from fastapi import FastAPI
import pandas as pd

app = FastAPI(title="Supermart Sales API")

CSV_PATH = "data/Supermart_Grocery_Sales.csv"

@app.get("/health")
def health_check():
    return {"status": "UP"}

@app.get("/sales/raw")
def get_raw_sales():
    df = pd.read_csv(CSV_PATH)
    return df.to_dict(orient="records")

@app.get("/sales/by-category")
def sales_by_category():
    df = pd.read_csv(CSV_PATH)
    result = (
        df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )
    return result.to_dict(orient="records")

@app.get("/sales/by-region")
def sales_by_region():
    df = pd.read_csv(CSV_PATH)
    result = (
        df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )
    return result.to_dict(orient="records")

@app.get("/sales/monthly")
def monthly_sales():
    df = pd.read_csv(CSV_PATH)
    df["Order Date"] = pd.to_datetime(df["Order Date"], format='mixed')
    df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

    result = (
        df.groupby("Month")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Month")
    )
    return result.to_dict(orient="records")
    
@app.get("/sales/top")
def get_top_sales():
    df = pd.read_csv(CSV_PATH)
    return df.head(20).to_dict(orient="records")
