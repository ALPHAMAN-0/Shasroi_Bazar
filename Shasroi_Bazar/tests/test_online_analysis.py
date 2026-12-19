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
    """Choto clean table: char shop e kichu size er chini, tel ar saban."""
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

    def test_random_forest_model_fits_and_predicts(self):
        table = online_analysis.model_table(self.data)
        target = np.log(self.data["price"]).to_numpy()
        model = online_analysis.make_forest_model(components=5, trees=20).fit(table, target)
        predicted = model.predict(table)
        self.assertEqual(len(predicted), len(table))
        self.assertTrue(np.isfinite(predicted).all())
        self.assertGreater(online_analysis.price_errors(target, predicted)["r2_log"], 0.5)


def make_trap_savings(count: int = 120) -> pd.DataFrame:
    """Pack pair: boro size jump + dami choto pack = sosta boro pack; baki trap."""
    rng = np.random.default_rng(3)
    stores = list(online_data.STORE_FILES)
    rows = []
    for number in range(count):
        trap = number % 4 == 0
        ratio = 1.5 if trap else 5.0
        small_unit = 100.0 * rng.uniform(0.9, 1.1)
        # Shop ar category trap er sathe mile na, tai shudhu size ratio diye bojha jay
        rows.append({
            "store": stores[(number // 4) % 4], "product": f"item {number} big",
            "category": ("Oil & ghee", "Dairy", "Pulses")[number % 3], "unit": "kg",
            "small_size": 0.5, "large_size": 0.5 * ratio,
            "small_unit_price": small_unit,
            "large_unit_price": small_unit * (1.2 if trap else 0.85),
            "size_ratio": ratio, "saving_percent": -20.0 if trap else 15.0,
            "base_name": f"item {number}", "sizes": 2,
            "small_promo": False, "large_promo": False,
        })
    return pd.DataFrame(rows)


class TestDataUnderstanding(unittest.TestCase):
    def setUp(self):
        self.data = pd.DataFrame({
            "store": ["Chaldal", "Chaldal", "Chaldal", "Shwapno"],
            "category": ["Soap", "Sugar", "Sugar", "Sugar"],
            "price": [60.0, 10.0, 20.0, 40.0],
            "size_unit": [None, "kg", "kg", "kg"],
            "is_promo": [False, True, False, False],
            "is_outlier": [True, False, False, False],
        })

    def test_overview_counts_filled_and_missing_values(self):
        table = online_analysis.dataset_overview(self.data).set_index("column")
        self.assertEqual(list(table.index), list(self.data.columns))
        self.assertEqual(table.loc["price", "type"], "float64")
        size = table.loc["size_unit"]
        self.assertEqual((size["filled"], size["missing"], size["distinct"]), (3, 1, 1))
        self.assertEqual(size["example"], "kg")

    def test_overview_accepts_an_empty_column(self):
        table = online_analysis.dataset_overview(pd.DataFrame({"note": [None, None]}))
        self.assertEqual(table.loc[0, "missing"], 2)
        self.assertTrue(pd.isna(table.loc[0, "example"]))

    def test_store_summary_numbers(self):
        table = online_analysis.store_summary(self.data)
        chaldal = table.loc["Chaldal"]
        self.assertEqual(chaldal["products"], 3)
        self.assertEqual(chaldal["mean_price"], 30.0)
        self.assertEqual(chaldal["median_price"], 20.0)
        self.assertEqual((chaldal["min_price"], chaldal["max_price"]), (10.0, 60.0))
        self.assertEqual(chaldal["with_pack_size"], 66.7)
        self.assertEqual(chaldal["on_promotion"], 33.3)
        self.assertEqual(chaldal["outliers"], 1)

    def test_store_summary_keeps_all_four_shops(self):
        table = online_analysis.store_summary(self.data)
        self.assertEqual(tuple(table.index), online_analysis.STORES)
        self.assertTrue(pd.isna(table.loc["Arogga", "products"]))

    def test_category_summary_puts_the_biggest_first(self):
        table = online_analysis.category_summary(self.data)
        self.assertEqual(list(table.index), ["Sugar", "Soap"])
        sugar = table.loc["Sugar"]
        self.assertEqual((sugar["products"], sugar["stores"]), (3, 2))
        self.assertEqual((sugar["q1"], sugar["median_price"], sugar["q3"]), (15.0, 20.0, 30.0))
        self.assertEqual(sugar["max_price"], 40.0)
        self.assertEqual(list(table["share_percent"]), [75.0, 25.0])


class TestTooLittleData(unittest.TestCase):
    def make_packs(self, count: int) -> pd.DataFrame:
        """Ek category r pack: size joto boro, per-kg dam toto kom."""
        sizes = np.arange(1.0, count + 1)
        return pd.DataFrame({"category": "Pulses", "base_unit": "kg", "is_outlier": False,
                             "quantity": sizes, "unit_price": 200.0 - sizes})

    def test_no_shared_product_gives_an_empty_table(self):
        matched = pd.DataFrame({"Chaldal": [100.0, np.nan], "Shwapno": [np.nan, 50.0]})
        pairs = online_analysis.store_pair_differences(matched)
        self.assertTrue(pairs.empty)
        self.assertIn("shared_products", pairs.columns)

    def test_category_with_few_packs_is_left_out(self):
        table = online_analysis.size_price_correlation(self.make_packs(29))
        self.assertTrue(table.empty)
        self.assertEqual(list(table.columns), ["category", "packs", "spearman_rho"])

    def test_category_with_enough_packs_gets_a_correlation(self):
        table = online_analysis.size_price_correlation(self.make_packs(30))
        self.assertEqual(table.iloc[0].tolist(), ["Pulses", 30, -1.0])

    def test_products_with_one_size_give_an_empty_trap_table(self):
        data = make_products()
        savings = online_analysis.pack_size_savings(data)
        self.assertTrue(savings.empty)
        self.assertIn("saving_percent", savings.columns)
        traps = online_analysis.pack_trap_table(data)
        self.assertTrue(traps.empty)
        self.assertIn("is_trap", traps.columns)


class TestPackTrapClassifier(unittest.TestCase):
    def setUp(self):
        self.data = make_products()
        self.savings = make_trap_savings()
        self.table = online_analysis.pack_trap_table(self.data, self.savings)

    def test_trap_label_means_bigger_pack_dearer_per_unit(self):
        dearer = self.savings["large_unit_price"] > self.savings["small_unit_price"]
        self.assertEqual(list(self.table["is_trap"]), list(dearer.astype(int)))
        self.assertEqual(self.table["is_trap"].sum(), 30)

    def test_trap_table_has_every_model_input(self):
        needed = online_analysis.TRAP_GROUPS + online_analysis.TRAP_NUMBERS
        self.assertTrue(set(needed).issubset(self.table.columns))
        self.assertFalse(self.table[needed].isna().any().any())

    def test_models_beat_the_baseline_on_a_clear_pattern(self):
        scores, details = online_analysis.evaluate_trap_models(self.table, folds=3)
        self.assertEqual(len(scores), 4)
        self.assertAlmostEqual(scores.loc[online_analysis.TRAP_BASELINE, "roc_auc"], 0.5)
        self.assertNotEqual(details["best"], online_analysis.TRAP_BASELINE)
        self.assertEqual(details["importance"].index[0], "log2_size_ratio")
        self.assertGreater(scores.loc["Logistic regression", "roc_auc"], 0.9)
        self.assertIn(details["best"], scores.index)
        self.assertEqual(details["confusion"].sum(), len(self.table))
        self.assertIn("log2_size_ratio", details["tree_rules"])
        self.assertAlmostEqual(details["importance"].sum(), 1.0)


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
