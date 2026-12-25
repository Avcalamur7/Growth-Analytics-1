"""Funnel: view -> cart -> purchase, overall and by category and price band."""
import matplotlib.pyplot as plt
import pandas as pd

events = pd.read_csv("data/sample.csv").drop_duplicates()
events["category_code"] = events["category_code"].fillna("unknown")
# "electronics.smartphone" -> "electronics"
events["category"] = events["category_code"].str.split(".").str[0]

# One row per user + product, with True/False for each step
done = pd.crosstab([events["user_id"], events["product_id"]], events["event_type"]) > 0
done = done.reindex(columns=["view", "cart", "purchase"], fill_value=False)
# Each step only counts if the earlier ones happened
done["cart"] = done["view"] & done["cart"]
done["purchase"] = done["cart"] & done["purchase"]
done = done[done["view"]]

# 1. Overall funnel
totals = done[["view", "cart", "purchase"]].sum()
print(totals, "\n")
totals.plot(kind="bar", title="User-product pairs at each step", rot=0)
plt.tight_layout()
plt.savefig("reports/funnel.png")


# 2. Compare groups
def rates(column):
    table = done.groupby(column, observed=True)[["view", "cart", "purchase"]].sum()
    table["view_to_cart_%"] = (table["cart"] / table["view"] * 100).round(1)
    table["cart_to_buy_%"] = (table["purchase"] / table["cart"] * 100).round(1)
    return table.sort_values("view", ascending=False)


info = events.groupby(["user_id", "product_id"])[["category", "price","brand"]].first()
done = done.join(info)
done["price_band"] = pd.qcut(done["price"], 4, labels=["cheapest", "low", "high", "priciest"])

print(rates("category").head(8), "\n")
print(rates("price_band"))

# 3. Brand comparison

done["brand"] = done["brand"].fillna("unknown")

print("\nBrand comparison:")
print(rates("brand").head(10))
