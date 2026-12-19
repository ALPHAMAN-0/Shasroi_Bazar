import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

import config
import online_analysis
import online_data
from online_manager import OnlinePrices
from validators import BazarError


def make_products(count: int = 80) -> pd.DataFrame:
    """A small clean table: sugar, oil and soap in several sizes at the four stores."""
    rng = np.random.default_rng(1)
    rows = []
    items = [("Teer Sugar", "kg", 110.0, "Sugar, salt & spices"),
             ("Fresh Soyabean Oil", "L", 200.0, "Oil & ghee"),
             ("Lux Soap", "kg", 600.0, "Personal care & beauty")]
    stores = list(online_data.STORE_FILES)
    for number in range(count):
        name, unit, unit_price, category = items[number % 3]
        size = (0.5, 1.0, 2.0, 5.0)[number % 4]
        store = stores[number % 4]
        price = round(unit_price * size * rng.uniform(0.9, 1.1), 2)
        full_name = f"{name} {size:g}{'Ltr' if unit == 'L' else 'kg'} v{number}"
        rows.append({
            "product_key": online_data.product_key(full_name, size, unit),
            "store": store, "name": full_name, "price": price, "size_value": size,
            "size_unit": unit, "quantity": size, "base_unit": unit,
            "unit_price": price / size, "category": category,
            "staple_id": {"Teer Sugar": "SUGAR", "Fresh Soyabean Oil": "OIL"}.get(name),
            "is_promo": False, "has_bangla": False, "name_repeats": 1, "is_outlier": False,
            "image_path": "images/x.webp",
        })
    return pd.DataFrame(rows)


WFP = pd.DataFrame({
    "record_id": ["D1", "D2", "D3"],
    "product_id": ["SUGAR", "SUGAR", "OIL"],
    "market": ["Dhaka Sadar", "Gazipur Sadar", "Dhaka Sadar"],
    "date": pd.to_datetime(["2026-08-15", "2026-08-15", "2026-07-15"]),
    "price": [100.0, 104.0, 190.0],
})


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.data = make_products()

    def test_staple_comparison_uses_newest_market_month(self):
        table = online_analysis.staple_comparison(self.data, WFP)
        self.assertEqual(list(table.index), ["OIL", "SUGAR"])
        self.assertAlmostEqual(table.loc["SUGAR", "wfp_price"], 102.0)
        self.assertIn(table.loc["SUGAR", "cheapest_store"], online_data.STORE_FILES)

    def test_store_comparison(self):
        matched = pd.DataFrame({"Chaldal": [100.0, 50.0, 10.0],
                                "Shwapno": [110.0, 50.0, np.nan]},
                               index=["a|1kg", "b|1kg", "c|1kg"])
        matched.loc["c|1kg", "Shwapno"] = np.nan
        pairs = online_analysis.store_pair_differences(matched.dropna())
        row = pairs.iloc[0]
        self.assertEqual(row["shared_products"], 2)
        self.assertEqual(row["same_price_percent"], 50.0)
        self.assertEqual(row["a_cheaper_percent"], 50.0)

        cheapest = online_analysis.cheapest_store_counts(matched.dropna())
        self.assertEqual(cheapest.loc["Chaldal", "cheapest"], 1)
        self.assertEqual(cheapest.attrs["same_everywhere_percent"], 50.0)

    def test_pack_size_savings(self):
        data = self.data[self.data["staple_id"] == "SUGAR"].copy()
        data["store"] = "Shwapno"
        data["product_key"] = "teer sugar|" + data["quantity"].astype(str)
        savings = online_analysis.pack_size_savings(data)
        self.assertFalse(savings.empty)
        self.assertTrue((savings["large_size"] > savings["small_size"]).all())

    def test_price_levels(self):
        self.assertEqual(online_analysis.price_level(0.2), "Normal")
        self.assertEqual(online_analysis.price_level(config.ONLINE_WATCH_Z), "Watch")
        self.assertEqual(online_analysis.price_level(config.ONLINE_SPIKE_Z + 1), "Spike")

    def test_robust_spread_ignores_one_wild_value(self):
        values = [0.0, 0.1, -0.1, 0.05, -0.05, 50.0]
        self.assertLess(online_analysis.robust_spread(values), 1.0)
        self.assertGreater(np.std(values), 10.0)

    def test_price_model_learns_that_bigger_packs_cost_more(self):
        table = online_analysis.model_table(self.data)
        model = online_analysis.PriceModel(neighbours=3).fit(table, np.log(self.data["price"]))
        small = self.data.iloc[[0]].assign(name="Teer Sugar 1kg", quantity=1.0)
        large = self.data.iloc[[0]].assign(name="Teer Sugar 5kg", quantity=5.0)
        small_price = np.exp(model.predict(online_analysis.model_table(small)))[0]
        large_price = np.exp(model.predict(online_analysis.model_table(large)))[0]
        self.assertGreater(large_price, small_price)


class TestOnlinePrices(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_missing_data_is_reported_not_crashed(self):
        online = OnlinePrices(self.folder)
        self.assertFalse(online.has_data())
        self.assertTrue(online.problems)
        self.assertTrue(online.search("sugar").empty)

    def test_search_and_check_price(self):
        make_products().to_csv(self.folder / config.ONLINE_CLEAN_FILE.name, index=False)
        online = OnlinePrices(self.folder)
        self.assertTrue(online.has_data())
        found = online.search("sugar", store="Chaldal")
        self.assertTrue((found["store"] == "Chaldal").all())
        self.assertTrue(found["name"].str.contains("Sugar").all())

        fair = online.check_price("Teer Sugar 1kg", "Shwapno", "110")
        dear = online.check_price("Teer Sugar 1kg", "Shwapno", "900")
        self.assertGreater(dear["z"], fair["z"])
        self.assertEqual(dear["size"], "1 kg")

    def test_check_price_rejects_bad_input(self):
        make_products().to_csv(self.folder / config.ONLINE_CLEAN_FILE.name, index=False)
        online = OnlinePrices(self.folder)
        with self.assertRaises(BazarError):
            online.check_price("", "Shwapno", "100")
        with self.assertRaises(BazarError):
            online.check_price("Teer Sugar 1kg", "Unknown shop", "100")
        with self.assertRaises(BazarError):
            online.check_price("Teer Sugar 1kg", "Shwapno", "abc")


if __name__ == "__main__":
    unittest.main()
