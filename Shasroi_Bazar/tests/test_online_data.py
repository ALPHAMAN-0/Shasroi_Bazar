import math
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

import config
import online_data


class TestPackSize(unittest.TestCase):
    def test_reads_common_units(self):
        cases = {
            "Teer Atta 2kg": (2.0, "kg"),
            "Pusti Soyabean Oil - 1Ltr Poly": (1.0, "L"),
            "Pran Mushur Dal 500gm": (500.0, "g"),
            "Parachute Naturale Onion Shampoo-160ml": (160.0, "ml"),
            "Kazi Farm Fresh Eggs -12pcs": (12.0, "pcs"),
        }
        for name, expected in cases.items():
            with self.subTest(name=name):
                self.assertEqual(online_data.parse_size(name), expected)

    def test_weight_wins_over_piece_count(self):
        self.assertEqual(online_data.parse_size("AG Aloo Puri 10pcs-450g"), (450.0, "g"))

    def test_multi_pack_is_multiplied(self):
        self.assertEqual(online_data.parse_size("Mini Cake 2 x 500 gm"), (1000.0, "g"))

    def test_tolerance_is_not_the_size(self):
        self.assertEqual(online_data.parse_size("Neem Soap 100(±)10gm"), (100.0, "g"))
        self.assertEqual(online_data.parse_size("Pran Special Toast 185(±65)gm"), (185.0, "g"))

    def test_loose_kg_and_dozen(self):
        self.assertEqual(online_data.parse_size("Moog Dal Loose (R) kg"), (1.0, "kg"))
        self.assertEqual(online_data.parse_size("Farm egg 1 dozen"), (12.0, "pcs"))

    def test_wrong_units_are_fixed(self):
        self.assertEqual(online_data.parse_size("Clemon Clear Lemon Can-250l"), (250.0, "ml"))
        self.assertEqual(online_data.parse_size("Vita Orange Juice 025L."), (0.25, "L"))

    def test_baby_weight_range_is_not_a_pack_size(self):
        value, unit = online_data.parse_size("Happy Nappy Pant Diaper XXL (12-25 kg)")
        self.assertIsNone(unit)
        self.assertTrue(math.isnan(value))

    def test_chaldal_uses_the_picture_name(self):
        size = online_data.pack_size("Teer Sugar", "images/teer-sugar-1-kg-101003.webp",
                                     "Chaldal")
        self.assertEqual(size, (1.0, "kg"))

    def test_chaldal_skips_the_plus_minus_number(self):
        size = online_data.pack_size(
            "Deshi Roshun (Garlic Local) ±25 gm",
            "images/deshi-roshun-garlic-local-25-gm-250-gm-163983.webp", "Chaldal")
        self.assertEqual(size, (250.0, "g"))


class TestCategoriesAndStaples(unittest.TestCase):
    def test_categories(self):
        cases = [
            ("Sunsilk Shampoo 340ml", "Shwapno", "Personal care & beauty"),
            ("Igloo Vanilla Ice Cream 1L", "Shwapno", "Snacks, biscuits & sweets"),
            ("Teer Sugar 1kg", "Shwapno", "Sugar, salt & spices"),
            ("Napa Extend", "Arogga", "Medicine & health"),
            ("Something Unknown", "Chaldal", "Other"),
        ]
        for name, store, expected in cases:
            with self.subTest(name=name):
                self.assertEqual(online_data.find_category(name, store), expected)

    def test_staples_are_found(self):
        self.assertEqual(online_data.find_staple("Teer Sugar 1kg", "kg"), "SUGAR")
        self.assertEqual(online_data.find_staple("Kazi Farm Fresh Eggs -12pcs", "pcs"), "EGG")
        self.assertEqual(online_data.find_staple("Rupchanda Soyabean Oil 5Ltr.", "L"), "OIL")

    def test_snacks_are_not_staples(self):
        self.assertIsNone(online_data.find_staple("Mister Potato Chips BBQ 40gm", "kg"))
        self.assertIsNone(online_data.find_staple("Prince Dragon Egg Noodles-250g", "kg"))
        self.assertIsNone(online_data.find_staple("Pran Hot Tomato Onion Sauce", "kg"))

    def test_staple_needs_the_right_unit(self):
        self.assertIsNone(online_data.find_staple("Teer Sugar 12pcs", "pcs"))

    def test_same_product_in_two_shops_has_the_same_key(self):
        first = online_data.product_key("Rupchanda Soyabean Oil -1Ltr(PET)", 1.0, "L")
        second = online_data.product_key("Rupchanda Soyabean Oil 1 Ltr Pet", 1000.0, "ml")
        self.assertEqual(first, second)


def raw_rows() -> pd.DataFrame:
    rows = [
        ("Chaldal", "Teer Sugar", "110", "images/teer-sugar-1-kg-101003.webp"),
        ("Shwapno", "Teer Sugar 1kg", "110", "images/teer-sugar-1kg-abc123def456789.webp"),
        ("Shwapno", "Teer Sugar 1kg", "110", "images/teer-sugar-1kg-abc123def456789.webp"),
        ("Prince Bazar", "Teer Sugar-1kg", "115", "images/teer-sugar-1kg-6a1.webp"),
        ("Prince Bazar", "university Khata-05", "800000", "images/khata.webp"),
        ("Prince Bazar", "No Price Item", "", "images/x.webp"),
        ("Prince Bazar", "Bad Price Item", "free", "images/y.webp"),
        ("Arogga", "Zytiga 250", "221068.8", "images/zytiga.webp"),
        ("Arogga", "Napa Extend", "2", "images/napa.webp"),
    ]
    return pd.DataFrame(rows, columns=["store", "name", "price", "image_path"])


class TestClean(unittest.TestCase):
    def setUp(self):
        self.data, log = online_data.clean(raw_rows())
        self.log = {step: rows for step, rows, _ in log}

    def test_every_problem_is_counted(self):
        self.assertEqual(self.log["Raw rows from 4 stores"], 9)
        self.assertEqual(self.log["Rows with a missing name or price (dropped)"], 1)
        self.assertEqual(self.log["Rows with a non-numeric or zero price (dropped)"], 1)
        self.assertEqual(self.log["Exact duplicate rows (dropped)"], 1)
        self.assertEqual(self.log["Clean rows"], 5)

    def test_grocery_typo_is_dropped_but_expensive_medicine_is_kept(self):
        names = set(self.data["name"])
        self.assertNotIn("university Khata-05", names)
        self.assertIn("Zytiga 250", names)

    def test_new_columns(self):
        self.assertEqual(list(self.data.columns), list(online_data.CLEAN_COLUMNS))
        sugar = self.data[self.data["name"] == "Teer Sugar"].iloc[0]
        self.assertEqual(sugar["staple_id"], "SUGAR")
        self.assertEqual(sugar["unit_price"], 110.0)
        self.assertEqual(sugar["category"], "Sugar, salt & spices")


class TestNumbersAndUnits(unittest.TestCase):
    def test_leading_zero_means_decimal(self):
        self.assertEqual(online_data.read_number("025"), 0.25)
        self.assertEqual(online_data.read_number("2.5"), 2.5)

    def test_too_big_units_are_changed(self):
        cases = [
            ((250.0, "L"), (250.0, "ml")),
            ((1.0, "L"), (1.0, "L")),
            ((500.0, "kg"), (500.0, "g")),
            ((50, "L"), (50, "ml")),
        ]
        for (value, unit), expected in cases:
            with self.subTest(value=value, unit=unit):
                self.assertEqual(online_data.fix_unit(value, unit), expected)


class TestLoadRaw(unittest.TestCase):
    def test_missing_column_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            (folder / "chaldal.csv").write_text("name\nTeer Sugar\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "chaldal.csv is missing the columns"):
                online_data.load_raw(folder)


class TestOutliers(unittest.TestCase):
    def flag_prices(self, prices: list) -> list:
        log_prices = np.log(pd.Series(prices, dtype=float))
        return online_data.robust_outliers(log_prices, config.ONLINE_OUTLIER_Z).tolist()

    def flag_packs(self, staple_ids: list, unit_prices: list) -> list:
        data = pd.DataFrame({"staple_id": staple_ids, "unit_price": unit_prices})
        return online_data.unlikely_unit_price(data).tolist()

    def test_very_high_and_very_low_prices_are_flagged(self):
        self.assertEqual(self.flag_prices([100, 105, 110, 95, 90, 5000]), [False] * 5 + [True])
        self.assertEqual(self.flag_prices([100, 105, 110, 95, 90, 2]), [False] * 5 + [True])

    def test_no_spread_means_no_outlier(self):
        self.assertEqual(self.flag_prices([50, 50, 50, 50, 900]), [False] * 5)

    def test_staple_far_from_its_median_is_flagged(self):
        self.assertEqual(self.flag_packs(["RICE"] * 6, [60.0] * 5 + [300.0]), [False] * 5 + [True])
        self.assertEqual(self.flag_packs(["RICE"] * 6, [60.0] * 5 + [12.0]), [False] * 5 + [True])

    def test_few_packs_are_not_judged(self):
        self.assertEqual(self.flag_packs(["RICE"] * 4, [60.0] * 3 + [300.0]), [False] * 4)

    def test_other_products_are_not_judged(self):
        self.assertEqual(self.flag_packs(["RICE"] * 5 + [None], [60.0] * 5 + [300.0]), [False] * 6)


if __name__ == "__main__":
    unittest.main()
