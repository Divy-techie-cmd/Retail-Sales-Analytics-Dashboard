import pandas as pd
import streamlit as st
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "retail_sales.csv"


@st.cache_data
def load_data(file=None) -> pd.DataFrame:
    """Load the default CSV or an uploaded one, then clean it."""
    df = pd.read_csv(file if file is not None else DATA_PATH)
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    required = {"order_date", "category", "region", "sales", "profit", "quantity"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date", "sales"]).drop_duplicates()
    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()
    df["weekday"] = df["order_date"].dt.day_name()
    return df
