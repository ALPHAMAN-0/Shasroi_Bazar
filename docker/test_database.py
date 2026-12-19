"""database.py er test. Real database lage: TEST_DATABASE_URL na thakle oi test gulo skip."""

import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

APP_FOLDER = Path(__file__).parent.parent / "Shasroi_Bazar"
if APP_FOLDER.exists():
    sys.path.insert(0, str(APP_FOLDER))

from database import NOT_CONNECTED, DatabaseManager, connection  # noqa: E402
from tests.helpers import make_data_folder  # noqa: E402
from validators import BazarError  # noqa: E402

TEST_URL = os.environ.get("TEST_DATABASE_URL", "")
DEAD_URL = "postgresql://nobody@127.0.0.1:1/none"


class ManagerCase(unittest.TestCase):
    url = ""

    def setUp(self):
        self.temp, self.folder = make_data_folder()
        self.addCleanup(self.temp.cleanup)
        self.use_url(self.url)

    def use_url(self, url):
        change = patch.dict(os.environ, {"DATABASE_URL": url})
        change.start()
        self.addCleanup(change.stop)

    def open(self) -> DatabaseManager:
        return DatabaseManager(self.folder, self.folder / "reports")


class WithoutDatabaseTest(ManagerCase):
    def test_no_url_uses_files(self):
        manager = self.open()
        manager.add_price("RICE", "Dhaka Sadar", "2026-06-01", "55")
        self.assertFalse(manager.connected)
        self.assertEqual(manager.problems, [])
        self.assertIn("2026-06-01", (self.folder / "my_prices.csv").read_text())

    def test_dead_database_warns_and_uses_files(self):
        self.use_url(DEAD_URL)
        manager = self.open()
        self.assertEqual(manager.problems, [NOT_CONNECTED])
        manager.add_price("RICE", "Dhaka Sadar", "2026-06-01", "55")
        self.assertIn("2026-06-01", (self.folder / "my_prices.csv").read_text())


@unittest.skipUnless(TEST_URL, "TEST_DATABASE_URL is not set")
class WithDatabaseTest(ManagerCase):
    url = TEST_URL

    def setUp(self):
        super().setUp()
        with connection() as conn:
            conn.execute("DROP TABLE IF EXISTS my_prices, basket_items, "
                         "reference_prices, settings")

    def test_first_start_copies_the_files(self):
        (self.folder / "my_prices.csv").write_text(
            "record_id,product_id,market,date,price\nM0001,RICE,Dhaka Sadar,2026-06-01,55\n")
        self.open()
        (self.folder / "my_prices.csv").unlink()
        manager = self.open()
        self.assertEqual([r.to_row() for r in manager.my_records],
                         [["M0001", "RICE", "Dhaka Sadar", "2026-06-01", 55.0]])
        self.assertEqual(manager.products["RICE"].reference_price, 50.0)

    def test_changes_are_there_after_a_restart(self):
        manager = self.open()
        first = manager.add_price("RICE", "Dhaka Sadar", "2026-06-01", "55")
        second = manager.add_price("OIL", "Gazipur Sadar", "2026-06-02", "190")
        manager.update_price(first.record_id, "Dhaka Sadar", "2026-06-03", "60.5")
        manager.delete_price(second.record_id)
        manager.set_reference_price("ONION", "70")
        manager.set_basket_item("RICE", "5")
        manager.set_basket_item("OIL", "2")
        manager.remove_basket_item("OIL")
        manager.set_budget("900")

        again = self.open()
        self.assertEqual([r.to_row() for r in again.my_records],
                         [["M0001", "RICE", "Dhaka Sadar", "2026-06-03", 60.5]])
        self.assertTrue(again.my_records[0].can_change())
        self.assertEqual(again.products["ONION"].reference_price, 70.0)
        self.assertEqual(again.basket, {"budget": 900.0, "items": {"RICE": 5.0}})

    def test_empty_list_stays_empty(self):
        manager = self.open()
        record = manager.add_price("RICE", "Dhaka Sadar", "2026-06-01", "55")
        manager.delete_price(record.record_id)
        self.assertEqual(self.open().my_records, [])

    def test_failed_save_is_reported_and_saved_next_time(self):
        manager = self.open()
        with patch.dict(os.environ, {"DATABASE_URL": DEAD_URL}):
            with self.assertRaises(BazarError):
                manager.add_price("RICE", "Dhaka Sadar", "2026-06-01", "55")
        manager.add_price("RICE", "Dhaka Sadar", "2026-06-02", "56")
        self.assertEqual(len(self.open().my_records), 2)


if __name__ == "__main__":
    unittest.main()
