from pathlib import Path

BASE_FOLDER = Path(__file__).parent
DATA_FOLDER = BASE_FOLDER / "data"
REPORTS_FOLDER = BASE_FOLDER / "reports"

PRODUCTS_FILE = "products.json"
DATASET_FILE = "dataset_prices.csv"
MY_PRICES_FILE = "my_prices.csv"
BASKET_FILE = "basket.json"

CSV_HEADER = ("record_id", "product_id", "market", "date", "price")

MARKETS = ("Dhaka Sadar", "Gazipur Sadar", "Narsingdi Sadar", "Manikganj Sadar")
UNITS = ("kg", "litre", "piece")
CATEGORIES = ("Grains", "Pulses", "Oil", "Grocery", "Vegetables", "Spices", "Protein")
ALERT_LEVELS = ("Normal", "Watch", "Spike")

Z_LIMIT = 2.0
PCT_LIMIT = 15.0
PERISHABLE_Z_LIMIT = 2.5
PERISHABLE_PCT_LIMIT = 25.0

MIN_HISTORY = 5

RECENT_DAYS = 365

MAX_PRICE = 100000
MAX_QUANTITY = 1000
MAX_BUDGET = 1000000

BUDGET_CLOSE_PERCENT = 90
BUDGET_FULL_PERCENT = 100

# Final-term extension: online shop prices (BD_Products_CSV, collected 10-12 Nov 2026)
ONLINE_FOLDER = DATA_FOLDER / "online"
ONLINE_RAW_FOLDER = ONLINE_FOLDER / "raw"
ONLINE_CLEAN_FILE = ONLINE_FOLDER / "products_clean.csv"
ONLINE_STAPLES_FILE = ONLINE_FOLDER / "staples_online_vs_market.csv"
FIGURES_FOLDER = BASE_FOLDER / "figures"
ONLINE_DATE = "2026-11-11"
ONLINE_OUTLIER_Z = 3.5
ONLINE_WATCH_Z = 1.0
ONLINE_SPIKE_Z = 2.0
RANDOM_SEED = 42
ONLINE_UNIT_RATIO = 2.5
ONLINE_PRICE_CHECK_FILE = ONLINE_FOLDER / "price_check.csv"
ONLINE_MAX_LITRES = 50
ONLINE_MAX_KG = 100

# Product photos (Online Shops tab): they stay in the source repository and are downloaded the
# first time a product is opened, then kept in ONLINE_PHOTO_FOLDER (not part of git).
ONLINE_PHOTO_FOLDER = ONLINE_FOLDER / "images"
ONLINE_PHOTO_SOURCE = ("https://raw.githubusercontent.com/ALPHAMAN-0/BD_Products_CSV/"
                       "0c1cbcd98070cc9fc289180e17d75c82beb6db03")
ONLINE_PHOTO_TIMEOUT = 10
ONLINE_PHOTO_MAX_BYTES = 5_000_000
