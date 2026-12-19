# C4 Level 4: Code, Domain Models and errors

The classes behind the data: products, price records and the app's own error types. For
developers. The basket is not a class: it is a plain dictionary, described below.

## Domain classes

```mermaid
classDiagram
    direction LR
    class Product {
        +str product_id
        +str name
        +str unit
        +str category
        +float reference_price
        +is_perishable() bool
        +spike_limits() tuple
        +percent_over_reference(price) float
        +label() str
        +to_dict() dict
    }
    class PerishableProduct {
        +is_perishable() bool
        +spike_limits() tuple
    }
    class PriceRecord {
        +str record_id
        +str product_id
        +str market
        +str date
        +float price
        +str source
        +key() tuple
        +can_change() bool
        +to_row() list
    }
    class BazarManager {
        +dict products
        +list dataset_records
        +list my_records
        +dict basket
        +list problems
    }
    Product <|-- PerishableProduct : overrides spike_limits
    PriceRecord --> Product : product_id
    BazarManager "1" o-- "*" Product : products
    BazarManager "1" o-- "*" PriceRecord : dataset and own records
```

| Class | File | Notes |
|-------|------|-------|
| `Product` | `Shasroi_Bazar/models.py` | `reference_price` is `None` until the Shopper sets one. `spike_limits()` returns `(Z_LIMIT, PCT_LIMIT)` = `(2.0, 15.0)` |
| `PerishableProduct` | `Shasroi_Bazar/models.py` | Overrides `is_perishable()` (True) and `spike_limits()` = `(2.5, 25.0)`. Used for onion, potato and green chilli |
| `PriceRecord` | `Shasroi_Bazar/models.py` | `date` is an ISO text (`YYYY-MM-DD`), so text comparison sorts by date. `source` is `"dataset"` or `"mine"`; `can_change()` is True only for `"mine"`. `key()` = `(product_id, market, date)` is used to block duplicates |
| `BazarManager` | `Shasroi_Bazar/manager.py` | Owns the in-memory state. `products` maps product ID to `Product` |
| `product_from_dict()` | `Shasroi_Bazar/models.py` | Picks `PerishableProduct` when the JSON has `"perishable": true` |

The basket is a dictionary saved as `data/basket.json`:
`{"budget": float, "items": {product_id: quantity}}`. It is created by
`file_handler.empty_basket()` and edited by `BazarManager.set_basket_item`,
`remove_basket_item` and `set_budget`.

## Error classes

```mermaid
classDiagram
    class Exception
    class BazarError
    class ValidationError
    class DuplicateRecordError
    class RecordNotFoundError
    Exception <|-- BazarError
    BazarError <|-- ValidationError
    BazarError <|-- DuplicateRecordError
    BazarError <|-- RecordNotFoundError
```

| Error | Raised when |
|-------|-------------|
| `ValidationError` | Empty or non-numeric input, a value out of range, a date in the wrong format or in the future, an unknown market |
| `DuplicateRecordError` | The Shopper already has a price for the same product, market and date |
| `RecordNotFoundError` | The product, record or basket item does not exist |
| `BazarError` (itself) | A dataset price is edited or deleted, or a file cannot be saved (`OSError` is wrapped) |

## Data file shapes

| File | Shape |
|------|-------|
| `Shasroi_Bazar/data/products.json` | List of `Product.to_dict()` objects: `product_id`, `name`, `unit`, `category`, `reference_price`, `perishable` |
| `Shasroi_Bazar/data/dataset_prices.csv`, `Shasroi_Bazar/data/my_prices.csv` | Header `record_id,product_id,market,date,price` (`config.CSV_HEADER`), one `PriceRecord` per row |
| `Shasroi_Bazar/data/basket.json` | `{"budget": …, "items": {…}}` as above |

**Evidence:** `Shasroi_Bazar/models.py`, `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/data/products.json`
