"""The online shop prices inside the app (final-term extension).

OnlinePrices reads the files made by online_data.py and online_analysis.py and answers the
questions the Online Shops tab asks: search the products, compare the ten staples with the
WFP market prices, and check whether a price is fair.
"""

from pathlib import Path

import numpy as np
import pandas as pd

import config
import online_data
from validators import BazarError, validate_price

ALL_STORES = "All stores"
ALL_CATEGORIES = "All categories"


def robust_spread(residual) -> float:
    """1.4826 x the median absolute deviation (the same as online_analysis.robust_spread)."""
    residual = np.asarray(residual, dtype=float)
    return float(1.4826 * np.median(np.abs(residual - np.median(residual))))


class OnlinePrices:
    def __init__(self, folder: Path = config.ONLINE_FOLDER,
                 market_file: Path = config.DATA_FOLDER / config.DATASET_FILE):
        self.folder = Path(folder)
        self.market_file = Path(market_file)
        self.products = pd.DataFrame()
        self.staples = pd.DataFrame()
        self.problems = []
        self.model = None
        self.spread = None
        self.load()

    def load(self) -> None:
        clean_file = self.folder / config.ONLINE_CLEAN_FILE.name
        check_file = self.folder / config.ONLINE_PRICE_CHECK_FILE.name
        staples_file = self.folder / config.ONLINE_STAPLES_FILE.name
        try:
            self.products = online_data.load_clean(clean_file)
        except FileNotFoundError:
            self.problems.append("No online shop data yet. Run 'python online_data.py' and "
                                 "'python online_analysis.py' first.")
            return

        self.products["fair_price"] = np.nan
        self.products["level"] = ""
        try:
            checked = pd.read_csv(check_file)
        except FileNotFoundError:
            self.problems.append("No fair prices yet. Run 'python online_analysis.py'.")
        else:
            keys = ["store", "product_key", "price"]
            checked = checked.drop_duplicates(keys)[keys + ["fair_price", "level"]]
            merged = self.products.drop(columns=["fair_price", "level"]).merge(
                checked, on=keys, how="left")
            merged["level"] = merged["level"].fillna("")
            self.products = merged
            # The spread of log(price / fair price) turns a difference into a z-score.
            has_fair = merged["fair_price"].notna()
            residual = np.log(merged.loc[has_fair, "price"] / merged.loc[has_fair, "fair_price"])
            self.spread = robust_spread(residual) if has_fair.sum() > 1 else None

        try:
            self.staples = pd.read_csv(staples_file, index_col=0)
        except FileNotFoundError:
            self.problems.append("No staple comparison yet. Run 'python online_analysis.py'.")

    def has_data(self) -> bool:
        return not self.products.empty

    def stores(self) -> list:
        return [ALL_STORES, *online_data.STORE_FILES]

    def categories(self) -> list:
        return [ALL_CATEGORIES, *online_data.CATEGORIES]

    def search(self, text: str = "", store: str = ALL_STORES,
               category: str = ALL_CATEGORIES) -> pd.DataFrame:
        if not self.has_data():
            return self.products
        found = self.products
        if store and store != ALL_STORES:
            found = found[found["store"] == store]
        if category and category != ALL_CATEGORIES:
            found = found[found["category"] == category]
        for word in text.lower().split():
            found = found[found["name"].str.lower().str.contains(word, regex=False)]
        return found.sort_values(["base_unit", "unit_price", "price"], na_position="last")

    def summary(self) -> dict:
        if not self.has_data():
            return {"products": 0, "stores": 0, "staples": 0}
        return {
            "products": len(self.products),
            "stores": self.products["store"].nunique(),
            "staples": int(self.products["staple_id"].notna().sum()),
        }

    def train_model(self) -> None:
        """Fit the price model on every product that is not an outlier (a few seconds)."""
        import online_analysis

        usable = self.products[~self.products["is_outlier"]]
        if len(usable) < 50:
            raise BazarError("There are not enough online products to train the price model.")
        self.model = online_analysis.PriceModel().fit(online_analysis.model_table(usable),
                                                      np.log(usable["price"]))
        if self.spread is None:
            residual = np.log(usable["price"]) - self.model.predict(
                online_analysis.model_table(usable))
            self.spread = robust_spread(residual)

    def check_price(self, name: str, store: str, price_text) -> dict:
        """Fair price for a product name in a store, and the alert level of the given price."""
        import online_analysis

        name = online_data.tidy_text(name)
        if len(name) < 3:
            raise BazarError("Please type the product name, for example 'Teer Sugar 1kg'.")
        if store not in online_data.STORE_FILES:
            raise BazarError("Please choose one of the four stores.")
        price = validate_price(price_text)
        if self.model is None:
            self.train_model()

        value, unit = online_data.parse_size(name)
        row = pd.DataFrame([{
            "name": name, "store": store, "price": price,
            "category": online_data.find_category(name, store),
            "base_unit": online_data.BASE_UNIT.get(unit),
            "quantity": value * online_data.TO_BASE[unit] if unit else np.nan,
            "is_promo": bool(online_data.PROMO_PATTERN.search(name.lower())),
        }])
        fair = float(np.exp(self.model.predict(online_analysis.model_table(row))[0]))
        z = (np.log(price) - np.log(fair)) / self.spread
        return {
            "name": name, "store": store, "price": price, "fair_price": fair,
            "category": row.loc[0, "category"],
            "size": f"{value:g} {unit}" if unit else "not found",
            "percent": (price / fair - 1) * 100, "z": float(z),
            "level": online_analysis.price_level(z),
        }
