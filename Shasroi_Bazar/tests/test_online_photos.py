import io
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

from PIL import Image

import online_photos
from online_photos import PhotoError

PHOTO_PATH = "images/7-up-1-ltr-122690.webp"


def picture_bytes(size=(400, 200), kind="WEBP") -> bytes:
    buffer = io.BytesIO()
    Image.new("RGB", size, "orange").save(buffer, kind)
    return buffer.getvalue()


def fake_response(data: bytes):
    response = mock.MagicMock()
    response.read.side_effect = lambda limit=-1: data if limit < 0 else data[:limit]
    response.__enter__.return_value = response
    return response


class TestPhotoNames(unittest.TestCase):
    def test_local_file_is_in_the_shop_folder(self):
        path = online_photos.local_file("Chaldal", PHOTO_PATH, Path("photos"))
        self.assertEqual(path, Path("photos/chaldal-all/7-up-1-ltr-122690.webp"))

    def test_url_points_to_the_source_commit(self):
        url = online_photos.photo_url("Prince Bazar", PHOTO_PATH, "https://example.org/repo")
        self.assertEqual(url, "https://example.org/repo/prince-bazar-all/images/"
                              "7-up-1-ltr-122690.webp")

    def test_unsafe_or_odd_paths_are_refused(self):
        for path in ("images/../../config.py", "../images/a.webp", "/etc/passwd",
                     "images/sub/a.webp", "a.webp", "images/.hidden.webp", "images/a.exe", ""):
            with self.subTest(path=path):
                with self.assertRaises(PhotoError):
                    online_photos.local_file("Chaldal", path)

    def test_unknown_shop_is_refused(self):
        with self.assertRaises(PhotoError):
            online_photos.photo_url("Daraz", PHOTO_PATH)

    def test_shop_names_from_the_command_line(self):
        self.assertEqual(online_photos.store_names(["chaldal", "prince-bazar"]),
                         ["Chaldal", "Prince Bazar"])
        self.assertEqual(len(online_photos.store_names(["all"])), 4)
        with self.assertRaises(PhotoError):
            online_photos.store_names(["daraz"])


class TestFetchPhoto(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)

    def test_a_photo_on_disk_is_used_without_internet(self):
        path = online_photos.local_file("Chaldal", PHOTO_PATH, self.folder)
        path.parent.mkdir(parents=True)
        path.write_bytes(picture_bytes())
        with mock.patch("urllib.request.urlopen") as urlopen:
            self.assertEqual(online_photos.fetch_photo("Chaldal", PHOTO_PATH, self.folder), path)
        urlopen.assert_not_called()

    def test_a_missing_photo_is_downloaded_and_kept(self):
        with mock.patch("urllib.request.urlopen",
                        return_value=fake_response(picture_bytes())) as urlopen:
            path = online_photos.fetch_photo("Shwapno", PHOTO_PATH, self.folder,
                                             "https://example.org/repo")
        urlopen.assert_called_once()
        self.assertEqual(urlopen.call_args.args[0],
                         "https://example.org/repo/shwapno-all/images/7-up-1-ltr-122690.webp")
        self.assertTrue(path.exists())
        self.assertEqual(list(path.parent.glob("*.part")), [])

    def test_a_file_that_is_not_a_picture_is_not_kept(self):
        with mock.patch("urllib.request.urlopen",
                        return_value=fake_response(b"<html>not found</html>")):
            with self.assertRaises(PhotoError):
                online_photos.fetch_photo("Chaldal", PHOTO_PATH, self.folder)
        self.assertFalse(online_photos.local_file("Chaldal", PHOTO_PATH, self.folder).exists())

    def test_no_internet_gives_a_clear_error(self):
        with mock.patch("urllib.request.urlopen",
                        side_effect=urllib.error.URLError("offline")):
            with self.assertRaisesRegex(PhotoError, "internet"):
                online_photos.fetch_photo("Chaldal", PHOTO_PATH, self.folder)

    def test_a_photo_missing_at_the_source_gives_a_clear_error(self):
        error = urllib.error.HTTPError("https://example.org", 404, "Not Found", {}, None)
        self.addCleanup(error.close)
        with mock.patch("urllib.request.urlopen", side_effect=error):
            with self.assertRaisesRegex(PhotoError, "404"):
                online_photos.fetch_photo("Chaldal", PHOTO_PATH, self.folder)

    def test_a_cut_off_picture_is_not_kept(self):
        whole = picture_bytes((400, 200), "JPEG")
        with mock.patch("urllib.request.urlopen",
                        return_value=fake_response(whole[: len(whole) // 2])):
            with self.assertRaises(PhotoError):
                online_photos.fetch_photo("Chaldal", PHOTO_PATH, self.folder)
        self.assertFalse(online_photos.local_file("Chaldal", PHOTO_PATH, self.folder).exists())

    def test_a_too_big_file_is_refused(self):
        with mock.patch("urllib.request.urlopen",
                        return_value=fake_response(picture_bytes())):
            with self.assertRaisesRegex(PhotoError, "too big"):
                online_photos.download("https://example.org/a.webp", max_bytes=10)


class TestLoadPhoto(unittest.TestCase):
    def test_the_photo_fits_the_box_and_keeps_its_shape(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "a.webp"
            path.write_bytes(picture_bytes((400, 200)))
            photo = online_photos.load_photo(path, 150)
        self.assertEqual(photo.size, (150, 75))

    def test_a_broken_file_gives_a_clear_error(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "a.webp"
            path.write_bytes(b"broken")
            with self.assertRaises(PhotoError):
                online_photos.load_photo(path, 150)


if __name__ == "__main__":
    unittest.main()
