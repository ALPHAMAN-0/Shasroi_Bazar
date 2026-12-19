"""Online Shops tab er product photo: dorkar hole download, disk e rakha."""

import http.client
import io
import re
import sys
import tempfile
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
from PIL import Image, UnidentifiedImageError

import config
from validators import BazarError

# BD_Products_CSV e prottek shop er folder
STORE_FOLDERS = {
    "Chaldal": "chaldal-all",
    "Shwapno": "shwapno-all",
    "Prince Bazar": "prince-bazar-all",
    "Arogga": "arogga-all",
}
# Path data file theke ase, tai shudhu images/ er shadharon file naam nei
SAFE_PATH = re.compile(r"images/([A-Za-z0-9_-][A-Za-z0-9._-]*\.(?:webp|jpg|jpeg|png))")
DOWNLOAD_WORKERS = 8
USAGE = """Agei shop er sob photo download korte (demo te net lagbe na):
    python online_photos.py Chaldal            # 3,374 ta photo, prai 130 MB
    python online_photos.py Chaldal Shwapno    # kotogulo shop
    python online_photos.py all                # char shop, prai 2.2 GB"""
IMAGE_ERRORS = (UnidentifiedImageError, OSError, SyntaxError, ValueError)
TOO_LARGE = "The photo is too large to show."


class PhotoError(BazarError):
    """Photo pawa, download ba khola gelo na."""


def photo_name(store: str, image_path: str) -> tuple:
    """Shop er folder ar photo er file naam, check kore."""
    if store not in STORE_FOLDERS:
        raise PhotoError(f"Unknown shop '{store}'.")
    match = SAFE_PATH.fullmatch(str(image_path).strip())
    if match is None:
        raise PhotoError("This product has no usable photo name.")
    return STORE_FOLDERS[store], match.group(1)


def local_file(store: str, image_path: str, folder: Path = config.ONLINE_PHOTO_FOLDER) -> Path:
    """Ei computer e photo kothay thake (hoyto ekhono download hoyni)."""
    shop_folder, name = photo_name(store, image_path)
    return Path(folder) / shop_folder / name


def photo_url(store: str, image_path: str, source: str = config.ONLINE_PHOTO_SOURCE) -> str:
    """BD_Products_CSV e photo er link, CSV er same commit e."""
    shop_folder, name = photo_name(store, image_path)
    return f"{source}/{shop_folder}/images/{name}"


def download(url: str, timeout: float = config.ONLINE_PHOTO_TIMEOUT,
             max_bytes: int = config.ONLINE_PHOTO_MAX_BYTES) -> bytes:
    """URL theke bytes ani; net ba file na thakle PhotoError."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            data = response.read(max_bytes + 1)
    except urllib.error.HTTPError as error:
        raise PhotoError(f"The source has no such photo (HTTP {error.code}).") from error
    except (OSError, http.client.HTTPException) as error:
        raise PhotoError("The photo could not be downloaded. "
                         "Check the internet connection.") from error
    if len(data) > max_bytes:
        raise PhotoError("The photo file is too big.")
    return data


def check_image(data: bytes) -> None:
    """Bytes pura picture na hole PhotoError."""
    try:
        with Image.open(io.BytesIO(data)) as image:
            image.load()                # sob pixel decode; kata file hole ekhane fail
    except Image.DecompressionBombError as error:     # Pillow er onek boro picture er guard
        raise PhotoError(TOO_LARGE) from error
    except IMAGE_ERRORS as error:
        raise PhotoError("The downloaded file is not a picture.") from error


def fetch_photo(store: str, image_path: str, folder: Path = config.ONLINE_PHOTO_FOLDER,
                source: str = config.ONLINE_PHOTO_SOURCE) -> Path:
    """Disk er photo dei; na thakle age download ar check kori."""
    path = local_file(store, image_path, folder)
    if path.exists():
        return path
    data = download(photo_url(store, image_path, source))
    check_image(data)
    temp = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        # Age temp file e likhi, pore ek step e rename, jate adha file use na hoy
        with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".part",
                                         delete=False) as temp:
            temp.write(data)
        Path(temp.name).replace(path)
    except OSError as error:
        if temp is not None:
            Path(temp.name).unlink(missing_ok=True)
        raise PhotoError(f"The photo could not be saved: {error}") from error
    return path


def load_photo(path: Path, size: int) -> Image.Image:
    """Photo choto kori (shape same), size x size box e fit kore."""
    try:
        with Image.open(path) as image:
            photo = image.convert("RGBA")
    except Image.DecompressionBombError as error:
        raise PhotoError(TOO_LARGE) from error
    except IMAGE_ERRORS as error:
        raise PhotoError("The photo file could not be opened.") from error
    photo.thumbnail((size, size))
    return photo


def photos_of(stores, clean_file: Path = config.ONLINE_CLEAN_FILE) -> list:
    """Deya shop gulor sob product er (store, image_path)."""
    products = pd.read_csv(clean_file, usecols=["store", "image_path"], dtype=str,
                           keep_default_na=False)
    products = products[products["store"].isin(stores)].drop_duplicates()
    return list(products.itertuples(index=False, name=None))


def download_all(stores, folder: Path = config.ONLINE_PHOTO_FOLDER,
                 clean_file: Path = config.ONLINE_CLEAN_FILE,
                 workers: int = DOWNLOAD_WORKERS) -> dict:
    """Shop er sob missing photo download kori; count ferot dei."""
    wanted = photos_of(stores, clean_file)
    missing = []
    for store, image_path in wanted:
        try:
            if not local_file(store, image_path, folder).exists():
                missing.append((store, image_path))
        except PhotoError:
            missing.append((store, image_path))    # niche failed hisebe gona hobe

    def fetch_one(item) -> str:
        """Photo disk e thakle '', na hole karon."""
        try:
            fetch_photo(*item, folder=folder)
            return ""
        except PhotoError as error:
            return str(error)

    counts = {"photos": len(wanted), "already_here": len(wanted) - len(missing),
              "downloaded": 0, "failed": 0}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for done, (item, problem) in enumerate(zip(missing, pool.map(fetch_one, missing)),
                                               start=1):
            if problem:
                counts["failed"] += 1
                print(f"  failed: {item[0]} {item[1]}: {problem}")
            else:
                counts["downloaded"] += 1
            if done % 250 == 0 or done == len(missing):
                print(f"  {done:,} / {len(missing):,} photos")
    return counts


def store_names(words) -> list:
    """Command line theke shop er naam ('all', 'chaldal', ...)."""
    simple = {name.lower().replace(" ", ""): name for name in STORE_FOLDERS}
    stores = []
    for word in words:
        key = word.lower().replace(" ", "").replace("-", "").replace("_", "")
        if key == "all":
            return list(STORE_FOLDERS)
        if key not in simple:
            raise PhotoError(f"Unknown shop '{word}'. Use: {', '.join(STORE_FOLDERS)} or all.")
        stores.append(simple[key])
    return stores


def main(arguments) -> int:
    if not arguments:
        print(USAGE)
        return 1
    try:
        stores = store_names(arguments)
    except PhotoError as error:
        print(error)
        return 1
    print(f"Downloading the photos of {', '.join(stores)} into {config.ONLINE_PHOTO_FOLDER}")
    counts = download_all(stores)
    print(f"{counts['photos']:,} photos: {counts['already_here']:,} were already here, "
          f"{counts['downloaded']:,} downloaded, {counts['failed']:,} failed.")
    if counts["failed"]:
        print("Run the same command again to retry the failed photos "
              "(a photo that is too large to show will always fail; the app says so).")
    return 0 if counts["failed"] == 0 else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
