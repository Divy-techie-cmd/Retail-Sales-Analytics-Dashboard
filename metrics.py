import pandas as pd


def kpis(df: pd.DataFrame) -> dict:
    orders = df["order_id"].nunique() if "order_id" in df else len(df)
    sales = df["sales"].sum()
    profit = df["profit"].sum()
    return {
        "Total Sales": sales,
        "Total Profit": profit,
        "Profit Margin %": (profit / sales * 100) if sales else 0,
        "Orders": orders,
        "Avg Order Value": (sales / orders) if orders else 0,
        "Units Sold": int(df["quantity"].sum()),
    }


def monthly_trend(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("month", as_index=False)[["sales", "profit"]].sum()


def by_dim(df: pd.DataFrame, col: str, top: int | None = None) -> pd.DataFrame:
    out = (df.groupby(col, as_index=False)[["sales", "profit", "quantity"]]
             .sum().sort_values("sales", ascending=False))
    return out.head(top) if top else out


def yoy_growth(df: pd.DataFrame):
    yearly = df.groupby("year")["sales"].sum().sort_index()
    if len(yearly) < 2:
        return None
    return (yearly.iloc[-1] / yearly.iloc[-2] - 1) * 100


def rfm(df: pd.DataFrame) -> pd.DataFrame:
    """Simple RFM customer segmentation."""
    if "customer_id" not in df:
        return pd.DataFrame()
    snapshot = df["order_date"].max() + pd.Timedelta(days=1)
    t = df.groupby("customer_id").agg(
        recency=("order_date", lambda s: (snapshot - s.max()).days),
        frequency=("order_id", "nunique"),
        monetary=("sales", "sum"),
    )
    t["R"] = pd.qcut(t["recency"].rank(method="first"), 4, labels=[4, 3, 2, 1]).astype(int)
    t["F"] = pd.qcut(t["frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
    t["M"] = pd.qcut(t["monetary"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
    t["score"] = t["R"] + t["F"] + t["M"]
    t["segment"] = pd.cut(t["score"], [0, 5, 8, 10, 12],
                          labels=["At Risk", "Regular", "Loyal", "Champion"])
    return t.reset_index()
