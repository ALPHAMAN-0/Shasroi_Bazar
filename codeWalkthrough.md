# Shasroi Bazar: কোড বুঝি সহজে (code walkthrough study guide)

This guide is the full, detailed Bangla walkthrough of the code in 19 chapters. Every section shows the code it explains, with the file and line numbers, and a Bangla explanation. The narrated animated video `shasroi-bazar-explainer_youtube_v01.mp4` covers the same project, following `Final.md`, in a shorter form. Read this guide alongside the video, or on its own.

The guide is made by the local video build script; those files are not part of this repository.

## Chapters

| # | Chapter |
|---|---|
| 1 | [শুরু: পুরো প্রজেক্ট এক নজরে](#chapter-1) |
| 2 | [অ্যাপের ভিত্তি: config.py, main.py, theme.py](#chapter-2) |
| 3 | [models.py: ক্লাস আর অবজেক্ট](#chapter-3) |
| 4 | [validators.py আর file_handler.py: ভুল ধরা আর ফাইল](#chapter-4) |
| 5 | [analytics.py: NumPy দিয়ে হিসাব](#chapter-5) |
| 6 | [prepare_dataset.py: WFP ডেটাসেট](#chapter-6) |
| 7 | [manager.py: BazarManager](#chapter-7) |
| 8 | [gui.py: Tkinter উইন্ডো (মিড-টার্ম)](#chapter-8) |
| 9 | [Online Shops ট্যাব আর online_manager.py](#chapter-9) |
| 10 | [ফাইনাল টার্ম: সমস্যা, প্রশ্ন আর ডেটা](#chapter-10) |
| 11 | [online_data.py: ডেটা পরিষ্কার করা](#chapter-11) |
| 12 | [EDA আর চার্ট: online_analysis.py](#chapter-12) |
| 13 | [Fair-price মডেল: Ridge, k-NN, Random Forest](#chapter-13) |
| 14 | [Price check: Normal, Watch, Spike](#chapter-14) |
| 15 | [Bigger-pack trap: Classification মডেল](#chapter-15) |
| 16 | [k-means: নামগুলো কি নিজে থেকে দল বাঁধে?](#chapter-16) |
| 17 | [Notebook, টেস্ট আর reproducibility](#chapter-17) |
| 18 | [রিপোর্ট বানানো: build_final_report.py](#chapter-18) |
| 19 | [ফলাফল, সীমাবদ্ধতা আর লাইভ ডেমো](#chapter-19) |

---

<a id="chapter-1"></a>

## অধ্যায় 1: শুরু: পুরো প্রজেক্ট এক নজরে

*CSC 4162 Programming in Python · Siam Hossain, Sumaiya Akter Roshni, Maria Linda Gomes*

সবাইকে স্বাগতম, এই ভিডিওতে Shasroi Bazar প্রজেক্টের পুরো কোড সহজ ভাষায় বুঝব। শুরুতে পুরো প্রজেক্টটা এক নজরে দেখে নিই।

### মিড-টার্ম: BazarWatch BD অ্যাপ

![মিড-টার্ম: BazarWatch BD অ্যাপ](Shasroi_Bazar/docs/screenshots/1_add_price_spike.png)

মিড-টার্মে আমরা Tkinter দিয়ে BazarWatch BD নামের একটা desktop app বানিয়েছি। এটা 10টা নিত্যপণ্যের দাম track করে, ঢাকার কাছের 4টা market-এর 759টা আসল WFP দামসহ। নিজের কেনা দাম দিলে অ্যাপ বলে দেয় সেটা Normal, Watch নাকি Spike, যেমন ছবিতে পেঁয়াজ Spike। সাথে আছে পরিসংখ্যান আর সাপ্তাহিক basket-এর plan।

### ফাইনাল টার্মে কী যোগ হলো

- 4টি online shop-এর 42,191টি দাম
- Cleaning-এর পর 40,848 row × 16 column
- Notebook-এ পুরো Data Science workflow
- 10টি chart আর 8টি trained model
- অ্যাপে নতুন Online Shops tab

ফাইনাল টার্মে নতুন প্রজেক্ট নয়, এই অ্যাপটাকেই Data Science দিয়ে বড় করা হয়েছে। 4টা online shop থেকে 42,191টা দাম নিয়ে, পরিষ্কার করে 40,848টা row রাখা হয়েছে। তারপর notebook-এ analysis, 10টা chart, 8টা model, আর অ্যাপে নতুন Online Shops tab।

### Data Science workflow: ধাপ 1 থেকে 4

1. Problem definition → 2. Data collection → 3. Data understanding → 4. EDA

কোর্সের PDF বলে, প্রজেক্টে 8টা ধাপের একটা Data Science workflow থাকতে হবে। প্রথমে problem আর প্রশ্ন ঠিক করা, তারপর data সংগ্রহ। এরপর column, data type আর basic statistics দেখে data বোঝা, আর EDA-তে pattern খোঁজা।

### Data Science workflow: ধাপ 5 থেকে 8

5. Cleaning → 6. Visualization → 7. Modeling → 8. Interpretation

পঞ্চম ধাপে missing value, duplicate আর ভুল data ঠিক করা হয়। তারপর Matplotlib আর Seaborn দিয়ে chart, আর scikit-learn দিয়ে model। শেষে ফলাফল, সীমাবদ্ধতা আর মিড-টার্মের সমস্যার সাথে সম্পর্ক ব্যাখ্যা করা হয়।

### প্রজেক্টের folder কাঠামো

| ফাইল বা folder | কাজ |
|---|---|
| main.py, gui.py, theme.py | অ্যাপ চালু, window, রং |
| manager.py, models.py | মূল logic আর class |
| validators.py, analytics.py | input যাচাই, NumPy হিসাব |
| file_handler.py, config.py | ফাইল পড়া-লেখা, constant |
| online_*.py, .ipynb | ফাইনাল টার্মের Data Science |
| data/, figures/, tests/ | dataset, 10 chart, 84 test |

সব app code ভেতরের Shasroi_Bazar folder-এ, প্রতিটা ফাইলের একটা নির্দিষ্ট কাজ। online দিয়ে শুরু হওয়া ফাইলগুলো আর notebook হলো ফাইনাল টার্মের নতুন কোড। বাইরের Submission folder-এ report আর slides রাখা।

### এই ভিডিওর পরিকল্পনা

| Chapter | বিষয় | মূল ফাইল |
|---|---|---|
| 2-5 | অ্যাপের ভিত্তি ও হিসাব | config.py থেকে analytics.py |
| 6-9 | Dataset, manager, window | manager.py, gui.py |
| 10-12 | Online data, cleaning, EDA | online_data.py, charts |
| 13-16 | 8টি model আর price check | online_analysis.py |
| 17-18 | Notebook, test, report | tests/, Submission/ |
| 19 | ফলাফল, সীমাবদ্ধতা, demo | পুরো অ্যাপ |

পুরো ভিডিওটা 19টা chapter-এ ভাগ করা। প্রথমে মিড-টার্ম অ্যাপের প্রতিটা ফাইল, তারপর নতুন Online Shops tab। এরপর online data, cleaning, chart আর 8টা model। শেষে notebook, test, report, আর ফলাফল, সীমাবদ্ধতা ও demo।

---

<a id="chapter-2"></a>

## অধ্যায় 2: অ্যাপের ভিত্তি: config.py, main.py, theme.py

*Layered architecture · config.py · main.py · theme.py*

এই chapter-এ দেখব অ্যাপ কীভাবে layer-এ ভাগ করা, আর তিনটা ভিত্তি ফাইল কী করে।

### Layered architecture: কে কাকে ডাকে

main.py: অ্যাপ চালু → gui.py: BazarApp window → manager.py: BazarManager → validators, analytics → file_handler, models → data/ folder: CSV, JSON

Window মানে BazarApp নিজে ফাইল পড়ে না, হিসাবও করে না, সব কাজ BazarManager-কে দিয়ে করায়। Manager যাচাই, হিসাব আর ফাইলের কাজ validators, analytics আর file handler দিয়ে করায়। Online Shops tab-এর data অবশ্য আসে আলাদা class OnlinePrices থেকে। এতে প্রতিটা অংশ আলাদা করে test করা যায়।

### config.py: path, market আর alert limit

[`Shasroi_Bazar/config.py`, lines 3-22](Shasroi_Bazar/config.py#L3-L22) (important lines: 3, 7, 14, 19)

```python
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
```

config.py-তে সব constant এক জায়গায়, তাই কোনো মান বদলাতে শুধু এই ফাইলটা বদলালেই হয়। BASE_FOLDER এই ফাইলের নিজের folder, তাই যেখান থেকেই চালাই, path ঠিক থাকে। তারপর ফাইলের নাম আর 4টা market। Alert limit: সাধারণ পণ্যে z 2.0 আর 15%, পচনশীল পণ্যে 2.5 আর 25%।

### config.py: input limit আর ONLINE setting

[`Shasroi_Bazar/config.py`, lines 24-45](Shasroi_Bazar/config.py#L24-L45) (important lines: 24, 28, 43, 45)

```python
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
```

MIN_HISTORY 5 মানে অন্তত 5টা পুরোনো দাম থাকলেই z-score হিসাব হয়। MAX_PRICE 100,000 টাকা, এর বেশি দাম validator ভুল ধরে। নিচে ফাইনাল টার্মের ONLINE_ setting, যেমন Watch z 1 আর Spike z 2। RANDOM_SEED 42 থাকায় model প্রতিবার একই ফলাফল দেয়।

### main.py: অ্যাপের শুরু

[`Shasroi_Bazar/main.py`, lines 1-20](Shasroi_Bazar/main.py#L1-L20) (important lines: 8, 9, 15, 16)

```python
import ctypes

from gui import BazarApp


def make_text_sharp() -> None:
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except (AttributeError, OSError):
        pass


def main() -> None:
    make_text_sharp()
    app = BazarApp()
    app.mainloop()


if __name__ == "__main__":
    main()
```

make_text_sharp() Windows-এ ctypes দিয়ে লেখা ঝাপসা হওয়া আটকায়। Mac বা Linux-এ windll নেই, তাই error হয়, আর except সেটা চুপচাপ এড়িয়ে যায়। তারপর BazarApp বানানো হয়, যেটা manager বানিয়ে সব data load করে। mainloop() window খোলা রেখে user-এর click-এর অপেক্ষা করে।

### theme.py: রং, font আর style

[`Shasroi_Bazar/theme.py`, lines 19-39](Shasroi_Bazar/theme.py#L19-L39) (important lines: 21, 22, 30, 31)

```python
GREEN = "#2e7d32"

LEVEL_COLOURS = {"Spike": RED, "Watch": ORANGE, "Normal": TEXT}
BADGE_COLOURS = {"Spike": RED, "Watch": ORANGE, "Normal": GREEN}
STATUS_COLOURS = {"Within budget": GREEN, "Close to budget": ORANGE,
                  "Over budget": RED, "No budget": MUTED}
BAR_STYLES = {"Within budget": "Green.Horizontal.TProgressbar",
              "Close to budget": "Orange.Horizontal.TProgressbar",
              "Over budget": "Red.Horizontal.TProgressbar",
              "No budget": "Green.Horizontal.TProgressbar"}

FONT = "Segoe UI"
NORMAL = (FONT, 10)
BOLD = (FONT, 10, "bold")
SMALL = (FONT, 9)
SMALL_BOLD = (FONT, 8, "bold")
SECTION = (FONT, 11, "bold")
TITLE = (FONT, 14, "bold")
BIG = (FONT, 15, "bold")
BADGE = (FONT, 15, "bold")
HEADER = (FONT, 16, "bold")
```

উপরে PRIMARY, RED, ORANGE-এর মতো রং hex code-এ রাখা। LEVEL_COLOURS table-এর লেখার রং, আর BADGE_COLOURS badge-এর রং ঠিক করে। সব font Segoe UI, শুধু মাপ আর bold আলাদা। নিচের apply_theme() এগুলো দিয়ে button, tab আর table সাজায়, gui.py শুরুতেই এটা call করে।

---

<a id="chapter-3"></a>

## অধ্যায় 3: models.py: ক্লাস আর অবজেক্ট

*models.py: Product, PerishableProduct, PriceRecord*

এই chapter-এ models.py দিয়ে OOP-এর class, inheritance আর polymorphism বুঝব।

### Product class: একটা পণ্যের নকশা

[`Shasroi_Bazar/models.py`, lines 4-17](Shasroi_Bazar/models.py#L4-L17) (important lines: 4, 5, 13, 16)

```python
class Product:
    def __init__(self, product_id: str, name: str, unit: str, category: str,
                 reference_price: float | None = None):
        self.product_id = product_id
        self.name = name
        self.unit = unit
        self.category = category
        self.reference_price = reference_price

    def is_perishable(self) -> bool:
        return False

    def spike_limits(self) -> tuple[float, float]:
        return config.Z_LIMIT, config.PCT_LIMIT
```

class হলো নকশা, আর চাল বা ডালের মতো প্রতিটা পণ্য সেই নকশার একটা object। প্রতিটা object-এ ID, নাম, unit, category আর reference price থাকে। সাধারণ পণ্যের spike_limits() দেয় z-score 2.0 আর 15%।

### percent_over_reference() আর to_dict()

[`Shasroi_Bazar/models.py`, lines 19-35](Shasroi_Bazar/models.py#L19-L35) (important lines: 20, 22, 27, 34)

```python
def percent_over_reference(self, price: float) -> float | None:
    if self.reference_price is None or self.reference_price <= 0:
        return None
    return (price - self.reference_price) / self.reference_price * 100

def label(self) -> str:
    return f"{self.name} [{self.product_id}]"

def to_dict(self) -> dict:
    return {
        "product_id": self.product_id,
        "name": self.name,
        "unit": self.unit,
        "category": self.category,
        "reference_price": self.reference_price,
        "perishable": self.is_perishable(),
    }
```

এই method বলে দাম reference-এর চেয়ে কত শতাংশ বেশি, reference না থাকলে None। to_dict() object-কে dictionary বানায়, যাতে JSON-এ সেভ করা যায়।

### PerishableProduct: inheritance আর polymorphism

[`Shasroi_Bazar/models.py`, lines 38-43](Shasroi_Bazar/models.py#L38-L43) (important lines: 38, 42, 43)

```python
class PerishableProduct(Product):
    def is_perishable(self) -> bool:
        return True

    def spike_limits(self) -> tuple[float, float]:
        return config.PERISHABLE_Z_LIMIT, config.PERISHABLE_PCT_LIMIT
```

PerishableProduct Product থেকে inherit করে, আর শুধু দুইটা method override করে। analytics.py শুধু spike_limits() ডাকে, class দেখে না, এটাই polymorphism।

### দুই ধরনের পণ্যের spike limit

| Class | z-score limit | % limit | পণ্য |
|---|---|---|---|
| Product | 2.0 | 15% | RICE, ATTA, DAL, OIL ... |
| PerishableProduct | 2.5 | 25% | ONION, POTATO, CHILLI |

পেঁয়াজ, আলু আর কাঁচা মরিচের দাম বেশি ওঠানামা করে, তাই limit ঢিলা। চারটা সংখ্যাই config.py-তে রাখা।

### product_from_dict(): JSON থেকে আবার object

[`Shasroi_Bazar/models.py`, lines 46-62](Shasroi_Bazar/models.py#L46-L62) (important lines: 47, 51, 52, 56)

```python
def product_from_dict(data: dict) -> Product:
    reference = data.get("reference_price")
    if reference is not None:
        reference = float(reference)

    if data.get("perishable"):
        product_class = PerishableProduct
    else:
        product_class = Product

    return product_class(
        data["product_id"],
        data["name"],
        data.get("unit", "kg"),
        data.get("category", ""),
        reference,
    )
```

ফাইল পড়ার সময় product_from_dict() আবার object বানায়। perishable true হলে PerishableProduct, না হলে Product বেছে নেয়।

### PriceRecord: একটা দামের রেকর্ড

[`Shasroi_Bazar/models.py`, lines 65-82](Shasroi_Bazar/models.py#L65-L82) (important lines: 67, 75, 78, 81)

```python
class PriceRecord:
    def __init__(self, record_id: str, product_id: str, market: str, date: str,
                 price: float, source: str = "mine"):
        self.record_id = record_id
        self.product_id = product_id
        self.market = market
        self.date = date
        self.price = float(price)
        self.source = source

    def key(self) -> tuple[str, str, str]:
        return self.product_id, self.market, self.date

    def can_change(self) -> bool:
        return self.source == "mine"

    def to_row(self) -> list:
        return [self.record_id, self.product_id, self.market, self.date, self.price]
```

PriceRecord রাখে কোন পণ্য, কোন বাজার, কোন তারিখে কত টাকা। source বলে দামটা dataset-এর, নাকি user-এর নিজের, মানে mine। key() duplicate ধরে, can_change() শুধু নিজের দাম বদলাতে দেয়। to_row() রেকর্ডকে CSV-এর এক লাইন বানায়।

---

<a id="chapter-4"></a>

## অধ্যায় 4: validators.py আর file_handler.py: ভুল ধরা আর ফাইল

*validators.py, file_handler.py, error handling*

এই chapter-এ দেখব ভুল input কীভাবে ধরা হয়, আর ফাইল কীভাবে পড়া ও লেখা হয়।

### নিজেদের error class-এর পরিবার

[`Shasroi_Bazar/validators.py`, lines 6-19](Shasroi_Bazar/validators.py#L6-L19) (important lines: 6, 10, 14, 18)

```python
class BazarError(Exception):
    pass


class ValidationError(BazarError):
    pass


class DuplicateRecordError(BazarError):
    pass


class RecordNotFoundError(BazarError):
    pass
```

BazarError আমাদের base error, Python-এর Exception থেকে inherit করা। ভুল input, duplicate দাম আর না-পাওয়া রেকর্ডের জন্য তিনটা child class।

### এক base class, এক জায়গায় ধরা

[`Shasroi_Bazar/gui.py`, lines 293-300](Shasroi_Bazar/gui.py#L293-L300) (important lines: 295, 298, 299)

```python
product_id = self.product_labels.get(self.add_product.get())
if product_id is None:
    return
product = self.manager.products[product_id]
reference = product.reference_price
reference_text = f"Tk {reference:.2f}" if reference else "not set"
kind = "perishable" if product.is_perishable() else "normal"
self.product_info.config(text=f"Unit: {product.unit}   |   "
```

তাই window শুধু except BazarError লিখেই তিনটাই ধরতে পারে। তখন একটা error box দেখায়, অ্যাপ crash করে না।

### to_number() আর validate_price()

[`Shasroi_Bazar/validators.py`, lines 22-37](Shasroi_Bazar/validators.py#L22-L37) (important lines: 23, 28, 33, 35)

```python
def to_number(text, field_name: str) -> float:
    if text is None or str(text).strip() == "":
        raise ValidationError(f"{field_name} is required.")
    try:
        return float(text)
    except ValueError:
        raise ValidationError(f"{field_name} must be a number.") from None


def validate_price(text) -> float:
    price = to_number(text, "Price")
    if price <= 0:
        raise ValidationError("Price must be more than 0.")
    if price > config.MAX_PRICE:
        raise ValidationError(f"Price cannot be more than {config.MAX_PRICE}.")
    return round(price, 2)
```

খালি ঘর বা abc দিলে to_number() ValidationError তোলে। validate_price() 0 বা কম, আর MAX_PRICE 100,000-এর বেশি দাম বাতিল করে।

### প্রতিটা validate function কী বাতিল করে

| Function | যা বাতিল করে |
|---|---|
| validate_price | খালি, লেখা, 0 বা কম, >100,000 |
| validate_quantity | খালি, লেখা, 0 বা কম, >1,000 |
| validate_budget | ঋণাত্মক, >1,000,000 |
| validate_reference_price | খালি হলে None, বাকিটা price |
| validate_date | ভুল ফরম্যাট, ভবিষ্যতের তারিখ |
| validate_choice | তালিকার বাইরের মান |

তারিখ হতে হবে YYYY-MM-DD, আর ভবিষ্যতের তারিখ চলবে না। বাজারের নাম config.MARKETS-এর বাইরে হলে বাতিল।

### load_products(): JSON পড়া

[`Shasroi_Bazar/file_handler.py`, lines 10-30](Shasroi_Bazar/file_handler.py#L10-L30) (important lines: 16, 19, 26, 29)

```python
def load_products(path: Path) -> tuple[dict, list]:
    problems = []
    products = {}
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        problems.append(f"{path.name} was not found, so there are no products.")
        return products, problems
    except json.JSONDecodeError:
        problems.append(f"{path.name} is broken (not valid JSON), so there are no products.")
        return products, problems

    for item in data:
        try:
            product = product_from_dict(item)
        except (KeyError, TypeError, ValueError):
            problems.append(f"{path.name}: skipped a product with missing or wrong values.")
            continue
        products[product.product_id] = product
    return products, problems
```

load_products() products.json পড়ে প্রতিটা item থেকে object বানায়। ফাইল না থাকলে বা JSON ভাঙা হলে crash না করে একটা problem message রাখে।

### load_prices(): CSV পড়া

[`Shasroi_Bazar/file_handler.py`, lines 69-88](Shasroi_Bazar/file_handler.py#L69-L88) (important lines: 74, 76, 82, 84)

```python
try:
    with open(path, encoding="utf-8", newline="") as file:
        rows = list(csv.reader(file))
except FileNotFoundError:
    if source == "mine":
        save_prices(path, [])
    else:
        problems.append(f"{path.name} was not found, so only your own prices are used.")
    return records, problems

for line_number, row in enumerate(rows[1:], start=2):
    if not row:
        continue
    reason = check_row(row, known_products, seen_ids)
    if reason:
        problems.append(f"{path.name} line {line_number}: {reason}")
        continue
    record = PriceRecord(row[0], row[1], row[2], row[3], float(row[4]), source)
    seen_ids.add(record.record_id)
    records.append(record)
```

নিজের দামের ফাইল না থাকলে নতুন খালি ফাইল বানায়। check_row() ঘর কম-বেশি, ID দুইবার, অচেনা পণ্য, ভুল তারিখ বা দাম ধরে। খারাপ লাইন লাইন নম্বরসহ problems-এ যায়, বাকিগুলো লোড হয়।

### OSError থেকে BazarError

[`Shasroi_Bazar/manager.py`, lines 58-74](Shasroi_Bazar/manager.py#L58-L74) (important lines: 61, 62)

```python
def save_my_prices(self) -> None:
    try:
        file_handler.save_prices(self.path(config.MY_PRICES_FILE), self.my_records)
    except OSError as error:
        raise BazarError(f"Could not save your prices: {error}") from error

def save_products(self) -> None:
    try:
        file_handler.save_products(self.path(config.PRODUCTS_FILE), self.products)
    except OSError as error:
        raise BazarError(f"Could not save the products: {error}") from error

def save_basket(self) -> None:
    try:
        file_handler.save_basket(self.path(config.BASKET_FILE), self.basket)
    except OSError as error:
        raise BazarError(f"Could not save the basket: {error}") from error
```

ফাইল লিখতে না পারলে Python OSError দেয়। manager.py সেটাকে BazarError বানায়, তাই window একই নিয়মে ধরে।

### basket.json আর TXT report

[`Shasroi_Bazar/file_handler.py`, lines 114-130](Shasroi_Bazar/file_handler.py#L114-L130) (important lines: 115, 117, 126, 127)

```python
    except FileNotFoundError:
        return empty_basket(), []
    except (json.JSONDecodeError, AttributeError, TypeError, ValueError):
        return empty_basket(), [f"{path.name} is broken, so the basket starts empty."]


def save_basket(path: Path, basket: dict) -> None:
    with open(path, "w", encoding="utf-8") as file:
        json.dump(basket, file, indent=2)


def save_report(text: str, folder: Path) -> Path:
    folder.mkdir(exist_ok=True)
    path = folder / f"report_{date.today().isoformat()}.txt"
    with open(path, "w", encoding="utf-8") as file:
        file.write(text)
    return path
```

basket ফাইল না থাকলে বা ভাঙা হলে খালি basket দিয়ে শুরু হয়। save_report() আজকের তারিখের নামে reports folder-এ TXT লেখে।

---

<a id="chapter-5"></a>

## অধ্যায় 5: analytics.py: NumPy দিয়ে হিসাব

*analytics.py: alert level, statistics, basket, budget*

এই chapter-এ analytics.py-এর alert, পরিসংখ্যান আর basket-এর হিসাব দেখব।

### Rule 1: পুরনো দামের সাথে z-score

[`Shasroi_Bazar/analytics.py`, lines 8-27](Shasroi_Bazar/analytics.py#L8-L27) (important lines: 13, 23, 25, 27)

```python
def get_history(record, records: list) -> list:
    history = []
    for other in records:
        if other is record:
            continue
        if other.product_id == record.product_id and other.date <= record.date:
            history.append(other.price)
    return history


def alert_level(record, product, records: list) -> tuple:
    z_limit, pct_limit = product.spike_limits()

    z = None
    history = get_history(record, records)
    if len(history) >= config.MIN_HISTORY:
        prices = np.array(history)
        std = np.std(prices, ddof=1)
        if std > 0:
            z = float((record.price - np.mean(prices)) / std)
```

get_history() একই পণ্যের আগের বা একই তারিখের অন্য সব দাম নেয়। অন্তত 5টা পুরনো দাম থাকলে NumPy দিয়ে mean আর std বের করে z-score হয়। z বলে দাম গড়ের চেয়ে কত std উপরে।

### Rule 2 আর তিনটা level

[`Shasroi_Bazar/analytics.py`, lines 19-40](Shasroi_Bazar/analytics.py#L19-L40) (important lines: 19, 29, 34, 36)

```python
z_limit, pct_limit = product.spike_limits()

z = None
history = get_history(record, records)
if len(history) >= config.MIN_HISTORY:
    prices = np.array(history)
    std = np.std(prices, ddof=1)
    if std > 0:
        z = float((record.price - np.mean(prices)) / std)

pct = product.percent_over_reference(record.price)

z_hit = z is not None and z >= z_limit
pct_hit = pct is not None and pct >= pct_limit

if z_hit and pct_hit:
    level = "Spike"
elif z_hit or pct_hit:
    level = "Watch"
else:
    level = "Normal"
return level, z, pct
```

limit আসে product.spike_limits() থেকে, তাই perishable পণ্য ঢিলা limit পায়। Rule 2 দেখে দাম reference price-এর চেয়ে কত শতাংশ বেশি। দুই rule সত্য হলে Spike, একটা হলে Watch, না হলে Normal।

### কখন Normal, Watch আর Spike

| Rule 1: z-score | Rule 2: reference % | Level |
|---|---|---|
| হ্যাঁ | হ্যাঁ | Spike |
| হ্যাঁ | না | Watch |
| না | হ্যাঁ | Watch |
| না | না | Normal |

শুরুতে সব reference price null, তাই তখন সর্বোচ্চ Watch আসে। README-র demo-তে পেঁয়াজের reference 60 দিলে 160 টাকায় Spike আসে।

### product_statistics(): মূল পরিসংখ্যান

[`Shasroi_Bazar/analytics.py`, lines 43-57](Shasroi_Bazar/analytics.py#L43-L57) (important lines: 46, 50, 51, 54)

```python
def product_statistics(records: list) -> dict:
    if not records:
        return {"count": 0}
    prices = np.array([r.price for r in records])
    latest = max(records, key=lambda r: r.date)
    return {
        "count": len(prices),
        "mean": float(np.mean(prices)),
        "median": float(np.median(prices)),
        "min": float(np.min(prices)),
        "max": float(np.max(prices)),
        "std": float(np.std(prices, ddof=1)) if len(prices) > 1 else 0.0,
        "latest": latest.price,
        "latest_date": latest.date,
    }
```

সব দাম NumPy array-তে নিয়ে count, mean, median, min, max আর std বের হয়। দাম একটাই হলে std 0.0 রাখা হয়।

### recent_records(): শেষ 365 দিন

[`Shasroi_Bazar/analytics.py`, lines 60-65](Shasroi_Bazar/analytics.py#L60-L65) (important lines: 63, 64, 65)

```python
def recent_records(records: list, days: int = config.RECENT_DAYS) -> list:
    if not records:
        return []
    newest = max(r.date for r in records)
    start = (date.fromisoformat(newest) - timedelta(days=days)).isoformat()
    return [r for r in records if r.date > start]
```

আজ থেকে না, ডেটার সবচেয়ে নতুন তারিখ থেকে 365 দিন পেছনে যায়। সস্তা বাজার, basket আর Spike-Watch গণনা এই ডেটা দিয়েই।

### বাজারের গড় আর সবচেয়ে সস্তা বাজার

[`Shasroi_Bazar/analytics.py`, lines 68-85](Shasroi_Bazar/analytics.py#L68-L85) (important lines: 72, 76, 84)

```python
def market_averages(product_id: str, records: list) -> dict:
    prices_by_market = {}
    for record in records:
        if record.product_id == product_id:
            prices_by_market.setdefault(record.market, []).append(record.price)

    averages = {}
    for market, prices in prices_by_market.items():
        averages[market] = float(np.mean(prices))
    return averages


def cheapest_market(product_id: str, records: list) -> tuple:
    averages = market_averages(product_id, records)
    if not averages:
        return None, None
    best = min(averages, key=averages.get)
    return best, averages[best]
```

market_averages() প্রতিটা বাজারে পণ্যটার গড় দাম বের করে। cheapest_market() সবচেয়ে কম গড়ের বাজার বেছে নেয়।

### Statistics tab

![Statistics tab](Shasroi_Bazar/docs/screenshots/3_statistics.png)

উপরের সংখ্যাগুলো সব দাম থেকে, কিন্তু cheapest market শেষ 365 দিন থেকে। নিচে Spike আর Watch দামগুলো, নতুনটা আগে।

### basket_plan(): পুরো basket এক বাজারে

[`Shasroi_Bazar/analytics.py`, lines 88-105](Shasroi_Bazar/analytics.py#L88-L105) (important lines: 93, 97, 103, 105)

```python
def basket_plan(items: dict, records: list) -> dict:
    averages = {pid: market_averages(pid, records) for pid in items}
    priced = [pid for pid in items if averages[pid]]
    unpriced = [pid for pid in items if not averages[pid]]

    common_markets = set()
    if priced:
        common_markets = set(config.MARKETS)
        for pid in priced:
            common_markets = common_markets & set(averages[pid])

    quantities = np.array([items[pid] for pid in priced])
    totals = {}
    for market in sorted(common_markets):
        prices = np.array([averages[pid][market] for pid in priced])
        totals[market] = float(np.dot(quantities, prices))

    best_market = min(totals, key=totals.get) if totals else None
```

শুধু সেই বাজার নেওয়া হয়, যেখানে basket-এর সব পণ্যের দাম আছে। np.dot() দিয়ে quantity আর দাম গুণ করে যোগ হয়, কম total-টাই best market।

### Split plan আর কত টাকা বাঁচে

[`Shasroi_Bazar/analytics.py`, lines 107-117](Shasroi_Bazar/analytics.py#L107-L117) (important lines: 110, 111, 117)

```python
split_plan = {}
split_total = 0.0
for pid in priced:
    market, price = cheapest_market(pid, records)
    cost = items[pid] * price
    split_plan[pid] = (market, price, cost)
    split_total += cost

saving = None
if best_market is not None:
    saving = totals[best_market] - split_total
```

split plan-এ প্রতিটা পণ্য তার সবচেয়ে সস্তা বাজার থেকে কেনা হয়। এক বাজারের total থেকে split total বাদ দিলে saving পাওয়া যায়।

### budget_status(): বাজেটের অবস্থা

[`Shasroi_Bazar/analytics.py`, lines 136-152](Shasroi_Bazar/analytics.py#L136-L152) (important lines: 137, 141, 143, 145)

```python
def budget_status(total: float, budget: float) -> tuple:
    if budget <= 0:
        return "No budget", "Set a weekly budget to compare."

    percent = budget_percent(total, budget)
    if percent <= config.BUDGET_CLOSE_PERCENT:
        status = "Within budget"
    elif percent <= config.BUDGET_FULL_PERCENT:
        status = "Close to budget"
    else:
        status = "Over budget"

    if total > budget:
        message = f"Tk {total:.2f} of Tk {budget:.2f} - over by Tk {total - budget:.2f}"
    else:
        message = f"Tk {total:.2f} of Tk {budget:.2f} ({percent:.0f}% used)"
    return status, message
```

budget-এর 90% পর্যন্ত Within, 100% পর্যন্ত Close, তার বেশি Over budget। budget না থাকলে No budget দেখায়।

### My Basket tab

![My Basket tab](Shasroi_Bazar/docs/screenshots/4_basket.png)

বামে প্রতিটা item তার সস্তা বাজারসহ, নিচে এক বাজারে পুরো basket। ডানে split plan, saving আর budget-এর progress bar।

---

<a id="chapter-6"></a>

## অধ্যায় 6: prepare_dataset.py: WFP ডেটাসেট

*prepare_dataset.py -> data/dataset_prices.csv*

এই ছোট script-টা WFP-এর বড় raw ফাইল থেকে অ্যাপের জন্য পরিষ্কার একটা CSV বানায়।

### raw ফাইল থেকে 759টা রেকর্ড

wfp_food_prices_bgd.csv → শুধু Retail আর BDT → 4টা বাজার, 10টা পণ্য → 2024-01-01 থেকে → ভুল দাম, duplicate বাদ → D0001 থেকে ID → dataset_prices.csv: 759

raw ফাইলটা বড়, তাই repo-তে নেই, HDX থেকে নামিয়ে data/raw-এ রাখতে হয়। script চালালে 759টা রেকর্ডের CSV তৈরি হয়।

### is_wanted(): কোন লাইন রাখব

[`Shasroi_Bazar/prepare_dataset.py`, lines 13-34](Shasroi_Bazar/prepare_dataset.py#L13-L34) (important lines: 14, 28, 30, 34)

```python
COMMODITY_TO_PRODUCT = {
    "Rice (coarse)": "RICE",
    "Wheat flour": "ATTA",
    "Lentils (masur)": "DAL",
    "Oil (soybean, fortified)": "OIL",
    "Sugar": "SUGAR",
    "Onions (imported, China)": "ONION",
    "Potatoes (Holland, white)": "POTATO",
    "Garlic (imported, China)": "GARLIC",
    "Chili (green)": "CHILLI",
    "Eggs (brown)": "EGG",
}


def is_wanted(row: dict) -> bool:
    if row["pricetype"] != "Retail" or row["currency"] != "BDT":
        return False
    if row["market"] not in KEEP_MARKETS:
        return False
    if row["commodity"] not in COMMODITY_TO_PRODUCT:
        return False
    return row["date"] >= START_DATE
```

COMMODITY_TO_PRODUCT WFP-এর নামকে অ্যাপের ID বানায়, যেমন Rice (coarse) হয় RICE। is_wanted() শুধু টাকায় Retail দাম, চারটা বাজার আর এই 10টা পণ্য রাখে। তারিখ 2024-01-01 বা পরের হতে হবে, ISO ফরম্যাট বলে string তুলনাই যথেষ্ট।

### duplicate বাদ আর record ID

[`Shasroi_Bazar/prepare_dataset.py`, lines 52-71](Shasroi_Bazar/prepare_dataset.py#L52-L71) (important lines: 55, 60, 65, 71)

```python
    try:
        price = round(float(row["price"]), 2)
    except ValueError:
        skipped += 1
        continue

    product_id = COMMODITY_TO_PRODUCT[row["commodity"]]
    key = (product_id, row["market"], row["date"])
    if key in seen:
        continue
    seen.add(key)
    kept.append([product_id, row["market"], row["date"], price])

kept.sort(key=lambda item: (item[2], item[0], item[1]))

with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["record_id", "product_id", "market", "date", "price"])
    for number, (product_id, market, date, price) in enumerate(kept, start=1):
        writer.writerow([f"D{number:04d}", product_id, market, date, price])
```

দাম সংখ্যা না হলে লাইনটা বাদ যায়, আর একই পণ্য, বাজার, তারিখ আবার এলে প্রথমটাই থাকে। তারিখ ধরে sort করে D0001, D0002 এভাবে ID দেওয়া হয়, D মানে dataset।

---

<a id="chapter-7"></a>

## অধ্যায় 7: manager.py: BazarManager

*Shasroi_Bazar/manager.py - window, files and calculations in one place*

এই chapter এ BazarManager class দেখব, যেটা window, ফাইল আর হিসাবকে জোড়া দেয়।

### কে কাকে ডাকে

gui.py: button click → BazarManager → validators: ইনপুট চেক → models: PriceRecord → analytics: হিসাব → file_handler: ফাইল

Window নিজে হিসাব বা ফাইলের কাজ করে না, সব কাজ BazarManager কে দিয়ে করায়। চেক হয় validators এ, record হয় models এ, হিসাব analytics এ, আর ফাইল file_handler এ।

### শুরুতে সব ডেটা লোড: load_all()

[`Shasroi_Bazar/manager.py`, lines 36-56](Shasroi_Bazar/manager.py#L36-L56) (important lines: 43, 47, 51, 55)

```python
def load_all(self) -> None:
    self.problems = []
    try:
        self.folder.mkdir(exist_ok=True)
    except OSError as error:
        self.problems.append(f"Could not create the data folder: {error}")

    self.products, problems = file_handler.load_products(self.path(config.PRODUCTS_FILE))
    self.problems.extend(problems)

    known_ids = set(self.products)
    self.dataset_records, problems = file_handler.load_prices(
        self.path(config.DATASET_FILE), "dataset", known_ids)
    self.problems.extend(problems)

    self.my_records, problems = file_handler.load_prices(
        self.path(config.MY_PRICES_FILE), "mine", known_ids)
    self.problems.extend(problems)

    self.basket, problems = file_handler.load_basket(self.path(config.BASKET_FILE))
    self.problems.extend(problems)
```

Manager তৈরি হলেই load_all() চলে আর file_handler দিয়ে চারটা ফাইল পড়ে। Product, WFP এর 759 টা price, আপনার নিজের price আর basket, সব লোড হয়। কোনো ফাইলে ভুল থাকলে app crash করে না, message টা problems list এ জমা হয়।

### নতুন price যোগ আর duplicate চেক

[`Shasroi_Bazar/manager.py`, lines 101-117](Shasroi_Bazar/manager.py#L101-L117) (important lines: 102, 111, 112, 114)

```python
def check_duplicate(self, key: tuple, skip_id: str | None = None) -> None:
    used_keys = {r.key() for r in self.my_records if r.record_id != skip_id}
    if key in used_keys:
        raise DuplicateRecordError(
            "You already added a price for this product at this market on this date.")

def add_price(self, product_id: str, market: str, day: str, price_text) -> PriceRecord:
    self.get_product(product_id)
    market = validate_choice(market, config.MARKETS, "market")
    day = validate_date(day)
    price = validate_price(price_text)
    self.check_duplicate((product_id, market, day))

    record = PriceRecord(self.next_record_id(), product_id, market, day, price, "mine")
    self.my_records.append(record)
    self.save_my_prices()
    return record
```

add_price() আগে market, date আর price কে validators দিয়ে চেক করে। একই product, market আর date এ আপনার price আগে থাকলে DuplicateRecordError আসে। সব ঠিক থাকলে M0001 এর মতো ID দিয়ে PriceRecord বানিয়ে সাথে সাথে সেভ করে।

### Edit আর delete: শুধু নিজের price

[`Shasroi_Bazar/manager.py`, lines 125-146](Shasroi_Bazar/manager.py#L125-L146) (important lines: 127, 133, 143)

```python
def update_price(self, record_id: str, market: str, day: str, price_text) -> PriceRecord:
    record = self.find_record(record_id)
    if not record.can_change():
        raise BazarError("Prices from the dataset cannot be changed.")

    market = validate_choice(market, config.MARKETS, "market")
    day = validate_date(day)
    price = validate_price(price_text)
    self.check_duplicate((record.product_id, market, day), skip_id=record_id)

    record.market = market
    record.date = day
    record.price = price
    self.save_my_prices()
    return record

def delete_price(self, record_id: str) -> None:
    record = self.find_record(record_id)
    if not record.can_change():
        raise BazarError("Prices from the dataset cannot be deleted.")
    self.my_records.remove(record)
    self.save_my_prices()
```

can_change() দেখে record টা আপনার নিজের কিনা, WFP এর price বদলানো বা মোছা যায় না। Edit এ skip_id দেওয়া হয়, যাতে record টা নিজের সাথেই duplicate না ধরে।

### Search আর alert

[`Shasroi_Bazar/manager.py`, lines 148-164](Shasroi_Bazar/manager.py#L148-L164) (important lines: 154, 156, 158, 164)

```python
def search(self, text: str = "", product_id: str | None = None) -> list:
    text = text.strip().lower()
    results = []
    for record in self.all_records():
        if product_id and record.product_id != product_id:
            continue
        words = (f"{record.record_id} {record.product_id} "
                 f"{self.product_name(record.product_id)} {record.market} {record.date}")
        if text in words.lower():
            results.append(record)
    results.sort(key=lambda r: r.date, reverse=True)
    return results

def alert_for(self, record: PriceRecord) -> tuple:
    product = self.get_product(record.product_id)
    same_product = [r for r in self.all_records() if r.product_id == record.product_id]
    return analytics.alert_level(record, product, same_product)
```

search() ID, product, market আর date এ search text খোঁজে, নতুন date আগে দেখায়। alert_for() একই product এর সব price analytics.alert_level() কে দেয়। ফেরত আসে Normal, Watch বা Spike, সাথে z-score আর reference থেকে শতাংশ।

### Basket আর budget

[`Shasroi_Bazar/manager.py`, lines 200-220](Shasroi_Bazar/manager.py#L200-L220) (important lines: 202, 212, 216, 218)

```python
def set_basket_item(self, product_id: str, quantity_text) -> None:
    self.get_product(product_id)
    self.basket["items"][product_id] = validate_quantity(quantity_text)
    self.save_basket()

def remove_basket_item(self, product_id: str) -> None:
    if product_id not in self.basket["items"]:
        raise RecordNotFoundError("That product is not in your basket.")
    del self.basket["items"][product_id]
    self.save_basket()

def set_budget(self, budget_text) -> None:
    self.basket["budget"] = validate_budget(budget_text)
    self.save_basket()

def basket_plan(self) -> dict:
    plan = analytics.basket_plan(self.basket["items"], self.recent_records())
    budget = self.basket["budget"]
    plan["status"] = analytics.budget_status(plan["split_total"], budget)
    plan["budget_percent"] = analytics.budget_percent(plan["split_total"], budget)
    return plan
```

Quantity আর budget ও আগে validators দিয়ে চেক হয়, তারপর basket.json সেভ হয়। basket_plan() এ analytics এর plan এর সাথে budget এর status যোগ হয়।

### Report সেভ: save_report()

[`Shasroi_Bazar/manager.py`, lines 276-284](Shasroi_Bazar/manager.py#L276-L284) (important lines: 278, 282, 283, 284)

```python
    lines.append("")
    lines.append("Price data: World Food Programme (WFP), via HDX, licence CC BY-IGO.")
    return "\n".join(lines) + "\n"

def save_report(self) -> Path:
    try:
        return file_handler.save_report(self.build_report(), self.reports_folder)
    except OSError as error:
        raise BazarError(f"Could not save the report: {error}") from error
```

save_report() পুরো summary টা reports folder এ আজকের date এর নামে .txt ফাইলে রাখে। OSError হলে সেটা BazarError হয়ে যায়, তাই window সহজ message দেখাতে পারে।

---

<a id="chapter-8"></a>

## অধ্যায় 8: gui.py: Tkinter উইন্ডো (মিড-টার্ম)

*Shasroi_Bazar/gui.py - BazarApp, the four mid-term tabs, EditDialog*

এই chapter এ gui.py এর window আর BazarManager এর সাথে তার যোগাযোগ দেখব।

### BazarApp: পুরো app একটা window

[`Shasroi_Bazar/gui.py`, lines 98-119](Shasroi_Bazar/gui.py#L98-L119) (important lines: 98, 107, 109, 116)

```python
        self.note.pack(fill="x")

    def show(self, value: str, note: str, colour: str = theme.TEXT) -> None:
        self.value.config(text=value, fg=colour)
        self.note.config(text=note)


class BazarApp(tk.Tk):
    def __init__(self, manager: BazarManager | None = None, online: OnlinePrices | None = None):
        super().__init__()
        self.manager = manager or BazarManager()
        self.online = online or OnlinePrices()
        self.product_labels = self.manager.product_labels()

        self.title("BazarWatch BD - Food Price Tracker")
        self.fit_to_screen()
        theme.apply_theme(self)

        self.build_header()
        self.build_summary_cards()

        notebook = ttk.Notebook(self)
```

BazarApp হলো tk.Tk এর subclass, শুরুতে সে BazarManager আর OnlinePrices বানায়। তারপর header, চারটা summary card আর ttk.Notebook দিয়ে tab গুলো তৈরি হয়।

### Header, summary card আর Add Price

![Header, summary card আর Add Price](Shasroi_Bazar/docs/screenshots/1_add_price_spike.png)

এই screenshot গুলো mid-term version এর, তাই এখানে চারটা tab। refresh_summary() চারটা card এর সংখ্যা manager থেকে আনে, Spike থাকলে লেখা লাল হয়। Add Price এ price সেভ করলে ডানে Normal, Watch বা Spike badge আসে।

### Button click থেকে BazarManager

[`Shasroi_Bazar/gui.py`, lines 293-304](Shasroi_Bazar/gui.py#L293-L304) (important lines: 296, 298, 299, 302)

```python
    product_id = self.product_labels.get(self.add_product.get())
    if product_id is None:
        return
    product = self.manager.products[product_id]
    reference = product.reference_price
    reference_text = f"Tk {reference:.2f}" if reference else "not set"
    kind = "perishable" if product.is_perishable() else "normal"
    self.product_info.config(text=f"Unit: {product.unit}   |   "
                                  f"Reference price: {reference_text}   |   Type: {kind}")

def save_price(self) -> None:
    product_id = self.product_labels.get(self.add_product.get())
```

Save price চাপলে save_price() form এর লেখাগুলো সোজা manager.add_price() কে দেয়। ভুল ইনপুট হলে manager BazarError তোলে, আর messagebox.showerror() সেটা দেখায়। ঠিক থাকলে show_result() badge দেখায় আর refresh_all() সব tab নতুন করে আঁকে।

### Records tab

![Records tab](Shasroi_Bazar/docs/screenshots/2_records.png)

Search box আর product filter দিয়ে manager.search() ডাকা হয়, Spike row লাল আর Watch কমলা। শুধু source 'mine' এর row edit বা delete করা যায়, delete এর আগে নিশ্চিত হতে জিজ্ঞেস করে।

### EditDialog: price বদলানোর ছোট window

[`Shasroi_Bazar/gui.py`, lines 840-856](Shasroi_Bazar/gui.py#L840-L856) (important lines: 846, 850, 853, 856)

```python
    self.after(PHOTO_POLL_MS, self.poll_photo)

def download_photo(self, store: str, image_path: str, path) -> None:
    """Runs in a helper thread, so the window does not freeze. It must not touch any
    widget (Tk is not thread-safe): it only puts the result in the queue."""
    try:
        online_photos.fetch_photo(store, image_path)
        self.photo_results.put((path, ""))
    except online_photos.PhotoError as error:
        self.photo_results.put((path, str(error)))
    except Exception as error:      # never leave poll_photo waiting forever
        self.photo_results.put((path, f"The photo could not be shown: {error}"))

def poll_photo(self) -> None:
    """Check (on the window's own thread) whether a download has finished."""
    try:
        path, error = self.photo_results.get_nowait()
```

grab_set() এর জন্য dialog খোলা থাকলে মূল window এ click করা যায় না। Save চাপলে update_price() চলে, ভুল হলে message box আসে, ঠিক হলে dialog বন্ধ হয়।

### Statistics tab

![Statistics tab](Shasroi_Bazar/docs/screenshots/3_statistics.png)

উপরের table আসে manager.statistics() থেকে, নিচে Spike আর Watch price গুলো। Set reference price একটা simpledialog খোলে, আর Save report একটা .txt report সেভ করে।

### My Basket tab

![My Basket tab](Shasroi_Bazar/docs/screenshots/4_basket.png)

প্রতিটা item তার সবচেয়ে সস্তা market এ, আর নিচে পুরো basket এক market থেকে কিনলে কত। ডানে budget bar, status অনুযায়ী তার রং সবুজ, কমলা বা লাল হয়।

### Error হলেও app চলতে থাকে

[`Shasroi_Bazar/gui.py`, lines 138-146](Shasroi_Bazar/gui.py#L138-L146) (important lines: 138, 139, 140, 142)

```python
    if self.manager.problems:
        messagebox.showwarning("Data problems", "\n".join(self.manager.problems))

def fit_to_screen(self) -> None:
    factor = theme.screen_factor(self)
    width = min(int(WINDOW_WIDTH * factor), self.winfo_screenwidth() - 40)
    height = min(int(WINDOW_HEIGHT * factor), self.winfo_screenheight() - TASKBAR_ROOM)
    self.geometry(f"{width}x{height}+20+10")
    self.minsize(int(900 * factor), int(560 * factor))
```

অপ্রত্যাশিত error হলে Tkinter report_callback_exception() ডাকে, আমরা সেটা message box এ দেখাই। তাই app বন্ধ হয় না, আর প্রতিটা পরিবর্তনের পর refresh_all() সব কিছু নতুন করে দেখায়।

---

<a id="chapter-9"></a>

## অধ্যায় 9: Online Shops ট্যাব আর online_manager.py

*Shasroi_Bazar/gui.py (OnlineTab), Shasroi_Bazar/online_manager.py (OnlinePrices)*

এই chapter এ final-term এর Online Shops tab আর তার পেছনের OnlinePrices class দেখব।

### Online Shops ট্যাব

![Online Shops ট্যাব](Shasroi_Bazar/docs/screenshots/5_online_shops_photo.png)

উপরে search, store আর category দিয়ে 4 টা shop এর product খোঁজা যায়, ডানে নিচে price check form। নিচে বামে দশটা staple এর online দাম বনাম WFP market দাম, যেমন rice online এ +84%।

### OnlinePrices.load(): ফাইল থেকে fair price

[`Shasroi_Bazar/online_manager.py`, lines 50-66](Shasroi_Bazar/online_manager.py#L50-L66) (important lines: 53, 59, 65, 66)

```python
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
```

load() আগে clean CSV পড়ে, তারপর price_check.csv থেকে আগে হিসাব করা fair price আর level জুড়ে দেয়। এখান থেকেই z-score এর spread বের হয়, তাই app খুলতে কোনো model চালাতে হয় না।

### search(): filter আর per unit সাজানো

[`Shasroi_Bazar/online_manager.py`, lines 76-93](Shasroi_Bazar/online_manager.py#L76-L93) (important lines: 77, 88, 92, 93)

```python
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
```

search() store আর category দিয়ে filter করে, তারপর search এর প্রতিটা শব্দ নামে থাকতে হয়। ফল সাজানো হয় unit আর per unit দাম দিয়ে, তাই প্রতি kg বা litre এ সবচেয়ে সস্তা আগে।

### OnlineTab: products table ভরা

[`Shasroi_Bazar/gui.py`, lines 750-771](Shasroi_Bazar/gui.py#L750-L771) (important lines: 755, 757, 758, 765)

```python
form = tk.Frame(panel, bg=theme.SOFT)
form.pack(anchor="w", pady=(6, 4), fill="x")
tk.Label(form, text="Product", bg=theme.SOFT, fg=theme.TEXT, font=theme.NORMAL).grid(
    row=0, column=0, sticky="w")
self.check_name = ttk.Entry(form, width=30)
self.check_name.grid(row=0, column=1, sticky="w", padx=(8, 0), pady=2)
tk.Label(form, text="Store", bg=theme.SOFT, fg=theme.TEXT, font=theme.NORMAL).grid(
    row=1, column=0, sticky="w")
self.check_store = ttk.Combobox(form, values=self.online.stores()[1:],
                                state="readonly", width=16)
self.check_store.current(0)
self.check_store.grid(row=1, column=1, sticky="w", padx=(8, 0), pady=2)
tk.Label(form, text="Price (Tk)", bg=theme.SOFT, fg=theme.TEXT, font=theme.NORMAL).grid(
    row=2, column=0, sticky="w")
price_row = tk.Frame(form, bg=theme.SOFT)
price_row.grid(row=2, column=1, sticky="w", padx=(8, 0), pady=2)
self.check_price_entry = ttk.Entry(price_row, width=10)
self.check_price_entry.pack(side="left")
self.check_price_entry.bind("<Return>", lambda event: self.check_price())
ttk.Button(price_row, text="Check", style="Accent.TButton",
           command=self.check_price).pack(side="left", padx=8)

```

Tab টা box গুলোর মান নিয়ে self.online.search() ডাকে, আর প্রথম 400 টা row দেখায়। Level অনুযায়ী row এর রং হয়, আর যাদের fair price নেই সেই outlier এ লেখা থাকে 'outlier'।

### train_model(): প্রথম check এ একবার

[`Shasroi_Bazar/online_manager.py`, lines 104-116](Shasroi_Bazar/online_manager.py#L104-L116) (important lines: 108, 111)

```python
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
```

train_model() outlier বাদে সব product এ PriceModel train করে, যেটা Ridge আর k-NN এর গড়। এটা প্রথম price check এর সময় একবারই চলে, কয়েক সেকেন্ড লাগে।

### check_price(): fair price, শতাংশ, z, level

[`Shasroi_Bazar/online_manager.py`, lines 125-146](Shasroi_Bazar/online_manager.py#L125-L146) (important lines: 127, 129, 139, 140)

```python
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
```

আগে নাম, store আর validate_price() দিয়ে দাম চেক হয়, model না থাকলে train হয়। নাম থেকে pack size আর category বের করে এক row বানানো হয়, model সেটার fair price দেয়। z হলো log দাম আর log fair price এর পার্থক্য ভাগ spread, z 1 থেকে Watch, 2 থেকে Spike।

### Check বোতাম আর রঙিন badge

[`Shasroi_Bazar/gui.py`, lines 785-802](Shasroi_Bazar/gui.py#L785-L802) (important lines: 786, 788, 794, 797)

```python
    self.store_box.current(0)
    self.category_box.current(0)
    self.refresh_products()

def refresh_products(self) -> None:
    clear_table(self.products_table)
    self.shown_products = []
    self.photo_wanted = None
    self.show_photo_message(PHOTO_HINT)
    if not self.online.has_data():
        self.products_count.config(text=" ".join(self.online.problems))
        return
    found = self.online.search(self.search_entry.get(), self.store_box.get(),
                               self.category_box.get())
    self.shown_products = list(found.head(ONLINE_ROWS_SHOWN).itertuples())
    for index, row in enumerate(self.shown_products):
        level = row.level if row.level in config.ALERT_LEVELS else "Normal"
        pack = "-" if pd_missing(row.size_value) else f"{row.size_value:g} {row.size_unit}"
```

Check চাপলে আগে 'Working...' দেখায়, update_idletasks() সেটা সাথে সাথে আঁকে। ভুল হলে message box নয়, নিচের লেখাতেই error আসে, আর badge এর রং level অনুযায়ী হয়।

### Demo: Teer Sugar 1kg, Chaldal

| Your price | Fair price | Difference | Level |
|---|---|---|---|
| Tk 300 | Tk 112 | +169%, z = 2.08 | Spike |
| Tk 130 | Tk 112 | z < 1 | Normal |

Chaldal এ Teer Sugar 1kg Tk 300 হলে fair price Tk 112, মানে +169%, z = 2.08, তাই Spike। একই জিনিস Tk 130 দিলে ফল Normal।

---

<a id="chapter-10"></a>

## অধ্যায় 10: ফাইনাল টার্ম: সমস্যা, প্রশ্ন আর ডেটা

*Problem, objectives, Q1-Q7, data sources and data understanding (notebook sections 1-4)*

এবার ফাইনাল টার্মের Data Science অংশ। এই চ্যাপ্টারে সমস্যা, প্রশ্ন আর ডেটার উৎস দেখব।

### সমস্যা আর 5টা লক্ষ্য

- 1. 42,191টা অনলাইন দাম পরিষ্কার করে অ্যাপে আনা
- 2. 10টা staple: অনলাইন দাম বনাম WFP বাজার দাম
- 3. কোন দোকান সস্তা, বড় প্যাকে কত সাশ্রয়
- 4. ন্যায্য দামের model: Normal / Watch / Spike
- 5. bigger-pack trap আগেই ধরা

ঢাকার অনেক পরিবার এখন অনলাইনে বাজার করে, কিন্তু দাম ন্যায্য কিনা বোঝা কঠিন। মিড-টার্মের অ্যাপ শুধু 10টা staple যাচাই করত, তাই এবার এই 5টা লক্ষ্য। শেষেরটা bigger-pack trap: বড় প্যাক যখন প্রতি কেজিতে উল্টো বেশি দামি।

### বিশ্লেষণের প্রশ্ন: Q1-Q4

| # | প্রশ্ন | পদ্ধতি |
|---|---|---|
| Q1 | চার দোকানে কী আছে, দাম কেমন? | data understanding, EDA |
| Q2 | staple কি অনলাইনে বেশি দামি? | staple matching, তুলনা |
| Q3 | একই product, কোথায় সস্তা? | product matching |
| Q4 | বড় প্যাকে প্রতি কেজি সস্তা? | pack size, correlation |

লক্ষ্যগুলো থেকে 7টা প্রশ্ন, প্রথম চারটা তুলনা আর EDA-র। দোকানে কী আছে, staple অনলাইনে দামি কিনা, কোথায় সস্তা, আর বড় প্যাকে সাশ্রয় হয় কিনা।

### machine learning প্রশ্ন: Q5-Q7

| # | প্রশ্ন | পদ্ধতি |
|---|---|---|
| Q5 | নাম থেকে ন্যায্য দাম বলা যায়? | Ridge, k-NN, random forest |
| Q6 | নামগুলো কি নিজেই দলে ভাগ হয়? | k-means (unsupervised) |
| Q7 | বড় প্যাক কি ফাঁদ? | logistic, tree, random forest |

শেষের তিনটা machine learning-এর। Q5 ন্যায্য দামের regression, Q6 নামের k-means clustering, আর Q7 trap ধরার classification।

### ডেটা কোথা থেকে এলো

| উৎস | সারি | সংগ্রহ |
|---|---|---|
| Chaldal | 3,374 | 10 Nov 2026 |
| Shwapno | 9,366 | 11 Nov 2026 |
| Prince Bazar | 7,791 | 11 Nov 2026 |
| Arogga (অনলাইন ফার্মেসি) | 21,660 | 11-12 Nov 2026 |
| WFP বাজার দাম (HDX) | 759 | Jan 2024 - Aug 2026 |

অনলাইন দাম এসেছে BD_Products_CSV repo থেকে, commit 0c1cbcd, চার দোকানে মোট 42,191টা। সংগ্রহে robots.txt মানা হয়েছে, একবারে একটা request, মাঝে অন্তত এক সেকেন্ড, কোনো লগইন ছাড়া। তুলনার জন্য আছে HDX থেকে WFP-র 759টা বাজার দাম, লাইসেন্স CC BY-IGO।

### raw ফাইল পড়া: load_raw()

[`Shasroi_Bazar/online_data.py`, lines 359-370](Shasroi_Bazar/online_data.py#L359-L370) (important lines: 363, 366, 368, 370)

```python
def load_raw(folder=config.ONLINE_RAW_FOLDER) -> pd.DataFrame:
    frames = []
    for store, file_name in STORE_FILES.items():
        path = folder / file_name
        frame = pd.read_csv(path, encoding="utf-8-sig", dtype=str, keep_default_na=False)
        missing = set(RAW_COLUMNS) - set(frame.columns)
        if missing:
            raise ValueError(f"{path.name} is missing the columns {sorted(missing)}")
        frame = frame[list(RAW_COLUMNS)].copy()
        frame.insert(0, "store", store)
        frames.append(frame)
    return pd.concat(frames, ignore_index=True)
```

data/online/raw-এর প্রতিটা CSV-তে তিনটা কলাম: name, price আর image_path। load_raw() dtype=str দিয়ে সব আগে text হিসেবে পড়ে, যাতে কিছু না হারায়। কলাম না থাকলে ValueError দেয়, তারপর store কলাম বসিয়ে চার টেবিল জোড়া লাগায়।

### ডেটা বোঝা: raw ডেটায় কী পেলাম

- 42,191 সারি, 4 কলাম, সব প্রথমে text
- কোনো ফাঁকা ঘর নেই, সব price-ই সংখ্যা
- দাম Tk 0.19 থেকে Tk 800,000 পর্যন্ত
- প্রতিটা দোকানে mean অনেক বেশি median-এর চেয়ে
- skewness: price 112.5, log price মাত্র -0.38

ভালো খবর: কোনো ফাঁকা ঘর নেই, আর সব price-ই সংখ্যা। কিন্তু দাম Tk 0.19 থেকে Tk 800,000 পর্যন্ত, আর mean সব দোকানে median-এর অনেক উপরে।

### তাই বিশ্লেষণে log price

![তাই বিশ্লেষণে log price](Shasroi_Bazar/figures/fig02_price_distribution.png)

মানে ডেটা খুব right-skewed, কিন্তু log নিলে প্রায় bell-shaped, skewness 112.5 থেকে -0.38। তাই বিশ্লেষণে আমরা log price নিই। duplicate, নানা বানানের unit আর একটা টাইপোও ধরা পড়ে, এগুলো পরের চ্যাপ্টারে ঠিক হবে।

---

<a id="chapter-11"></a>

## অধ্যায় 11: online_data.py: ডেটা পরিষ্কার করা

*Shasroi_Bazar/online_data.py: tidy text, pack size, unit price, categories, duplicates, outliers*

online_data.py 42,191টা raw সারি থেকে 40,848 সারির পরিষ্কার টেবিল বানায়। নোটবুক, অ্যাপ আর টেস্ট সবাই এই একই কোড চালায়।

### পরিষ্কার করার ধাপগুলো

লেখা গোছানো → ফাঁকা ও ভুল দাম বাদ → প্যাক সাইজ, unit_price → হুবহু duplicate বাদ → Tk 800,000 টাইপো বাদ → category, staple যোগ → outlier flag, CSV সেভ

clean() ধাপে ধাপে চলে, আর প্রতিটা ধাপে কয়টা সারি বদলালো তা log-এ লেখে। লেখা গোছানো দিয়ে শুরু, outlier চিহ্নিত করে শেষ, তারপর main() CSV সেভ করে।

### লেখা গোছানো: tidy_text() আর search_text()

[`Shasroi_Bazar/online_data.py`, lines 238-251](Shasroi_Bazar/online_data.py#L238-L251) (important lines: 239, 240, 247, 249)

```python
def tidy_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", str(text))
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"')
    text = text.replace("”", '"').replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", text).strip()


def search_text(text: str) -> str:
    """Lower-case text with spaces around punctuation, used for matching rules."""
    text = tidy_text(text).lower()
    text = re.sub(r"(\d),(\d)", r"\1\2", text)
    text = re.sub(r"[\-_/|,;:!?\[\]{}\"'`]+", " ", text)
    text = text.replace("(", " ( ").replace(")", " ) ")
    return re.sub(r"\s+", " ", text).strip()
```

tidy_text() Unicode-কে NFKC-তে আনে, বাঁকা quote, dash আর বাড়তি space ঠিক করে। search_text() নিয়ম মেলানোর জন্য সব ছোট হাতের করে, চিহ্নগুলো space বানায়।

### একই unit-এর নানা বানান

[`Shasroi_Bazar/online_data.py`, lines 38-56](Shasroi_Bazar/online_data.py#L38-L56) (important lines: 41, 47, 50, 55)

```python
# Pack sizes. Strength in mg (medicine) is not a pack size, so it is left out.
UNIT_WORDS = {
    "kg": "kg", "kgs": "kg", "kilo": "kg",
    "g": "g", "gm": "g", "gms": "g", "gram": "g", "grams": "g", "gr": "g", "grm": "g",
    "ml": "ml", "mls": "ml",
    "l": "L", "ltr": "L", "ltrs": "L", "litre": "L", "liter": "L", "litres": "L",
    "liters": "L", "lit": "L",
    "pcs": "pcs", "pc": "pcs", "piece": "pcs", "pieces": "pcs", "pis": "pcs",
}
SIZE_PATTERN = re.compile(
    r"(?<![\w.])(\d+(?:\.\d+)?)\s*(" + "|".join(sorted(UNIT_WORDS, key=len, reverse=True))
    + r")(?![a-z])")
MULTI_PACK_PATTERN = re.compile(r"(\d+)\s*[x×*]\s*(\d+(?:\.\d+)?)\s*(" +
                                "|".join(sorted(UNIT_WORDS, key=len, reverse=True)) +
                                r")(?![a-z])")
# '100(±)10gm', '185(±65)gm' and '± 25 gm': the number after ± is how much the weight may
# differ, not the pack size, so it is removed before the size is read.
TOLERANCE_PATTERN = re.compile(
    r"\(\s*±\s*\)\s*\d+(?:\.\d+)?|\(\s*±\s*\d+(?:\.\d+)?\s*\)|±\s*\d+(?:\.\d+)?\s*")
```

দোকানগুলো g-কে লেখে gm, gms, gram, gr, আরও কত কী। UNIT_WORDS সব বানান 5টা unit-এ আনে, ওষুধের mg বাদ, কারণ ওটা প্যাকের সাইজ না। SIZE_PATTERN ধরে সংখ্যা আর unit, বাকি দুটো ধরে 2 x 500 gm আর ± লেখা।

### parse_size(): নাম থেকে প্যাকের সাইজ

[`Shasroi_Bazar/online_data.py`, lines 285-306](Shasroi_Bazar/online_data.py#L285-L306) (important lines: 285, 286, 291, 297)

```python
text = RANGE_PATTERN.sub(" ", tidy_text(text).lower())
text = TOLERANCE_PATTERN.sub(" ", search_text(text))

multi = MULTI_PACK_PATTERN.search(text)
if multi:
    count, value, unit = multi.groups()
    return fix_unit(int(count) * float(value), UNIT_WORDS[unit])

matches = [fix_unit(read_number(value), UNIT_WORDS[unit])
           for value, unit in SIZE_PATTERN.findall(text)]
matches = [(value, unit) for value, unit in matches if value > 0]
for value, unit in matches:
    if unit != "pcs":
        return value, unit
if matches:
    return matches[0]

dozen = DOZEN_PATTERN.search(text)
if dozen:
    return 12.0 * int(dozen.group(1) or 1), "pcs"
hali = HALI_PATTERN.search(text)
if hali:
```

প্রথমে diaper-এ লেখা বাচ্চার ওজন 12-25 kg মোছে, তারপর ±-এর সংখ্যা সরায়। 2 x 500 gm হলে 1000 g, আর 10pcs 450g হলে ওজনটাই জেতে, 450 g। না পেলে dozen মানে 12 পিস, hali মানে 4, per kg মানে 1 kg, নইলে NaN।

### সাইজের sanity rules

[`Shasroi_Bazar/online_data.py`, lines 262-276](Shasroi_Bazar/online_data.py#L262-L276) (important lines: 264, 265, 272, 274)

```python
def read_number(text: str) -> float:
    """'025' in 'Juice 025L' means 0.25, so a leading zero starts the decimals."""
    if len(text) > 1 and text.startswith("0") and "." not in text:
        return float("0." + text[1:])
    return float(text)


def fix_unit(value: float, unit: str) -> tuple:
    """Shops sometimes write 'l' for ml and 'kg' for g ('Lemon Can-250l'). No pack in these
    shops holds 50 litres or 100 kg, so bigger numbers are read as ml or g."""
    if unit == "L" and value >= config.ONLINE_MAX_LITRES:
        return value, "ml"
    if unit == "kg" and value >= config.ONLINE_MAX_KG:
        return value, "g"
    return value, unit
```

read_number(): Juice 025L মানে 0.25 L। fix_unit(): 50 বা বেশি L হলে ml, 100 বা বেশি kg হলে g, তাই 250l ক্যান আসলে 250 ml।

### Chaldal: সাইজ ছবির ফাইল নামে

[`Shasroi_Bazar/online_data.py`, lines 313-326](Shasroi_Bazar/online_data.py#L313-L326) (important lines: 320, 323, 324, 326)

```python
def pack_size(name: str, image_path: str, store: str) -> tuple:
    """Pack size from the name, or from the picture's file name when the name has none.

    Chaldal mostly leaves the size out of its names, but its picture names have it. Their
    first number is the '±' amount when the name has one ('...-25-gm-250-gm' is 250 g), and
    they drop the decimal point (1.5 L is '15-ltr'), so the name is always tried first.
    """
    value, unit = parse_size(name)
    if unit is not None:
        return value, unit
    slug = slug_text(image_path)
    if store == "Chaldal" and "±" in name:
        slug = SIZE_PATTERN.sub(" ", slug, count=1)
    return parse_size(slug)
```

Chaldal নামে সাইজ প্রায় লেখে না, কিন্তু ছবির ফাইল নামে লেখে, যেমন balloon-20-pcs। তাই pack_size() আগে নাম দেখে, না পেলে image_path পড়ে। নামে ± থাকলে ফাইল নামের প্রথম সংখ্যাটা ± এর পরিমাণ, সেটা বাদ যায়।

### quantity, base_unit আর unit_price

[`Shasroi_Bazar/online_data.py`, lines 419-428](Shasroi_Bazar/online_data.py#L419-L428) (important lines: 424, 425, 426)

```python
# 4. Pack size and unit, from the name or the picture's file name.
sizes = [pack_size(n, p, s) for n, p, s in
         zip(data["name"], data["image_path"], data["store"])]
data["size_value"] = [value for value, _ in sizes]
data["size_unit"] = [unit for _, unit in sizes]
data["base_unit"] = data["size_unit"].map(BASE_UNIT)
data["quantity"] = data["size_value"] * data["size_unit"].map(TO_BASE)
data["unit_price"] = data["price"] / data["quantity"]
log.append(("Rows with a pack size found", int(data["size_unit"].notna().sum()),
            "units made the same: g, kg, ml, L, pcs"))
```

base_unit হয় kg, L বা pcs, আর quantity সেই unit-এ পরিমাণ, যেমন 500 g মানে 0.5 kg। unit_price হলো দাম ভাগ quantity, মানে প্রতি কেজি, লিটার বা পিসের দাম। 17,601টা সারির সাইজ নেই, বেশিরভাগ Arogga-র ওষুধ, ওগুলো NaN থাকে।

### 16টা category আর 10টা staple

[`Shasroi_Bazar/online_data.py`, lines 329-343](Shasroi_Bazar/online_data.py#L329-L343) (important lines: 331, 334, 340, 341)

```python
def find_category(name: str, store: str) -> str:
    text = search_text(name)
    for category, pattern in CATEGORY_PATTERNS:
        if pattern.search(text):
            return category
    return PHARMACY_DEFAULT if store == PHARMACY_STORE else "Other"


def find_staple(name: str, base_unit) -> str | None:
    text = search_text(name)
    for product_id, (include, exclude) in STAPLE_PATTERNS.items():
        if include.search(text) and not exclude.search(text):
            if base_unit == STAPLE_UNITS[product_id]:
                return product_id
    return None
```

find_category() 15টা keyword নিয়ম ক্রমে মেলায়, প্রথম মিলটাই category। কিছু না মিললে Arogga-য় Medicine & health, বাকি দোকানে Other, মোট 16টা। find_staple() অ্যাপের 10টা product খোঁজে: include মিলবে, exclude মিলবে না, unit-ও ঠিক হবে। তাই onion chips বা egg noodles staple হয় না।

### product_key: দুই দোকানে একই product

[`Shasroi_Bazar/online_data.py`, lines 346-356](Shasroi_Bazar/online_data.py#L346-L356) (important lines: 349, 351, 355, 356)

```python
def product_key(name: str, size_value, size_unit) -> str:
    """Words of the name, sorted, plus the pack size: equal for the same product in two shops."""
    text = TOLERANCE_PATTERN.sub(" ", search_text(name))
    text = SIZE_PATTERN.sub(" ", text)
    text = re.sub(r"[^a-z0-9ঀ-৿ ]+", " ", text)
    words = sorted(set(text.split()) - {"pack", "pet", "poly", "jar", "tin", "box", "bottle"})
    size = ""
    if size_unit is not None and not pd.isna(size_value):
        quantity = size_value * TO_BASE[size_unit]
        size = f"{quantity:g}{BASE_UNIT[size_unit]}"
    return " ".join(words) + "|" + size
```

product_key() সাইজ সরিয়ে শব্দ সাজায়, pack বা bottle-এর মতো শব্দ ফেলে দেয়। তারপর সাইজ জোড়ে, তাই যেকোনো দোকানে Teer Sugar 1kg হয় sugar teer|1kg।

### duplicate আর দামের টাইপো

[`Shasroi_Bazar/online_data.py`, lines 430-449](Shasroi_Bazar/online_data.py#L430-L449) (important lines: 433, 440, 446)

```python
# 5. Exact duplicates: same store, name, price and pack size.
data["product_key"] = [product_key(n, v, u) for n, v, u in
                       zip(data["name"], data["size_value"], data["size_unit"])]
duplicate = data.duplicated(["store", "product_key", "price"], keep="first")
log.append(("Exact duplicate rows (dropped)", int(duplicate.sum()),
            "same store, name, size and price"))
data = data[~duplicate].copy()

# Same product, different prices (Prince Bazar's two branches, Arogga strengths): kept,
# but counted, so averages per product can use one price per product.
data["name_repeats"] = data.groupby(["store", "product_key"])["price"].transform("size")
log.append(("Rows that share a name and size with another price (kept)",
            int((data["name_repeats"] > 1).sum()), "two branches or strengths"))

# 6. Price errors. Anything over the app's own price limit is a typing error at a grocery
# shop (the 800,000 Tk exercise book); real medicine can cost that much, so Arogga is kept.
too_high = (data["price"] > config.MAX_PRICE) & (data["store"] != PHARMACY_STORE)
log.append((f"Grocery prices over Tk {config.MAX_PRICE:,} (dropped as typos)",
            int(too_high.sum()), "; ".join(data.loc[too_high, "name"].head(3))))
data = data[~too_high].copy()
```

একই দোকান, product_key আর দাম মিললে duplicate, 1,342টা সারি বাদ। একই product-এর ভিন্ন দাম থাকলে বাদ যায় না, শুধু name_repeats-এ গোনা হয়। MAX_PRICE Tk 100,000-এর বেশি grocery দাম টাইপো, যেমন Tk 800,000-এর খাতা। Arogga-র দাম রাখা হয়, কারণ ক্যান্সারের ওষুধ সত্যিই এত দামি হতে পারে।

### robust z-score: robust_outliers()

[`Shasroi_Bazar/online_data.py`, lines 373-380](Shasroi_Bazar/online_data.py#L373-L380) (important lines: 375, 376, 379, 380)

```python
def robust_outliers(log_prices: pd.Series, limit: float) -> pd.Series:
    """True where a log price is far from the median, measured in MADs (robust z-score)."""
    median = log_prices.median()
    mad = (log_prices - median).abs().median()
    if mad == 0 or pd.isna(mad):
        return pd.Series(False, index=log_prices.index)
    robust_z = 0.6745 * (log_prices - median) / mad
    return robust_z.abs() > limit
```

mean আর std বড় দামে টেনে যায়, তাই এখানে median আর MAD। MAD হলো median থেকে দূরত্বগুলোর median, আর 0.6745 গুণ মানে 1.4826 গুণ MAD দিয়ে ভাগ।

### outlier: flag হয়, বাদ না

[`Shasroi_Bazar/online_data.py`, lines 457-470](Shasroi_Bazar/online_data.py#L457-L470) (important lines: 459, 460, 467, 470)

```python
# Outliers: prices far from the rest of their category (robust z-score on log price).
# They are flagged, not dropped, because most are real (a 20 kg rice sack, cancer drugs).
log_price = np.log(data["price"])
data["is_outlier"] = log_price.groupby(data["category"]).transform(
    lambda s: robust_outliers(s, config.ONLINE_OUTLIER_Z))
log.append((f"Price outliers in their category (robust z > {config.ONLINE_OUTLIER_Z:g}), "
            "flagged", int(data["is_outlier"].sum()), "kept, but left out of the model"))

# Staples: the price per kg must be close to the other packs of the same staple. A 5 kg
# bag that the shop labelled "Rice-Kg" gives a price per kg five times too high.
wrong_unit = unlikely_unit_price(data)
log.append(("Staple packs with an unlikely price per kg, flagged", int(wrong_unit.sum()),
            "; ".join(data.loc[wrong_unit, "name"].head(3))))
data["is_outlier"] = data["is_outlier"] | wrong_unit
```

প্রতিটা category-র ভেতরে log price-এর robust z, উপরে বা নিচে, 3.5 ছাড়ালে flag: মোট 176টা। বাদ যায় না, কারণ বেশিরভাগ আসল, যেমন 20 kg চালের বস্তা। staple-এর প্রতি কেজি দাম median থেকে 2.5 গুণ দূরে হলেও flag, যেমন Rice-Kg লেখা 7টা 5 kg বস্তা। মোট 183টা is_outlier, এগুলো তুলনা আর model-এর বাইরে থাকে।

### main(): products_clean.csv সেভ

[`Shasroi_Bazar/online_data.py`, lines 483-494](Shasroi_Bazar/online_data.py#L483-L494) (important lines: 489, 490, 492)

```python
def main() -> int:
    try:
        raw = load_raw()
    except FileNotFoundError as error:
        print(f"Could not find {error.filename}. See README.md for where to get it.")
        return 1
    data, log = clean(raw)
    data.to_csv(config.ONLINE_CLEAN_FILE, index=False, encoding="utf-8")
    for step, rows, note in log:
        print(f"{step:70} {rows:>7,}  {note}")
    print(f"Saved to {config.ONLINE_CLEAN_FILE}")
    return 0
```

main() clean() চালিয়ে টেবিলটা products_clean.csv-এ সেভ করে, আর log প্রিন্ট করে। এই ফাইলই পড়ে online_analysis.py আর অ্যাপের Online Shops ট্যাব।

---

<a id="chapter-12"></a>

## অধ্যায় 12: EDA আর চার্ট: online_analysis.py

*online_analysis.py: summaries, staples vs WFP, stores, pack sizes, correlations, plot_* charts*

এই চ্যাপ্টারে online_analysis.py এর EDA function আর চার্টগুলো দেখব। এই ফাইলের function গুলো table দেয়, তাই notebook, app আর test সবাই এগুলো ব্যবহার করে।

### store_summary(): দোকান ধরে সারাংশ

[`Shasroi_Bazar/online_analysis.py`, lines 82-94](Shasroi_Bazar/online_analysis.py#L82-L94) (important lines: 83, 84, 90, 94)

```python
def store_summary(data: pd.DataFrame) -> pd.DataFrame:
    summary = data.groupby("store").agg(
        products=("price", "size"),
        mean_price=("price", "mean"),
        median_price=("price", "median"),
        std_price=("price", "std"),
        min_price=("price", "min"),
        max_price=("price", "max"),
        with_pack_size=("size_unit", lambda s: s.notna().mean() * 100),
        on_promotion=("is_promo", lambda s: s.mean() * 100),
        outliers=("is_outlier", "sum"),
    )
    return summary.reindex(STORES).round(1)
```

groupby দিয়ে দোকান ধরে product সংখ্যা, গড়, median, std, min আর max দাম বের হয়। category_summary() একই হিসাব category ধরে করে, সাথে quartile আর মোটের ভাগ।

### চার্ট 1: category আর দোকান ধরে product

![চার্ট 1: category আর দোকান ধরে product](Shasroi_Bazar/figures/fig01_products_per_category.png)

প্রতিটা ঘরে একটা category আর একটা দোকানের product সংখ্যা। Arogga তে শুধু ওষুধই 16,120টা, আর grocery দোকানগুলো সব category তেই আছে।

### চার্ট 2: দামের distribution

![চার্ট 2: দামের distribution](Shasroi_Bazar/figures/fig02_price_distribution.png)

বাঁয়ে বেশিরভাগ product সস্তা, কিছু খুব দামি, মানে দাম right-skewed। ডানে log স্কেলে প্রায় ঘণ্টার আকার, তাই মডেল log price নিয়ে কাজ করে।

### staple_comparison(): 10টা staple বনাম বাজার

[`Shasroi_Bazar/online_analysis.py`, lines 126-147](Shasroi_Bazar/online_analysis.py#L126-L147) (important lines: 128, 129, 139, 141)

```python
def staple_comparison(data: pd.DataFrame, wfp: pd.DataFrame) -> pd.DataFrame:
    """For each of the ten app products: WFP market price next to the online prices."""
    staples = data[data["staple_id"].notna() & ~data["is_outlier"]]
    per_store = staples.pivot_table(index="staple_id", columns="store", values="unit_price",
                                    aggfunc="median")
    table = staples.groupby("staple_id").agg(
        online_packs=("unit_price", "size"),
        online_min=("unit_price", "min"),
        online_median=("unit_price", "median"),
        online_max=("unit_price", "max"),
    )
    table = table.join(per_store).join(wfp_latest(wfp))
    store_columns = [store for store in STORES if store in per_store.columns]
    table["cheapest_store"] = per_store[store_columns].idxmin(axis=1)
    table["cheapest_store_median"] = per_store[store_columns].min(axis=1)
    table["online_vs_market_percent"] = (
        (table["online_median"] - table["wfp_price"]) / table["wfp_price"] * 100)
    table["unit"] = [online_data.STAPLE_UNITS[pid] for pid in table.index]
    order = [pid for pid in STAPLE_ORDER if pid in table.index]
    numbers = table.select_dtypes("number").columns
    table[numbers] = table[numbers].round(2)
    return table.loc[order]
```

outlier বাদ দিয়ে 10টা staple এর প্রতি kg, litre বা piece দাম নেওয়া হয়। দোকানের median এর পাশে wfp_latest() থেকে WFP বাজারের সবশেষ দাম বসে, তারপর ফারাক হিসাব হয়।

### চার্ট 4: অনলাইন staple বনাম WFP বাজার

![চার্ট 4: অনলাইন staple বনাম WFP বাজার](Shasroi_Bazar/figures/fig04_staples_online_vs_market.png)

কালো ড্যাশ লাইন WFP বাজারের দাম, আর চাল অনলাইনে 84% বেশি, কারণ বেশিরভাগই branded প্যাক। পেঁয়াজ আর রসুন অনলাইনে সস্তা, আর 7টা staple এ Chaldal এর median সবচেয়ে কম।

### চার্ট 5: WFP বাজারের trend, 2024-2026

![চার্ট 5: WFP বাজারের trend, 2024-2026](Shasroi_Bazar/figures/fig05_wfp_trends_with_online.png)

সবুজ লাইন প্রতিটা staple এর মাসিক গড় বাজার দাম, এটাই trend চার্ট। কমলা বিন্দুটা নভেম্বর 2026 এর অনলাইন median।

### matched_products(): একই product, অনেক দোকান

[`Shasroi_Bazar/online_analysis.py`, lines 152-160](Shasroi_Bazar/online_analysis.py#L152-L160) (important lines: 157, 158, 159)

```python
def matched_products(data: pd.DataFrame) -> pd.DataFrame:
    """The same product (same name words and pack size) sold by two or more stores.

    One row per product, one column per store with that store's lowest price for it.
    """
    usable = data[data["size_unit"].notna() & ~data["is_outlier"]]
    prices = usable.groupby(["product_key", "store"])["price"].min().unstack()
    prices = prices[prices.notna().sum(axis=1) >= 2]
    return prices.reindex(columns=[s for s in STORES if s in prices.columns])
```

product_key হলো নামের শব্দ আর pack size দিয়ে বানানো চাবি। প্রতি দোকানের সর্বনিম্ন দাম এক কলামে যায়, আর 2টা বা বেশি দোকানে থাকা 1,340টা product রাখা হয়।

### চার্ট 6: কোন দোকান সবচেয়ে সস্তা?

![চার্ট 6: কোন দোকান সবচেয়ে সস্তা?](Shasroi_Bazar/figures/fig06_store_comparison.png)

48% shared product সব দোকানে একই দামে বিক্রি হয়, কারণ প্যাকেটে ছাপা MRP। দাম আলাদা হলে grocery দোকানের মধ্যে Chaldal 56.5% সময় সবচেয়ে সস্তা।

### pack_size_savings(): বড় প্যাকে কি সাশ্রয়?

[`Shasroi_Bazar/online_analysis.py`, lines 210-231](Shasroi_Bazar/online_analysis.py#L210-L231) (important lines: 217, 220, 221, 227)

```python
def pack_size_savings(data: pd.DataFrame) -> pd.DataFrame:
    """Products a store sells in two or more pack sizes: the largest pack's price per unit
    compared with the smallest pack's."""
    usable = data[data["size_unit"].notna() & ~data["is_outlier"]].copy()
    usable["base_name"] = usable["product_key"].str.split("|").str[0]
    usable = usable[usable["base_name"].str.len() > 0]
    rows = []
    for (store, base_name, unit), group in usable.groupby(["store", "base_name", "base_unit"]):
        if group["quantity"].nunique() < 2:
            continue
        small = group.loc[group["quantity"].idxmin()]
        large = group.loc[group["quantity"].idxmax()]
        rows.append({
            "store": store, "product": large["name"], "category": large["category"],
            "unit": unit, "small_size": small["quantity"], "large_size": large["quantity"],
            "small_unit_price": small["unit_price"], "large_unit_price": large["unit_price"],
            "size_ratio": large["quantity"] / small["quantity"],
            "saving_percent": (1 - large["unit_price"] / small["unit_price"]) * 100,
            "base_name": base_name, "sizes": int(group["quantity"].nunique()),
            "small_promo": bool(small["is_promo"]), "large_promo": bool(large["is_promo"]),
        })
    return pd.DataFrame(rows)
```

একই দোকান, নাম আর unit এর product এক group এ, যদি অন্তত 2টা size থাকে। সবচেয়ে ছোট আর বড় প্যাকের প্রতি unit দাম মিলিয়ে saving_percent বের হয়।

### চার্ট 7: বড় প্যাক বনাম ছোট প্যাক

![চার্ট 7: বড় প্যাক বনাম ছোট প্যাক](Shasroi_Bazar/figures/fig07_pack_size_savings.png)

2,163টা product এ বড় প্যাক median হিসেবে 10% সস্তা, কিন্তু 14% এ বড় প্যাকেই প্রতি unit দাম বেশি। ডানের scatter বলে, size এর ফারাক যত বেশি, সাশ্রয়ও সাধারণত তত বেশি।

### চার্ট 8: Spearman correlation

![চার্ট 8: Spearman correlation](Shasroi_Bazar/figures/fig08_correlations.png)

numeric_correlations() Spearman correlation দেয়, যা rank দেখে, তাই skew এ টলে না। Pack size আর প্রতি unit দামে -0.67, আর নামের দৈর্ঘ্য আর দামে 0.45।

### plot_ function: Matplotlib + Seaborn

[`Shasroi_Bazar/online_analysis.py`, lines 665-685](Shasroi_Bazar/online_analysis.py#L665-L685) (important lines: 666, 673, 681)

```python
def setup_charts() -> None:
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams.update({"figure.dpi": 110, "savefig.dpi": 150, "axes.titleweight": "bold"})


def save(figure, name: str, folder=config.FIGURES_FOLDER):
    folder.mkdir(parents=True, exist_ok=True)
    figure.tight_layout()
    figure.savefig(folder / f"{name}.png", bbox_inches="tight")
    return figure


def plot_category_heatmap(data: pd.DataFrame):
    counts = pd.crosstab(data["category"], data["store"]).reindex(columns=STORES)
    counts = counts.loc[counts.sum(axis=1).sort_values(ascending=False).index]
    figure, axis = plt.subplots(figsize=(8, 6.5))
    sns.heatmap(counts, annot=True, fmt="d", cmap="Greens", linewidths=0.5, cbar=False, ax=axis)
    axis.set_title("Products per category and store (clean data)")
    axis.set_xlabel("Store")
    axis.set_ylabel("Category")
    return save(figure, "fig01_products_per_category")
```

setup_charts() Seaborn theme বসায়; চার্ট আঁকা হয় Matplotlib এ, কোথাও Seaborn heatmap বা boxplot। save() চার্টটা figures ফোল্ডারে PNG হিসেবে রাখে, Agg backend থাকায় window খোলে না।

### কোন চার্ট কোন দিক দেখায়

| দিক | চার্ট | কী শিখলাম |
|---|---|---|
| Pattern | fig01, fig06 | দোকান ও category ভেদে ফারাক |
| Distribution | fig02, fig03, fig07 বাঁয়ে | দাম right-skewed |
| Trend | fig05 | বাজার দাম মাসে মাসে বদলায় |
| Relationship | fig08, fig07 ডানে | বড় প্যাকে unit দাম কম |
| Comparison | fig04 | চাল অনলাইনে 84% বেশি |

এভাবে pattern, distribution, trend আর relationship, চারটা দিকই চার্টে ধরা হয়েছে। run_all() আগে সব table বানায়, তারপর 10টা চার্ট figures ফোল্ডারে সেভ করে।

---

<a id="chapter-13"></a>

## অধ্যায় 13: Fair-price মডেল: Ridge, k-NN, Random Forest

*online_analysis.py: Q5 fair-price regression*

এবার machine learning অংশ, প্রশ্ন Q5। নাম, pack size, shop আর category দেখে একটা product-এর ন্যায্য দাম অনুমান করব।

### আগে কয়েকটা সহজ ধারণা

- Feature: মডেলকে যা দেখাই (নাম, size, shop)
- Target: যা অনুমান করতে হবে (দামের log)
- Train set: যেখান থেকে মডেল শেখে
- Test set: অচেনা product, এখানে পরীক্ষা
- Baseline: সহজ অনুমান, যাকে হারাতেই হবে

Feature হলো মডেলকে দেওয়া তথ্য, আর target হলো যে উত্তর সে অনুমান করবে। মডেল train set থেকে শেখে, তারপর test set-এর অচেনা product-এ পরীক্ষা দেয়। Baseline হলো খুব সহজ অনুমান, মডেলকে এটা হারাতেই হবে।

### Feature টেবিল: model_table()

[`Shasroi_Bazar/online_analysis.py`, lines 261-277](Shasroi_Bazar/online_analysis.py#L261-L277) (important lines: 263, 266, 267, 277)

```python
def model_table(data: pd.DataFrame) -> pd.DataFrame:
    table = pd.DataFrame({
        "name": data["name"],
        "store": data["store"],
        "category": data["category"],
        "unit": data["base_unit"].fillna("none"),
        "log_quantity": np.log(data["quantity"]).fillna(0.0),
        "has_size": data["quantity"].notna().astype(int),
        "is_promo": data["is_promo"].astype(int),
    }, index=data.index)
    return table[MODEL_FEATURES]


def product_groups(data: pd.DataFrame) -> pd.Series:
    """Rows with the same name words belong together, so a split never puts one size or one
    store's copy of a product in training and another in testing."""
    return data["product_key"].str.split("|").str[0]
```

model_table() 7টা feature বানায়: নাম, store, category, unit, log size, size আছে কিনা আর offer। Size না পেলে log_quantity হয় 0, তাই size ছাড়া product-ও বাদ পড়ে না। product_groups() size ছাড়া শুধু নামের শব্দ রাখে, এটা test-এ লাগবে।

### Ridge regression: make_price_model()

[`Shasroi_Bazar/online_analysis.py`, lines 280-295](Shasroi_Bazar/online_analysis.py#L280-L295) (important lines: 287, 289, 292, 295)

```python
def make_price_model(use_characters: bool = True, alpha: float = 1.0) -> Pipeline:
    """Ridge regression on the log price.

    Inputs: TF-IDF of the words in the name (and of 3-5 letter pieces, which catch brand
    names and spelling variants), store, category and unit (one-hot), log pack size, and
    whether the name has a size or a promotion.
    """
    text = [("words", TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True), "name")]
    if use_characters:
        text.append(("letters", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=3,
                                                sublinear_tf=True, max_features=150000), "name"))
    features = ColumnTransformer(text + [
        ("groups", OneHotEncoder(handle_unknown="ignore"), ["store", "category", "unit"]),
        ("numbers", "passthrough", ["log_quantity", "has_size", "is_promo"]),
    ])
    return make_pipeline(features, Ridge(alpha=alpha))
```

TF-IDF নামের শব্দকে সংখ্যায় বদলায়, বিরল শব্দের weight বেশি। char_wb TF-IDF নেয় 3 থেকে 5 অক্ষরের টুকরো, যা brand আর বানানের পার্থক্য ধরে। Store, category আর unit হয় one-hot, মানে 0 বা 1-এর column। Ridge হলো linear regression, যা বড় weight-কে শাস্তি দেয়, তাই overfit কম।

### k-nearest neighbours: মিল আছে এমন নাম

[`Shasroi_Bazar/online_analysis.py`, lines 318-331](Shasroi_Bazar/online_analysis.py#L318-L331) (important lines: 326, 330, 331)

```python
def make_neighbours_model(neighbours: int = 5) -> Pipeline:
    """k-nearest neighbours on the price per kg / litre / piece.

    It finds the products whose names share the most 3-5 letter pieces (cosine similarity
    of TF-IDF) and the same kind of unit, and averages their log price per unit, closer
    neighbours counting more. Fit it on log price minus log pack size.
    """
    features = ColumnTransformer([
        ("letters", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2,
                                    sublinear_tf=True), "name"),
        ("unit", OneHotEncoder(handle_unknown="ignore"), ["unit"]),
    ])
    return make_pipeline(features, KNeighborsRegressor(
        n_neighbors=neighbours, metric="cosine", weights="distance", algorithm="brute"))
```

k-NN নতুন product-এর সাথে নামে সবচেয়ে মিল আছে এমন 5টা product খোঁজে। মিল মাপে cosine distance দিয়ে, নামের অক্ষর-টুকরোর TF-IDF-এ। তারপর ওদের দামের গড় নেয়, কাছের জনের গুরুত্ব বেশি।

### চূড়ান্ত মডেল: PriceModel

[`Shasroi_Bazar/online_analysis.py`, lines 334-353](Shasroi_Bazar/online_analysis.py#L334-L353) (important lines: 345, 346, 350, 353)

```python
class PriceModel:
    """The final model: the average of Ridge (all products, all inputs) and k-nearest
    neighbours (similar names, per unit). Ridge rarely misses by a lot; the neighbours are
    closer for products the shops sell in several sizes."""

    def __init__(self, neighbours: int = 5):
        self.ridge = make_price_model()
        self.neighbours = make_neighbours_model(neighbours)

    def fit(self, table: pd.DataFrame, log_price):
        log_price = np.asarray(log_price)
        self.ridge.fit(table, log_price)
        self.neighbours.fit(table, log_price - table["log_quantity"].to_numpy())
        return self

    def predict_neighbours(self, table: pd.DataFrame) -> np.ndarray:
        return self.neighbours.predict(table) + table["log_quantity"].to_numpy()

    def predict(self, table: pd.DataFrame) -> np.ndarray:
        return (self.ridge.predict(table) + self.predict_neighbours(table)) / 2
```

PriceModel-এ Ridge শেখে পুরো log price, আর k-NN শেখে প্রতি kg, litre বা piece-এর দাম। predict_neighbours() আবার size যোগ করে, আর predict() দুটোর গড় নেয়। Ridge বড় ভুল কম করে, আর k-NN কয়েক size-এর product-এ বেশি কাছে যায়।

### Random forest: কেন পিছিয়ে পড়ল

[`Shasroi_Bazar/online_analysis.py`, lines 298-315](Shasroi_Bazar/online_analysis.py#L298-L315) (important lines: 306, 308, 313)

```python
def make_forest_model(components: int = 100, trees: int = 150) -> Pipeline:
    """Random forest regression on the log price (a tree model, for comparison with Ridge).

    Trees cannot use 100,000+ sparse word columns well, so the TF-IDF of the name words is
    first squeezed into `components` numbers with truncated SVD. Store, category and unit are
    one-hot, and the numbers are passed through as they are.
    """
    features = ColumnTransformer([
        ("words", make_pipeline(
            TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True),
            TruncatedSVD(components, random_state=config.RANDOM_SEED)), "name"),
        ("groups", OneHotEncoder(handle_unknown="ignore", sparse_output=False),
         ["store", "category", "unit"]),
        ("numbers", "passthrough", ["log_quantity", "has_size", "is_promo"]),
    ], sparse_threshold=0)
    return make_pipeline(features, RandomForestRegressor(
        n_estimators=trees, min_samples_leaf=2, max_features=0.33, n_jobs=-1,
        random_state=config.RANDOM_SEED))
```

তুলনার জন্য random forest-ও আছে, মানে 150টা decision tree-র গড়। Tree 1 লাখের বেশি sparse column ভালো সামলাতে পারে না, তাই TruncatedSVD নামকে 100টা সংখ্যায় চাপে। এতে brand আর size-এর খুঁটিনাটি হারায়, তাই এটা খারাপ করেছে।

### Baseline আর ন্যায্য test split

[`Shasroi_Bazar/online_analysis.py`, lines 370-388](Shasroi_Bazar/online_analysis.py#L370-L388) (important lines: 373, 383, 384, 385)

```python
def baseline_predict(train: pd.DataFrame, test: pd.DataFrame) -> np.ndarray:
    """Baseline: the median log price of the same store and category in the training rows."""
    log_price = np.log(train["price"])
    medians = log_price.groupby([train["store"], train["category"]]).median()
    overall = log_price.median()
    keys = zip(test["store"], test["category"])
    return np.array([medians.get(key, overall) for key in keys])


def evaluate_models(data: pd.DataFrame, forest_components: int = 100
                    ) -> tuple[pd.DataFrame, dict]:
    """Hold out 20% of the products (by name) and compare six approaches on them."""
    usable = data[~data["is_outlier"]]
    target = np.log(usable["price"]).to_numpy()
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=config.RANDOM_SEED)
    train_rows, test_rows = next(splitter.split(usable, target, product_groups(usable)))
    train, test = usable.iloc[train_rows], usable.iloc[test_rows]
    train_table, test_table = model_table(train), model_table(test)

```

Baseline একই store আর category-র median দামকেই অনুমান বলে। Target দামের log, কারণ দাম খুব right-skewed, কয়েকটা দামি product সব টেনে নিত। GroupShuffleSplit 20% নাম test-এ রাখে, একই নামের সব size আর shop একসাথে। তাই চেনা product test-এ ঢুকে score ফোলাতে পারে না।

### ভুল মাপার উপায়: price_errors()

[`Shasroi_Bazar/online_analysis.py`, lines 356-367](Shasroi_Bazar/online_analysis.py#L356-L367) (important lines: 362, 365, 366)

```python
def price_errors(actual: np.ndarray, predicted: np.ndarray) -> dict:
    """Errors in taka and in percent, from log prices."""
    actual_tk, predicted_tk = np.exp(actual), np.exp(predicted)
    percent = np.abs(predicted_tk - actual_tk) / actual_tk * 100
    residual = actual - predicted
    return {
        "r2_log": float(1 - (residual ** 2).sum() / ((actual - actual.mean()) ** 2).sum()),
        "rmse_log": float(np.sqrt((residual ** 2).mean())),
        "median_abs_error_tk": float(np.median(np.abs(predicted_tk - actual_tk))),
        "median_abs_percent_error": float(np.median(percent)),
        "within_25_percent": float((percent <= 25).mean() * 100),
    }
```

R² log price-এ মাপা হয়: 1 মানে নিখুঁত, 0 মানে সবসময় গড় দাম বলার সমান। Median percent error বলে সাধারণত কত শতাংশ ভুল, আর শেষটা বলে কত শতাংশ দাম 25%-এর মধ্যে।

### ফলাফল: অচেনা product-এ কোন মডেল কেমন

| মডেল | R² (log) | সাধারণ ভুল | 25%-এর মধ্যে |
|---|---|---|---|
| Baseline: store + category | 0.11 | 68% | 18% |
| Ridge: name words | 0.57 | 40% | 34% |
| Ridge: words + letters | 0.64 | 38% | 36% |
| Random forest (name SVD) | 0.49 | 47% | 30% |
| k-NN (k=5) | 0.59 | 32% | 43% |
| Ridge + k-NN গড় | 0.66 | 32% | 41% |

Baseline-এর R² মাত্র 0.11, সাধারণ ভুল 68%। অক্ষর যোগ করা Ridge 0.64, random forest 0.49, আর k-NN 0.59। Ridge আর k-NN-এর গড় সবচেয়ে ভালো: R² 0.66, সাধারণ ভুল 32%, তাই app এটাই ব্যবহার করে।

### fig09: price model-এর চার্ট

![fig09: price model-এর চার্ট](Shasroi_Bazar/figures/fig09_price_model.png)

বাঁ দিকে প্রতিটা মডেলের সাধারণ ভুল, মাঝে আসল বনাম অনুমান করা দাম। ডানে ভুলগুলো z-score হিসেবে, Watch আর Spike সীমার সাথে।

### 5-fold GroupKFold cross-validation

[`Shasroi_Bazar/online_analysis.py`, lines 423-440](Shasroi_Bazar/online_analysis.py#L423-L440) (important lines: 432, 433, 435)

```python
def cross_validate(data: pd.DataFrame, folds: int = 5) -> tuple[pd.DataFrame, np.ndarray]:
    """GroupKFold cross-validation of the final model. Also returns the out-of-fold
    prediction for every row: each product's price as guessed by a model that never saw it."""
    usable = data[~data["is_outlier"]]
    target = np.log(usable["price"]).to_numpy()
    features = model_table(usable)
    out_of_fold = np.zeros(len(usable))
    rows = []
    for fold, (train_rows, test_rows) in enumerate(
            GroupKFold(n_splits=folds).split(features, target, product_groups(usable)), start=1):
        model = PriceModel().fit(features.iloc[train_rows], target[train_rows])
        predicted = model.predict(features.iloc[test_rows])
        out_of_fold[test_rows] = predicted
        rows.append({"fold": fold, **price_errors(target[test_rows], predicted)})
    table = pd.DataFrame(rows).set_index("fold")
    table.loc["mean"] = table.mean()
    table.loc["std"] = table.iloc[:-1].std()
    return table.round(3), out_of_fold
```

cross_validate() GroupKFold দিয়ে 5 বার পরীক্ষা করে: প্রতিবার 4 ভাগে train, 1 ভাগে test। R² 0.661 ± 0.006, মানে মডেলটা স্থির। out_of_fold-এ প্রতিটা দাম না-দেখা মডেলের অনুমান, এটাই fair price।

---

<a id="chapter-14"></a>

## অধ্যায় 14: Price check: Normal, Watch, Spike

*online_analysis.py: price_check(), robust_spread(), price_level()*

এই চ্যাপ্টারে দেখব fair price এর সাথে মিলিয়ে প্রতিটা অনলাইন দাম কীভাবে Normal, Watch বা Spike হয়।

### run_all(): out-of-fold fair price থেকে CSV

[`Shasroi_Bazar/online_analysis.py`, lines 899-903](Shasroi_Bazar/online_analysis.py#L899-L903) (important lines: 899, 900, 903)

```python
results["cv"], out_of_fold = cross_validate(data)
results["checked"] = price_check(data, out_of_fold)
results["checked"][["product_key", "store", "name", "price", "fair_price",
                    "price_vs_fair_percent", "z", "level"]].to_csv(
    config.ONLINE_PRICE_CHECK_FILE, index=False)
```

cross_validate() প্রতিটা product এর দাম এমন মডেল দিয়ে অনুমান করে, যেটা সেটা দেখেনি। এই out-of-fold অনুমানই fair price, তাই মডেল মুখস্থ দাম দিয়ে বিচার করে না। ফলাফল data/online/price_check.csv ফাইলে সেভ হয়।

### price_check(): দাম বনাম fair price

[`Shasroi_Bazar/online_analysis.py`, lines 459-468](Shasroi_Bazar/online_analysis.py#L459-L468) (important lines: 462, 463, 466, 467)

```python
def price_check(data: pd.DataFrame, out_of_fold: np.ndarray) -> pd.DataFrame:
    """Fair price (from the model) and alert level for every product that is not an outlier."""
    usable = data[~data["is_outlier"]].copy()
    residual = np.log(usable["price"]).to_numpy() - out_of_fold
    spread = robust_spread(residual)
    usable["fair_price"] = np.exp(out_of_fold).round(2)
    usable["price_vs_fair_percent"] = ((usable["price"] / usable["fair_price"] - 1) * 100).round(1)
    usable["z"] = (residual / spread).round(2)
    usable["level"] = [price_level(z) for z in usable["z"]]
    return usable
```

log দাম থেকে log fair price বিয়োগ করলে হয় residual। residual কে robust spread দিয়ে ভাগ করলে z-score, আর price_level() লেভেল ঠিক করে।

### robust_spread() আর price_level()

[`Shasroi_Bazar/online_analysis.py`, lines 443-456](Shasroi_Bazar/online_analysis.py#L443-L456) (important lines: 447, 452, 454)

```python
def robust_spread(residual) -> float:
    """1.4826 x the median absolute deviation: the standard deviation of a normal curve with
    the same middle. The errors have long tails, so the plain standard deviation is too wide."""
    residual = np.asarray(residual, dtype=float)
    return float(1.4826 * np.median(np.abs(residual - np.median(residual))))


def price_level(z: float) -> str:
    """The app's alert words for an online price: how far above the model's fair price."""
    if z >= config.ONLINE_SPIKE_Z:
        return "Spike"
    if z >= config.ONLINE_WATCH_Z:
        return "Watch"
    return "Normal"
```

Spread হলো 1.4826 গুণ MAD, কারণ error এর লম্বা লেজে সাধারণ std অনেক বড় হয়। z কমপক্ষে 2 হলে Spike, কমপক্ষে 1 হলে Watch, নাহলে Normal; limit দুটো config থেকে আসে। দাম fair price এর নিচে হলে z মাইনাস, সেটাও Normal। ফলাফল 32,408টা Normal, 4,623টা Watch আর 3,634টা Spike।

### মিড-টার্ম alert বনাম অনলাইন alert

|  | মিড-টার্ম | অনলাইন |
|---|---|---|
| তুলনা কিসের সাথে | আগের দাম ও reference দাম | মডেলের fair price |
| Watch | দুই নিয়মের একটা সত্য | z ≥ 1 |
| Spike | দুই নিয়মই সত্য | z ≥ 2 |

শব্দ তিনটা মিড-টার্মের মতোই, তাই app এ মানেও একই। মিড-টার্মে z আর শতাংশ দুইটা নিয়ম ছিল, এখানে একটাই robust z-score।

---

<a id="chapter-15"></a>

## অধ্যায় 15: Bigger-pack trap: Classification মডেল

*online_analysis.py: Q7 pack_trap_table, make_trap_models, evaluate_trap_models*

Q7: বড় pack কি সবসময় প্রতি kg-তে সস্তা? 2,163 product-এর 305টায়, মানে 14.1%-এ, না। দেখব classifier মডেল এই bigger-pack trap আগেই ধরতে পারে কিনা।

### Label আর input: pack_trap_table()

[`Shasroi_Bazar/online_analysis.py`, lines 486-505](Shasroi_Bazar/online_analysis.py#L486-L505) (important lines: 488, 491, 496, 504)

```python
savings = pack_size_savings(data) if savings is None else savings
usable = data[data["size_unit"].notna() & ~data["is_outlier"]]
typical = usable.groupby(["category", "base_unit"])["unit_price"].median()
category_price = np.array([typical.get(key, np.nan) for key in
                           zip(savings["category"], savings["unit"])], dtype=float)
small_vs_category = np.log(savings["small_unit_price"].to_numpy() / category_price)
return pd.DataFrame({
    "store": savings["store"],
    "category": savings["category"],
    "unit": savings["unit"],
    "log2_size_ratio": np.log2(savings["size_ratio"]),
    "log_small_size": np.log(savings["small_size"]),
    "small_vs_category_price": np.nan_to_num(small_vs_category),
    "sizes": savings["sizes"].astype(int),
    "small_promo": savings["small_promo"].astype(int),
    "large_promo": savings["large_promo"].astype(int),
    "base_name": savings["base_name"],
    "product": savings["product"],
    "is_trap": (savings["large_unit_price"] > savings["small_unit_price"]).astype(int),
}, index=savings.index)
```

pack_trap_table() সেইসব product নেয়, যা একই shop 2 বা বেশি size-এ বেচে। Label is_trap হয় 1, যখন বড় pack-এর per unit দাম ছোটটার চেয়ে বেশি। Input শুধু যা ক্রেতা আগেই দেখে: store, category, size ratio, ছোট pack-এর size আর offer। small_vs_category_price বলে ছোট pack তার category-র তুলনায় কত দামি।

### চারটা মডেল: make_trap_models()

[`Shasroi_Bazar/online_analysis.py`, lines 514-531](Shasroi_Bazar/online_analysis.py#L514-L531) (important lines: 517, 523, 527, 529)

```python
def inputs(scale: bool) -> ColumnTransformer:
    return ColumnTransformer([
        ("groups", OneHotEncoder(handle_unknown="ignore"), TRAP_GROUPS),
        ("numbers", StandardScaler() if scale else "passthrough", TRAP_NUMBERS),
    ])

seed = config.RANDOM_SEED
return {
    TRAP_BASELINE: make_pipeline(inputs(False),
                                                DummyClassifier(strategy="most_frequent")),
    "Logistic regression": make_pipeline(inputs(True), LogisticRegression(
        class_weight="balanced", max_iter=2000)),
    "Decision tree (depth 4)": make_pipeline(inputs(False), DecisionTreeClassifier(
        max_depth=4, min_samples_leaf=20, class_weight="balanced", random_state=seed)),
    "Random forest (300 trees)": make_pipeline(inputs(False), RandomForestClassifier(
        n_estimators=300, min_samples_leaf=5, class_weight="balanced", n_jobs=-1,
        random_state=seed)),
}
```

Baseline DummyClassifier সবসময় বলে no trap। Logistic regression-এর জন্য StandardScaler সংখ্যাগুলো একই scale-এ আনে। Decision tree মাত্র 4 ধাপ গভীর, তাই পড়া যায়, আর random forest 300টা tree-র ভোট নেয়। class_weight balanced বিরল trap-কে বেশি গুরুত্ব দেয়, নাহলে মডেল শুধু no trap বলত।

### ন্যায্য পরীক্ষা: StratifiedGroupKFold

[`Shasroi_Bazar/online_analysis.py`, lines 558-573](Shasroi_Bazar/online_analysis.py#L558-L573) (important lines: 560, 561, 569, 573)

```python
inputs = table[TRAP_GROUPS + TRAP_NUMBERS]
target = table["is_trap"].to_numpy()
splitter = StratifiedGroupKFold(n_splits=folds, shuffle=True, random_state=config.RANDOM_SEED)
splits = list(splitter.split(inputs, target, table["base_name"]))

rows, probabilities = [], {}
for label, model in make_trap_models().items():
    probability = np.zeros(len(table))
    fold_auc = []
    for train_rows, test_rows in splits:
        model.fit(inputs.iloc[train_rows], target[train_rows])
        probability[test_rows] = model.predict_proba(inputs.iloc[test_rows])[:, 1]
        fold_auc.append(roc_auc_score(target[test_rows], probability[test_rows]))
    # 0.5 is the default cut, not a tuned one: tuning it on these same answers would
    # make the scores look better than they are.
    predicted = (probability >= 0.5).astype(int)
```

evaluate_trap_models() StratifiedGroupKFold দিয়ে 5 ভাগ করে। প্রতি ভাগে trap-এর হার প্রায় সমান, আর একই base_name একই ভাগে থাকে। প্রতিটা probability আসে এমন মডেল থেকে যে ওই product দেখেনি। Trap বলার সীমা 0.5, tune করা হয়নি, নাহলে score মিথ্যা ভালো দেখাত।

### Score: ROC-AUC, recall, precision

[`Shasroi_Bazar/online_analysis.py`, lines 575-584](Shasroi_Bazar/online_analysis.py#L575-L584) (important lines: 577, 581, 582, 583)

```python
rows.append({
    "model": label,
    "roc_auc": roc_auc_score(target, probability),
    "auc_fold_min": min(fold_auc),
    "auc_fold_max": max(fold_auc),
    "balanced_accuracy": balanced_accuracy_score(target, predicted),
    "traps_found_percent": recall_score(target, predicted, zero_division=0) * 100,
    "alerts_correct_percent": precision_score(target, predicted, zero_division=0) * 100,
    "accuracy_percent": float((predicted == target).mean() * 100),
})
```

ROC-AUC: একটা trap আর একটা normal pack নিলে, trap বেশি probability পায় কত শতাংশ সময়। Recall বলে কত শতাংশ trap ধরা পড়ল, precision বলে কত শতাংশ সতর্কতা সত্যি। Accuracy বিভ্রান্ত করে: সবসময় no trap বললেই 85.9% ঠিক, কিন্তু একটা trap-ও ধরা পড়ে না।

### ফলাফল: 5-fold cross-validation

| মডেল | ROC-AUC | Trap ধরল | সতর্কতা সঠিক |
|---|---|---|---|
| Baseline: always no trap | 0.50 | 0% | 0% |
| Logistic regression | 0.66 | 61% | 20% |
| Decision tree (depth 4) | 0.63 | 49% | 22% |
| Random forest (300 trees) | 0.72 | 51% | 30% |

Baseline-এর ROC-AUC 0.50, মানে নিছক আন্দাজ। Random forest সবচেয়ে ভালো, 0.72, পাঁচ ভাগে 0.67 থেকে 0.77। এটা 51% trap ধরে, আর সতর্কতার 30% সত্যি, আন্দাজের 14%-এর প্রায় দ্বিগুণ।

### fig10: ROC, confusion matrix, importance

![fig10: ROC, confusion matrix, importance](Shasroi_Bazar/figures/fig10_pack_trap_classifier.png)

বাঁয়ে ROC curve: রেখা যত উপরে-বাঁয়ে, মডেল তত ভালো, ধূসর দাগ মানে আন্দাজ। মাঝে forest-এর confusion matrix: 305টা trap-এর 157টা ধরেছে, আর 372টা ভুল সতর্কতা।

### ব্যাখ্যা: tree-র নিয়ম আর importance

[`Shasroi_Bazar/online_analysis.py`, lines 586-601](Shasroi_Bazar/online_analysis.py#L586-L601) (important lines: 590, 596, 597, 598)

```python

best = scores.drop(index=TRAP_BASELINE)["roc_auc"].idxmax()
scores = scores.round(3)
models = make_trap_models()
tree = models["Decision tree (depth 4)"].fit(inputs, target)
forest = models["Random forest (300 trees)"].fit(inputs, target)
details = {
    "target": target,
    "probabilities": probabilities,
    "best": best,
    "confusion": confusion_matrix(target, (probabilities[best] >= 0.5).astype(int)),
    "tree_rules": export_text(tree[-1], feature_names=input_names(tree), decimals=2),
    "importance": grouped_importance(forest),
    "products": len(table),
    "trap_percent": round(float(target.mean() * 100), 1),
}
```

শেষে tree আর forest সব data-তে আবার train হয়, ব্যাখ্যার জন্য। export_text() tree-র নিয়ম লেখায় দেখায়, প্রথম প্রশ্নই বড় pack কত গুণ বড়। সবচেয়ে কাজের input: ছোট pack-এর তুলনামূলক দাম, category আর size ratio। AUC 0.72 আন্দাজের চেয়ে ভালো, কিন্তু যথেষ্ট না, তাই per unit দাম নিজে মিলিয়ে দেখুন।

---

<a id="chapter-16"></a>

## অধ্যায় 16: k-means: নামগুলো কি নিজে থেকে দল বাঁধে?

*online_analysis.py: cluster_names() (unsupervised learning)*

এবার unsupervised learning: label ছাড়া k-means দিয়ে দেখব নামগুলো নিজে থেকে দল বাঁধে কি না। cluster_names() run_all() এ নেই, notebook থেকে call করা হয়।

### TF-IDF, SVD আর KMeans

[`Shasroi_Bazar/online_analysis.py`, lines 617-631](Shasroi_Bazar/online_analysis.py#L617-L631) (important lines: 617, 620, 621, 630)

```python
groceries = data[(data["store"] != online_data.PHARMACY_STORE) & ~data["is_outlier"]]
vectorizer = TfidfVectorizer(min_df=3, stop_words="english", sublinear_tf=True,
                             token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z]+\b")
words = vectorizer.fit_transform(groceries["name"])
reducer = make_pipeline(TruncatedSVD(100, random_state=config.RANDOM_SEED),
                        Normalizer(copy=False))
points = reducer.fit_transform(words)

rng = np.random.default_rng(config.RANDOM_SEED)
sample = rng.choice(len(points), size=min(sample_size, len(points)), replace=False)
scores = []
for k in k_values:
    labels = KMeans(k, n_init=5, random_state=config.RANDOM_SEED).fit_predict(points)
    scores.append({"k": k, "silhouette": silhouette_score(points[sample], labels[sample])})
scores = pd.DataFrame(scores).set_index("k").round(3)
```

Arogga আর outlier বাদ দিয়ে 19,177টা grocery product নেওয়া হয়। নামের ইংরেজি শব্দ TF-IDF এ সংখ্যা হয়, তারপর TruncatedSVD দিয়ে 100 মাত্রায় ছোট হয়। k = 8 থেকে 56 পর্যন্ত KMeans চালিয়ে, 6,000টা sample এ silhouette score মাপা হয়।

### keyword category র সাথে মিলিয়ে দেখা

[`Shasroi_Bazar/online_analysis.py`, lines 651-659](Shasroi_Bazar/online_analysis.py#L651-L659) (important lines: 652, 656, 657)

```python
clusters = pd.DataFrame(rows).sort_values("products", ascending=False).set_index("cluster")
purity = (clusters["products"] * clusters["category_share"]).sum() / clusters["products"].sum()
agreement = {
    "k": best_k,
    "products": len(groceries),
    "silhouette": round(float(silhouette_score(points[sample], labels[sample])), 3),
    "adjusted_rand_index": round(float(adjusted_rand_score(groceries["category"], labels)), 3),
    "purity_percent": round(float(purity), 1),
}
```

শেষ মডেলে k = 16, মানে keyword category যতটা ততটা দল, যাতে দুটো তুলনা করা যায়। Adjusted Rand index মাপে দল আর category কতটা মেলে, আর purity মাপে দলে প্রধান category র ভাগ।

### ফলাফল: k = 16

| মাপ | মান | মানে |
|---|---|---|
| Silhouette | 0.105 | দলগুলো স্পষ্ট আলাদা না |
| Adjusted Rand index | 0.012 | category র সাথে প্রায় মিল নেই |
| Purity | 40.8% | দলে category মিশে আছে |

Silhouette কম, আর k বাড়ালে বাড়তেই থাকে, তাই নামের কোনো স্বাভাবিক ছোট দল নেই। তবে shampoo বা chocolate এর মতো কিছু দল পরিষ্কার, আর এতে একটা ভুল category rule ধরা পড়েছিল। তাই k-means শুধু একটা check; আসল কাজ করে keyword category আর supervised মডেল।

---

<a id="chapter-17"></a>

## অধ্যায় 17: Notebook, টেস্ট আর reproducibility

*final_term_analysis.ipynb, tests/, requirements.txt*

এই অধ্যায়ে দেখব notebook কীভাবে সাজানো, 84টা টেস্ট কী যাচাই করে, আর ফল কীভাবে আবার বানানো যায়।

### final_term_analysis.ipynb: কোর্সের 8টা ধাপ

1. Problem definition → 2. Data collection → 3-4. Understanding + EDA → 5. Cleaning: od.clean() → 6. Charts: oa.run_all() → 7. Modeling → 8. Interpretation

Notebook-টা কোর্সের 8টা ধাপ ধরে সাজানো। Cleaning, chart আর model-এর কাজ এটা নিজে করে না, app-এর online_data আর online_analysis module ডাকে। তাই notebook, app আর টেস্টে একই code চলে, ফলও একই আসে।

### tests/: 7টা ফাইলে 84টা টেস্ট

| ফাইল | কী যাচাই করে | টেস্ট |
|---|---|---|
| test_models + test_validators | class আর input-এর নিয়ম | 6 + 9 |
| test_analytics | Normal/Watch/Spike, basket | 15 |
| test_manager | load, save, edit, delete | 19 |
| test_gui | window-এর form আর টেবিল | 5 |
| test_online_data | pack size, category, cleaning | 17 |
| test_online_analysis | model, trap, price check | 13 |

সব টেস্ট Python-এর unittest দিয়ে লেখা, 7টা ফাইলে মোট 84টা। নতুন দুটো online ফাইলে cleaning, model আর price check-এর 30টা টেস্ট।

### helpers.py: আসল ফাইলে হাত না দিয়ে টেস্ট

[`Shasroi_Bazar/tests/helpers.py`, lines 14-30](Shasroi_Bazar/tests/helpers.py#L14-L30) (important lines: 26, 28, 29)

```python
TEST_DATASET = """record_id,product_id,market,date,price
D0001,RICE,Dhaka Sadar,2026-01-15,50
D0002,RICE,Gazipur Sadar,2026-02-15,52
D0003,RICE,Dhaka Sadar,2026-03-15,48
D0004,RICE,Gazipur Sadar,2026-04-15,51
D0005,RICE,Dhaka Sadar,2026-05-15,49
D0006,OIL,Dhaka Sadar,2026-05-15,190
D0007,OIL,Gazipur Sadar,2026-05-15,185
"""


def make_data_folder() -> tuple[tempfile.TemporaryDirectory, Path]:
    temp = tempfile.TemporaryDirectory()
    folder = Path(temp.name)
    (folder / "products.json").write_text(json.dumps(TEST_PRODUCTS), encoding="utf-8")
    (folder / "dataset_prices.csv").write_text(TEST_DATASET, encoding="utf-8")
    return temp, folder
```

make_data_folder() একটা temporary folder-এ 3টা পণ্য আর 7টা দামের ছোট data লেখে। টেস্ট শেষে folder মুছে যায়, তাই আসল ফাইল কখনো বদলায় না।

### উদাহরণ: search আর check_price-এর টেস্ট

[`Shasroi_Bazar/tests/test_online_analysis.py`, lines 180-191](Shasroi_Bazar/tests/test_online_analysis.py#L180-L191) (important lines: 184, 185, 189, 190)

```python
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
```

Chaldal-এ sugar খুঁজলে সব ফল Chaldal-এর হতে হবে। একই চিনি Tk 900 দামে check করলে z-score, Tk 110-এর চেয়ে বড় হতেই হবে।

### টেস্ট চালানো

- python -m unittest -v  (project folder থেকে)
- screen না থাকলে window টেস্ট skip হয়
- macOS + Tk 9: test_gui একটা একটা করে চালাও

সব টেস্ট চালাতে project folder থেকে python -m unittest -v। macOS-এ Tk 9-এ এক process-এ কয়েকটা window খুললে বন্ধের সময় Python crash করতে পারে। তাই window-এর 5টা টেস্ট একটা একটা করে চালানো হয়, app নিজে ঠিক থাকে।

### Reproducibility: সবাই একই ফল পাবে

- pip install -r requirements.txt
- python online_data.py  -> clean CSV
- python online_analysis.py  -> chart আর 8টা model
- python main.py  -> app, Online Shops tab
- config.RANDOM_SEED = 42

requirements.txt দিয়ে library install করে এই তিনটা command চালালেই সব ফল আবার আসে। Split, forest, k-means-এর মতো সব random অংশে RANDOM_SEED 42 বসানো, তাই প্রতিবার একই ফল।

---

<a id="chapter-18"></a>

## অধ্যায় 18: রিপোর্ট বানানো: build_final_report.py

*Submission/build_final_report.py, docs/*

রিপোর্ট একটা Markdown ফাইলে লেখা, আর একটা script সেটা থেকে Word আর PDF বানায়।

### Markdown থেকে PDF

Report .md → pandoc + template.docx → A4, margin, page footer → soffice -> PDF → pdfinfo: পাতা <= 7?

pandoc docx বানায়, font আর spacing নেয় report_template.docx থেকে। তারপর set_page() Word ফাইলে A4 পাতা, margin আর page number footer বসায়। শেষে LibreOffice-এর soffice PDF বানায়।

### main(): চার ধাপ এক জায়গায়

[`Submission/build_final_report.py`, lines 75-88](Submission/build_final_report.py#L75-L88) (important lines: 76, 81, 84, 88)

```python
def page_count(pdf: Path) -> int:
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True)
    return int(re.search(r"Pages:\s+(\d+)", info.stdout).group(1))


def main() -> int:
    subprocess.run(["pandoc", str(SOURCE), "-o", str(DOCX), f"--reference-doc={TEMPLATE}",
                    f"--resource-path={FOLDER}"], check=True, cwd=FOLDER)
    set_page(DOCX)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(FOLDER),
                    str(DOCX)], check=True, capture_output=True)
    pages = page_count(PDF)
    print(f"{DOCX.name} and {PDF.name}: {pages} pages (limit {MAX_PAGES})")
    return 0 if pages <= MAX_PAGES else 1
```

প্রতিটা tool subprocess.run দিয়ে চলে, কিছু ভুল হলে script থেমে যায়। page_count() pdfinfo দিয়ে পাতা গোনে, 7-এর বেশি হলে script fail করে। এখন রিপোর্ট 5 পাতা।

### docs/: architecture documentation

- 02-arc42: architecture-এর 12টা section
- 03-c4-model: C4 diagram, স্তরে স্তরে
- 04-adr: 13টা decision record
- 05-rtm: requirement থেকে code আর টেস্ট

docs/ folder-এ আছে arc42, C4 diagram আর decision record। Requirements matrix দেখায় কোন requirement কোন code আর টেস্টে পূরণ হয়েছে।

---

<a id="chapter-19"></a>

## অধ্যায় 19: ফলাফল, সীমাবদ্ধতা আর লাইভ ডেমো

*Answers to Q1-Q7, limitations, live demo*

শেষ অধ্যায়ে সাতটা প্রশ্নের উত্তর, project-এর সীমাবদ্ধতা আর app-এর লাইভ ডেমো দেখব।

### Q1-Q4: ডেটা কী বলে

- Q1: 40,848 পণ্য, প্রায় অর্ধেক Arogga-র ওষুধ
- Q2: চাল অনলাইনে +84%, পেঁয়াজ-রসুন সস্তা
- Q3: 48% পণ্যের দাম সব দোকানে এক
- Q4: বড় প্যাক median 10% সস্তা, 14% ফাঁদ

Q1: চার দোকানে 40,848টা পরিষ্কার পণ্য, আর দাম খুব right-skewed। Q2: অনলাইনের চাল বাজারের চেয়ে 84% দামি, কারণ বেশিরভাগই branded বা premium প্যাক। Q3: দাম আলাদা হলে 57% ক্ষেত্রে Chaldal সবচেয়ে সস্তা। Q4: বড় প্যাক সাধারণত সস্তা, কিন্তু 14% ক্ষেত্রে প্রতি ইউনিটে বেশি দামি।

### Q5-Q7: model কী বলে

| প্রশ্ন | Model | ফল |
|---|---|---|
| Q5: fair price | Ridge + k-NN-এর গড় | R² 0.66 |
| Q6: নামের group | k-means, k = 16 | silhouette 0.105 |
| Q7: বড় প্যাকের ফাঁদ | random forest, 300 tree | ROC-AUC 0.72 |

Q5: নাম, সাইজ, দোকান আর category থেকে fair price অনুমান করা যায়। Q6: নামগুলো পরিষ্কার group-এ ভাগ হয় না, তাই k-means শুধু category-র একটা check। Q7: random forest আন্দাজের চেয়ে ভালো ফাঁদ ধরে, তবে পুরো ভরসার মতো না।

### সীমাবদ্ধতা

- অনলাইন দাম একবারের snapshot, কোনো trend নেই
- অনলাইনে branded প্যাক, বাজারে খোলা পণ্য
- Arogga-র catalogue-এর একটা অংশই নেওয়া
- Category আসে keyword rule থেকে
- Error প্রায় 31%: ছোট বাড়তি দাম ধরা যায় না

অনলাইন দাম একবারের snapshot, তাই কোনো trend নেই। Arogga-র পুরো catalogue নেওয়া হয়নি, আর category এসেছে keyword rule থেকে। Model-এর typical error প্রায় 31%, তাই এটা বড় বাড়তি দাম ধরে, ছোটখাটো না। আর কিছু ফাঁদ আসলে একই রকম নামের আলাদা পণ্য।

### লাইভ ডেমো: চার ধাপ

python main.py → Online Shops: rice, Shwapno → Staples টেবিল পড়ো → Teer Sugar 1kg, Tk 300

python main.py চালিয়ে Online Shops tab খোলো। rice খোঁজো, Store-এ Shwapno, Category-তে Rice, flour & grains। তারপর staples টেবিল পড়ো, শেষে একটা দাম check করো।

### Online Shops tab-এ ডেমোর ফল

![Online Shops tab-এ ডেমোর ফল](Shasroi_Bazar/docs/screenshots/5_online_shops_photo.png)

উপরে Shwapno-র চাল, প্রতি কেজির দামে সাজানো, সাথে fair price। নিচে দশটা staple-এর বাজার দর আর অনলাইনের দাম পাশাপাশি। Chaldal-এ Teer Sugar 1kg Tk 300 দিলে fair price Tk 112, z = 2.08, তাই Spike। প্রথম check-এ model train হয়, তাই প্রায় 5 সেকেন্ড লাগে।

*Shasroi Bazar · BazarWatch BD*

এই ছিল Shasroi Bazar-এর পুরো code walkthrough। দেখার জন্য ধন্যবাদ।
