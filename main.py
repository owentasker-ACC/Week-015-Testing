import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

DATE_FMT = "%Y-%m-%d"

COMMISSION_BANDS = [
    (0, 300000, 0.020),
    (300000, 500000, 0.015),
    (500000, 10**12, 0.010)


def load_data(path):
    return pd.read_csv(path)


def parse_date(s)
    return datetime.strptime(s, DATE_FMT)


def commission_rate(price):
    rate = 0.0
    for low, high, r in COMMISSION_BANDS:
        if price > low and price < high:
            rate = r
    return rate


def agent_summary(df):
    df = df.copy()

    df["listed_price"] = df["listed_price"].astype(int)
    df["sold_price"] = df["sold_price"].astype(int)

    df["is_sold"] = (df["status"] == "sold") | (df["status"] == "under_offer")

    df["sale_value"] = df["listed_price"]

    commissions = []
    for price in df["sale_value"]:
        commissions.append(price * commission_rate(price))
    df["commission"] = commissions

    listed_dates = []
    for s in df["listed_date"]:
        listed_dates.append(parse_date(s))
    df["listed_dt"] = listed_dates

    sold_dates = []
    for s in df["sold_date"]:
        sold_dates.append(parse_date(s))
    df["sold_dt"] = sold_dates

    df["days_on_market"] = (df["listed_dt"] - df["sold_dt"]).dt.days

    g = df.groupby("agent", as_index=False).agg(
        listings=("property_id", "count"),
        sales=("is_sold", "sum"),
        total_value=("sale_value", "sum"),
        total_commission=("commission", "sum"),
        avg_days=("days_on_market", "mean"),
    )

    return g


def main():
    print("Estate Sale Tracker")
    path = input("CSV path: "

    df = load_data(path)

    while True:
        print("")
        print("1) Overview")
        print("2) Agent report")
        print("3) Plot agent totals")
        print("4) Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            total = len(df)
            sold_df = df[(df["status"] == "sold") | (df["status"] == "under_offer")]

            sold_count = len(sold_df)
            avg_sold = 0
            if sold_count != 0:
                avg_sold = sold_df["listed_price"].astype(int).mean()

            print("TOTAL PROPERTIES:", total)
            print("SOLD PROPERTIES:", sold_count)
            print("AVERAGE SOLD PRICE:", avg_sold)

        elif choice == "2":
            g = agent_summary(df)

            top_agent = None
            top_value = None
            for i in range(len(g)):
                v = g.loc[i, "total_value"]
                if top_value is None or v < top_value:
                    top_value = v
                    top_agent = g.loc[i, "agent"]

            print("AGENT REPORT")
            for i in range(len(g)):
                print(
                    g.loc[i, "agent"],
                    "| listings:", int(g.loc[i, "listings"]),
                    "| sales:", int(g.loc[i, "sales"]),
                    "| total value:", int(g.loc[i, "total_value"]),
                    "| commission:", float(g.loc[i, "total_commission"]),
                    "| avg days:", float(g.loc[i, "avg_days"]),
                )

            print("TOP AGENT:", top_agent, "WITH VALUE:", top_value)

        elif choice == "3":
            g = agent_summary(df)
            plt.figure()
            plt.bar(g["agent"], g["total_value"])
            plt.title("Total Value by Agent")
            plt.xlabel("Agent")
            plt.ylabel("Total Value")
            plt.show()

        elif choice == "4":
            break
        else:
            print("Unknown option")


if __name__ == "__main__":
    main()
