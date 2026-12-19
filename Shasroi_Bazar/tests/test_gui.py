import gc
import tempfile
import tkinter as tk
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image

from manager import BazarManager
from online_photos import PhotoError
from tests.helpers import make_data_folder

try:
    root = tk.Tk()
    root.destroy()
    HAS_SCREEN = True
except tk.TclError:
    HAS_SCREEN = False


@unittest.skipUnless(HAS_SCREEN, "no screen available")
class TestWindow(unittest.TestCase):
    def setUp(self):
        from gui import BazarApp

        self.temp, folder = make_data_folder()
        patcher = mock.patch("gui.messagebox")
        self.messagebox = patcher.start()
        self.addCleanup(patcher.stop)

        self.app = BazarApp(BazarManager(folder, folder / "reports"))
        self.app.withdraw()

    def tearDown(self):
        self.app.destroy()
        # Free the closed window now, on the main thread. Left to the garbage collector, it
        # could be freed inside a pandas CSV-reader thread of the next test, and Tcl stops the
        # whole program when its interpreter is deleted from another thread.
        del self.app
        gc.collect()
        self.temp.cleanup()

    def test_the_records_table_shows_the_dataset(self):
        self.assertEqual(len(self.app.records_table.get_children()), 7)

    def test_saving_a_price_shows_its_alert_level(self):
        self.app.add_price.insert(0, "70")
        self.app.add_date.delete(0, "end")
        self.app.add_date.insert(0, "2026-06-15")
        self.app.add_product.set("Rice [RICE]")
        self.app.save_price()
        self.assertIn(self.app.result_label.cget("text"), ("Watch", "Spike"))
        self.assertEqual(len(self.app.records_table.get_children()), 8)

    def test_a_wrong_price_shows_an_error(self):
        self.app.add_price.insert(0, "abc")
        self.app.save_price()
        self.messagebox.showerror.assert_called_once()
        self.assertEqual(self.app.manager.my_records, [])

    def test_summary_cards_follow_the_data(self):
        self.assertEqual(self.app.prices_card.value.cget("text"), "7")
        self.app.add_price.insert(0, "55")
        self.app.save_price()
        self.assertEqual(self.app.prices_card.value.cget("text"), "8")

    def test_the_basket_tab_shows_a_budget_status(self):
        self.app.basket_quantity.delete(0, "end")
        self.app.basket_quantity.insert(0, "2")
        self.app.basket_product.set("Rice [RICE]")
        self.app.add_basket_item()
        self.assertIn("budget", self.app.budget_label.cget("text").lower())

    def online_tab_with_products(self):
        tab = self.app.online_tab
        if not tab.shown_products:
            self.skipTest("no online shop data")
        tab.products_table.selection_set("0")
        return tab

    def test_clicking_an_online_product_shows_its_photo(self):
        tab = self.online_tab_with_products()
        with tempfile.TemporaryDirectory() as folder:
            photo = Path(folder) / "photo.webp"
            Image.new("RGB", (300, 200), "orange").save(photo, "WEBP")
            with mock.patch("gui.online_photos.local_file", return_value=photo):
                tab.show_photo()
        self.assertTrue(tab.photo_label.cget("image"))
        self.assertIn(tab.shown_products[0].store, tab.photo_caption.cget("text"))

    def test_a_photo_that_cannot_be_downloaded_shows_why(self):
        tab = self.online_tab_with_products()
        with tempfile.TemporaryDirectory() as folder, \
                mock.patch("gui.online_photos.local_file",
                           return_value=Path(folder) / "missing.webp"), \
                mock.patch("gui.online_photos.fetch_photo",
                           side_effect=PhotoError("No internet")), \
                mock.patch("gui.threading.Thread") as thread, \
                mock.patch.object(tab, "after"):
            tab.show_photo()
            self.assertEqual(tab.photo_label.cget("text"), "Downloading the photo...")
            # Do the helper thread's work here, then the check the window would run next.
            # (Calling update() on a hidden window crashes Tk 9 on macOS.)
            tab.download_photo(*thread.call_args.kwargs["args"])
            tab.poll_photo()
        self.assertEqual(tab.photo_label.cget("text"), "No internet")
        self.assertFalse(tab.photo_label.cget("image"))

    def test_a_late_photo_of_an_earlier_click_is_ignored(self):
        tab = self.online_tab_with_products()
        tab.show_photo_message("Downloading the photo...")
        tab.photo_wanted = Path("photo-of-the-product-clicked-last.webp")
        tab.photo_results.put((Path("photo-of-an-earlier-click.webp"), ""))
        with mock.patch.object(tab, "draw_photo") as draw_photo:
            tab.poll_photo()
        draw_photo.assert_not_called()
        self.assertEqual(tab.photo_label.cget("text"), "Downloading the photo...")


if __name__ == "__main__":
    unittest.main()
