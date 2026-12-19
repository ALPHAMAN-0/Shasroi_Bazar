# Datasets and their sources

This folder holds every dataset the project uses: the raw files exactly as they were collected,
and the processed files the code makes from them. The code reads the file paths from `config.py`.

## Where the data comes from

| Dataset | Source | Licence / terms | Collected |
|---|---|---|---|
| **Online shop prices** (final term) | [BD_Products_CSV](https://github.com/ALPHAMAN-0/BD_Products_CSV), commit `0c1cbcd` (21 Nov 2026): one `products.csv` per shop, made with crawler scripts kept in a separate project | The shops' terms limit copying, so the data is used only for this course project (research use). | Chaldal 10 Nov 2026, Shwapno and Prince Bazar 11 Nov 2026, Arogga 11-12 Nov 2026 |
| **WFP market prices** (mid-term) | World Food Programme (WFP), *Bangladesh - Food Prices*, on the Humanitarian Data Exchange (HDX): <https://data.humdata.org/dataset/wfp-food-prices-for-bangladesh> | CC BY-IGO | Monthly, January 2024 to August 2026 |

The crawlers followed each site's `robots.txt`, sent one request at a time with at least one
second between requests, and did not log in. Only the four CSV files were copied from
BD_Products_CSV, unchanged. Its product photos (about 2.2 GB, one `.webp` per product) are not
copied: the app downloads a photo from the same commit the first time a product is clicked in the
Online Shops tab, and keeps it in `online/images/<shop folder>/`. That folder is in `.gitignore`,
because the photos belong to the shops. `python online_photos.py Chaldal` (or `all`) downloads
the photos of whole shops in advance.

## Raw data (never changed by the code)

| File | Rows | Columns | Notes |
|---|---:|---|---|
| `online/raw/chaldal.csv` | 3,374 | `name`, `price`, `image_path` | Chaldal: the pack size is often only in the picture's file name |
| `online/raw/shwapno.csv` | 9,366 | `name`, `price`, `image_path` | Shwapno |
| `online/raw/prince_bazar.csv` | 7,791 | `name`, `price`, `image_path` | Prince Bazar: two branches, so some products appear twice |
| `online/raw/arogga.csv` | 21,660 | `name`, `price`, `image_path` | Arogga, an online pharmacy: mostly medicines without a pack size |
| **Total** | **42,191** | | `name` holds the brand, product and usually the pack size; `price` is Tk per pack. The loader adds a `store` column from the file name. |

The raw WFP file (`wfp_food_prices_bgd.csv`) is large, so it is not kept here. Download it from
the HDX page above into `data/raw/` and run `python prepare_dataset.py` to rebuild
`dataset_prices.csv`.

## Processed data (made by the code)

| File | Rows | Made by | What it holds |
|---|---:|---|---|
| `online/products_clean.csv` | 40,848 | `python online_data.py` (or notebook §5) | The cleaned online prices: 16 columns, described below |
| `online/staples_online_vs_market.csv` | 10 | `python online_analysis.py` | The app's ten staples: online minimum, median and maximum price per kg / litre / piece, the median per shop, the cheapest shop, and the newest WFP market price with the difference in percent |
| `online/price_check.csv` | 40,665 | `python online_analysis.py` | Every product not flagged as an outlier: its fair price from the model (predicted without seeing that product), the difference in percent, the z-score and the level (Normal 32,408, Watch 4,623, Spike 3,634) |
| `dataset_prices.csv` | 759 | `python prepare_dataset.py` | WFP prices of the ten staples in four markets near Dhaka: `record_id`, `product_id`, `market`, `date`, `price` (Tk) |

### Columns of `online/products_clean.csv`

| Column | Type | Meaning |
|---|---|---|
| `product_key` | text | Sorted name words + pack size, used to find the same product in two shops |
| `store` | text | Chaldal, Shwapno, Prince Bazar or Arogga |
| `name` | text | Product name, with tidy spaces, quote marks and Unicode |
| `price` | number | Price of one pack, in Tk |
| `size_value`, `size_unit` | number, text | Pack size as written (for example 500 and `g`); empty when the name has no size |
| `quantity` | number | Pack size in the base unit (500 g becomes 0.5) |
| `base_unit` | text | `kg`, `L` or `pcs` |
| `unit_price` | number | Price per kg, per litre or per piece, in Tk |
| `category` | text | One of 16 groups, from keyword rules |
| `staple_id` | text | The app's product ID (`RICE`, `EGG`, ...) when the product is one of the ten staples |
| `is_promo` | true/false | The name has an offer word |
| `has_bangla` | true/false | The name has Bangla letters |
| `name_repeats` | number | How many rows of the same shop have the same `product_key` (two branches or strengths) |
| `is_outlier` | true/false | The price is far from its category (robust z-score above 3.5) or a staple's price per kg is far from the staple's median; kept but left out of comparisons and models |
| `image_path` | text | The photo's file name in the source (`images/<name>.webp`); the app uses it to find and download the photo |

## Files the app writes

| File | What it holds |
|---|---|
| `products.json` | The app's ten products with unit, category, reference price and perishable flag |
| `my_prices.csv` | Prices you add in the app (`record_id`, `product_id`, `market`, `date`, `price`) |
| `basket.json` | Your basket items and weekly budget |
