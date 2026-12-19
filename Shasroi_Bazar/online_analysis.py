"""Analysis of the online shop prices (final-term extension).

Every function takes the clean table from online_data.py and returns a pandas table or
a small dict, so the notebook, the app and the tests can all use them. The charts are made
by the plot_* functions and saved to the figures folder.

Run it on its own to make every table and chart:

    python online_analysis.py
"""

import sys

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import seaborn as sns  # noqa: E402
from sklearn.cluster import KMeans  # noqa: E402
from sklearn.compose import ColumnTransformer  # noqa: E402
from sklearn.decomposition import TruncatedSVD  # noqa: E402
from sklearn.dummy import DummyClassifier  # noqa: E402
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor  # noqa: E402
from sklearn.feature_extraction.text import TfidfVectorizer  # noqa: E402
from sklearn.linear_model import LogisticRegression, Ridge  # noqa: E402
from sklearn.metrics import (adjusted_rand_score, balanced_accuracy_score,  # noqa: E402
                             confusion_matrix, precision_score, recall_score, roc_auc_score,
                             roc_curve, silhouette_score)
from sklearn.model_selection import (GroupKFold, GroupShuffleSplit,  # noqa: E402
                                     StratifiedGroupKFold)
from sklearn.neighbors import KNeighborsRegressor  # noqa: E402
from sklearn.pipeline import Pipeline, make_pipeline  # noqa: E402
from sklearn.preprocessing import Normalizer, OneHotEncoder, StandardScaler  # noqa: E402
from sklearn.tree import DecisionTreeClassifier, export_text  # noqa: E402

import config  # noqa: E402
import online_data  # noqa: E402

STORES = tuple(online_data.STORE_FILES)
STORE_COLOURS = dict(zip(STORES, ("#1f6f5c", "#d97706", "#2563eb", "#9333ea")))
STAPLE_ORDER = ("RICE", "ATTA", "DAL", "OIL", "SUGAR", "ONION", "POTATO", "GARLIC",
                "CHILLI", "EGG")
UNIT_LABELS = {"kg": "Tk per kg", "L": "Tk per litre", "pcs": "Tk per piece"}

MODEL_FEATURES = ["name", "store", "category", "unit", "log_quantity", "has_size", "is_promo"]
TRAP_GROUPS = ["store", "category", "unit"]
TRAP_NUMBERS = ["log2_size_ratio", "log_small_size", "small_vs_category_price", "sizes",
                "small_promo", "large_promo"]
TRAP_BASELINE = "Baseline: always 'no trap'"
TRAP_INPUT_LABELS = {
    "small_vs_category_price": "small pack's unit price vs its category",
    "log2_size_ratio": "how much bigger the big pack is",
    "log_small_size": "size of the small pack",
    "sizes": "number of sizes on sale",
    "small_promo": "offer on the small pack",
    "large_promo": "offer on the big pack",
}


# ---------------------------------------------------------------- data understanding

def dataset_overview(data: pd.DataFrame) -> pd.DataFrame:
    """One row per column: data type, how many values are filled in, distinct values, example."""
    rows = []
    for column in data.columns:
        values = data[column]
        example = values.dropna().iloc[0] if values.notna().any() else None
        rows.append({
            "column": column,
            "type": str(values.dtype),
            "filled": int(values.notna().sum()),
            "missing": int(values.isna().sum()),
            "distinct": int(values.nunique()),
            "example": example,
        })
    return pd.DataFrame(rows)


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


def category_summary(data: pd.DataFrame) -> pd.DataFrame:
    summary = data.groupby("category").agg(
        products=("price", "size"),
        stores=("store", "nunique"),
        median_price=("price", "median"),
        q1=("price", lambda s: s.quantile(0.25)),
        q3=("price", lambda s: s.quantile(0.75)),
        max_price=("price", "max"),
    )
    summary["share_percent"] = summary["products"] / summary["products"].sum() * 100
    return summary.sort_values("products", ascending=False).round(1)


# ---------------------------------------------------------------- staples vs WFP markets

def load_wfp(path=None) -> pd.DataFrame:
    path = path or config.DATA_FOLDER / config.DATASET_FILE
    wfp = pd.read_csv(path, parse_dates=["date"])
    return wfp


def wfp_latest(wfp: pd.DataFrame) -> pd.DataFrame:
    """Average market price of each product in its newest month in the WFP data."""
    newest = wfp.groupby("product_id")["date"].transform("max")
    latest = wfp[wfp["date"] == newest]
    return latest.groupby("product_id").agg(
        wfp_date=("date", "max"), wfp_price=("price", "mean"), wfp_markets=("market", "nunique"))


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


# ---------------------------------------------------------------- comparing stores

def matched_products(data: pd.DataFrame) -> pd.DataFrame:
    """The same product (same name words and pack size) sold by two or more stores.

    One row per product, one column per store with that store's lowest price for it.
    """
    usable = data[data["size_unit"].notna() & ~data["is_outlier"]]
    prices = usable.groupby(["product_key", "store"])["price"].min().unstack()
    prices = prices[prices.notna().sum(axis=1) >= 2]
    return prices.reindex(columns=[s for s in STORES if s in prices.columns])


def store_pair_differences(matched: pd.DataFrame) -> pd.DataFrame:
    """For every pair of stores, on the products both sell: how often the price is the same,
    how often each one is cheaper, and the average difference."""
    rows = []
    for position, first in enumerate(matched.columns):
        for second in matched.columns[position + 1:]:
            both = matched[[first, second]].dropna()
            if both.empty:
                continue
            difference = (both[first] - both[second]) / both[second] * 100
            different = difference[difference != 0]
            rows.append({
                "store_a": first, "store_b": second, "shared_products": len(both),
                "same_price_percent": round(float((difference == 0).mean() * 100), 1),
                "a_cheaper_percent": round(float((difference < 0).mean() * 100), 1),
                "b_cheaper_percent": round(float((difference > 0).mean() * 100), 1),
                "mean_a_vs_b_percent": round(float(difference.mean()), 1),
                "median_when_different": round(float(different.median()), 1)
                if len(different) else 0.0,
            })
    return pd.DataFrame(rows).sort_values("shared_products", ascending=False)


def cheapest_store_counts(matched: pd.DataFrame) -> pd.DataFrame:
    """Only products whose price is not the same everywhere: how often each store has the
    lowest price, and how much more than the lowest it charges on average."""
    lowest = matched.min(axis=1)
    differs = matched.max(axis=1) > lowest
    rows = []
    for store in matched.columns:
        sold = matched[store].notna() & differs
        premium = (matched.loc[sold, store] - lowest[sold]) / lowest[sold] * 100
        rows.append({
            "store": store,
            "shared_products": int(matched[store].notna().sum()),
            "price_differs": int(sold.sum()),
            "cheapest": int((premium == 0).sum()),
            "cheapest_percent": round(float((premium == 0).mean() * 100), 1),
            "mean_premium_percent": round(float(premium.mean()), 1),
        })
    table = pd.DataFrame(rows).set_index("store")
    table.attrs["same_everywhere_percent"] = round(float((~differs).mean() * 100), 1)
    return table


# ---------------------------------------------------------------- pack sizes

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


def size_price_correlation(data: pd.DataFrame) -> pd.DataFrame:
    """Spearman correlation between pack size and price per unit, per category (weight packs)."""
    usable = data[(data["base_unit"] == "kg") & ~data["is_outlier"]]
    rows = []
    for category, group in usable.groupby("category"):
        if len(group) < 30:
            continue
        rho = group["quantity"].corr(group["unit_price"], method="spearman")
        rows.append({"category": category, "packs": len(group), "spearman_rho": round(rho, 2)})
    return pd.DataFrame(rows).sort_values("spearman_rho")


def numeric_correlations(data: pd.DataFrame) -> pd.DataFrame:
    usable = data[~data["is_outlier"]]
    numbers = pd.DataFrame({
        "log price": np.log(usable["price"]),
        "log pack size": np.log(usable["quantity"]),
        "log price per unit": np.log(usable["unit_price"]),
        "name length": usable["name"].str.len(),
        "promotion": usable["is_promo"].astype(int),
        "Bangla in name": usable["has_bangla"].astype(int),
    })
    return numbers.corr(method="spearman").round(2)


# ---------------------------------------------------------------- price model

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

    results = {"Baseline: store + category median": baseline_predict(train, test)}
    for label, use_characters in (("Ridge: name words", False),
                                  ("Ridge: name words + letters", True)):
        model = make_price_model(use_characters)
        model.fit(train_table, target[train_rows])
        results[label] = model.predict(test_table)
    forest = make_forest_model(forest_components).fit(train_table, target[train_rows])
    results["Random forest (name SVD)"] = forest.predict(test_table)
    final = PriceModel().fit(train_table, target[train_rows])
    results["k-nearest neighbours (k=5)"] = final.predict_neighbours(test_table)
    results["Average of Ridge + neighbours"] = final.predict(test_table)

    rows = []
    for label, predicted in results.items():
        rows.append({"model": label, **price_errors(target[test_rows], predicted)})
    table = pd.DataFrame(rows).set_index("model").round(3)

    details = {"test": test, "actual": target[test_rows],
               "predicted": results["Average of Ridge + neighbours"],
               "train_rows": len(train), "test_rows": len(test)}
    return table, details


def errors_by_store(details: dict) -> pd.DataFrame:
    test = details["test"]
    rows = []
    for store in STORES:
        mask = (test["store"] == store).to_numpy()
        if mask.any():
            rows.append({"store": store, "test_products": int(mask.sum()),
                         **price_errors(details["actual"][mask], details["predicted"][mask])})
    return pd.DataFrame(rows).set_index("store").round(3)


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


# ---------------------------------------------------------------- bigger-pack trap classifier

def pack_trap_table(data: pd.DataFrame, savings: pd.DataFrame | None = None) -> pd.DataFrame:
    """One row per product that a store sells in two or more sizes, ready for a classifier.

    The answer to learn, is_trap, is 1 when the biggest pack costs MORE per kg / litre / piece
    than the smallest pack (a "bigger-pack trap"). The inputs are things a shopper can see
    before buying the big pack: store, category, unit, how much bigger the big pack is, the
    small pack's size, how dear the small pack is for its category, how many sizes are on
    sale, and whether either pack has an offer in its name.

    The typical price per unit of each category comes from all products. It never uses the
    label, and a check that worked it out again inside each cross-validation fold (training
    products only) gave the same score, so it does not leak the answer.
    """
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


def make_trap_models() -> dict:
    """A baseline and three classifiers for the bigger-pack trap.

    class_weight="balanced" makes a missed trap (the rare class, about 14%) count as much as
    all the normal packs together, so the models do not simply answer "no trap" every time.
    """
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


def input_names(model: Pipeline) -> list[str]:
    """Readable names of the columns a fitted pipeline's first step makes."""
    names = model[:-1].get_feature_names_out()
    return [name.split("__", 1)[-1] for name in names]


def grouped_importance(model: Pipeline) -> pd.Series:
    """Feature importance of a fitted tree model, with the one-hot columns of each input
    (for example every store_...) added together, so each input gets one number."""
    totals = {}
    for name, value in zip(input_names(model), model[-1].feature_importances_):
        source = next((group for group in TRAP_GROUPS if name.startswith(group + "_")), name)
        totals[source] = totals.get(source, 0.0) + float(value)
    return pd.Series(totals).sort_values(ascending=False)


def evaluate_trap_models(table: pd.DataFrame, folds: int = 5) -> tuple[pd.DataFrame, dict]:
    """Cross-validate every trap model with the same 5 folds.

    StratifiedGroupKFold keeps each fold close to the overall share of traps (stratified) and
    puts all the rows of one product name in the same fold (grouped), so a model is never
    tested on a product it has seen at another store. Each row's probability comes from the
    model that did not see it; the scores are measured on all those out-of-fold answers.
    """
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
        probabilities[label] = probability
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
    scores = pd.DataFrame(rows).set_index("model")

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
    return scores, details


# ---------------------------------------------------------------- clustering

def cluster_names(data: pd.DataFrame, k_values=range(8, 57, 8), final_k: int | None = None,
                  sample_size: int = 6000):
    """Unsupervised: group the grocery products (not Arogga's medicines) by the words in
    their names, with TF-IDF, SVD (100 dimensions) and k-means.

    The silhouette is measured for every k in k_values. The final model uses final_k groups,
    by default as many as there are keyword categories, so the two can be compared.
    Returns (silhouette per k, one row per cluster with its top words, a dict with the
    adjusted Rand index and the purity of the clusters against the keyword categories).
    """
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

    best_k = final_k or groceries["category"].nunique()
    model = KMeans(best_k, n_init=10, random_state=config.RANDOM_SEED).fit(points)
    labels = model.labels_
    centres = reducer.named_steps["truncatedsvd"].inverse_transform(model.cluster_centers_)
    terms = np.array(vectorizer.get_feature_names_out())

    rows = []
    for cluster in range(best_k):
        members = groceries[labels == cluster]
        rows.append({
            "cluster": cluster,
            "products": len(members),
            "top_words": ", ".join(terms[np.argsort(centres[cluster])[::-1][:6]]),
            "main_category": members["category"].mode().iloc[0],
            "category_share": round(float((members["category"] == members["category"].mode()
                                           .iloc[0]).mean() * 100), 1),
            "median_price": float(members["price"].median()),
        })
    clusters = pd.DataFrame(rows).sort_values("products", ascending=False).set_index("cluster")
    purity = (clusters["products"] * clusters["category_share"]).sum() / clusters["products"].sum()
    agreement = {
        "k": best_k,
        "products": len(groceries),
        "silhouette": round(float(silhouette_score(points[sample], labels[sample])), 3),
        "adjusted_rand_index": round(float(adjusted_rand_score(groceries["category"], labels)), 3),
        "purity_percent": round(float(purity), 1),
    }
    return scores, clusters, agreement


# ---------------------------------------------------------------- charts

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


def plot_price_distribution(data: pd.DataFrame):
    figure, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    for store in STORES:
        prices = data.loc[data["store"] == store, "price"]
        axes[0].hist(prices.clip(upper=5000), bins=60, histtype="step", linewidth=1.6,
                     color=STORE_COLOURS[store], label=store)
        sns.kdeplot(np.log10(prices), ax=axes[1], color=STORE_COLOURS[store], label=store,
                    linewidth=1.8)
    axes[0].set_title("Price (Tk), cut at 5,000: strongly right-skewed")
    axes[0].set_xlabel("Price (Tk)")
    axes[0].set_ylabel("Products")
    axes[0].legend()
    axes[1].set_title("log10 price: close to bell-shaped")
    axes[1].set_xlabel("log10 of price (1 = Tk 10, 3 = Tk 1,000)")
    axes[1].set_ylabel("Density")
    axes[1].legend()
    return save(figure, "fig02_price_distribution")


def plot_price_by_category(data: pd.DataFrame):
    order = data.groupby("category")["price"].median().sort_values().index
    figure, axis = plt.subplots(figsize=(10, 6.5))
    sns.boxplot(data=data, y="category", x="price", order=order, hue="category", legend=False,
                palette="viridis", showfliers=False, ax=axis)
    axis.set_xscale("log")
    axis.set_title("Price by category (log scale, outliers hidden)")
    axis.set_xlabel("Price (Tk, log scale)")
    axis.set_ylabel("")
    return save(figure, "fig03_price_by_category")


def plot_staples_vs_market(table: pd.DataFrame):
    figure, axes = plt.subplots(2, 5, figsize=(15, 6.5), sharey=False)
    for axis, product_id in zip(axes.flat, table.index):
        row = table.loc[product_id]
        stores = [s for s in STORES if s in table.columns and not pd.isna(row.get(s))]
        values = [row[s] for s in stores]
        axis.bar(range(len(stores)), values, color=[STORE_COLOURS[s] for s in stores])
        if not pd.isna(row["wfp_price"]):
            axis.axhline(row["wfp_price"], color="black", linestyle="--", linewidth=1.5,
                         label=f"WFP market {row['wfp_date']:%b %Y}")
        axis.set_xticks(range(len(stores)), [s.split()[0] for s in stores], rotation=30)
        axis.set_title(product_id)
        axis.set_ylabel(UNIT_LABELS[row["unit"]])
        axis.legend(fontsize=7, loc="lower right")
    figure.suptitle("Ten app staples: online median price per store vs WFP market price",
                    fontweight="bold")
    return save(figure, "fig04_staples_online_vs_market")


def plot_wfp_trends(wfp: pd.DataFrame, table: pd.DataFrame):
    monthly = wfp.groupby(["product_id", "date"])["price"].mean().reset_index()
    online_date = pd.Timestamp(config.ONLINE_DATE)
    figure, axes = plt.subplots(2, 5, figsize=(15, 6.5))
    for axis, product_id in zip(axes.flat, STAPLE_ORDER):
        series = monthly[monthly["product_id"] == product_id]
        axis.plot(series["date"], series["price"], color="#1f6f5c", marker="o", markersize=2.5,
                  linewidth=1.4, label="WFP markets (mean)")
        if product_id in table.index:
            axis.scatter([online_date], [table.loc[product_id, "online_median"]], color="#d97706",
                         s=45, zorder=3, label="Online median, Nov 2026")
        axis.set_title(product_id)
        axis.tick_params(axis="x", rotation=45, labelsize=7)
    axes.flat[0].legend(fontsize=7)
    figure.suptitle("Price trend in the WFP markets (2024-2026) and where online prices sit",
                    fontweight="bold")
    return save(figure, "fig05_wfp_trends_with_online")


def plot_store_comparison(cheapest: pd.DataFrame, pairs: pd.DataFrame):
    figure, axes = plt.subplots(1, 2, figsize=(14, 4.6))
    colours = [STORE_COLOURS[s] for s in cheapest.index]
    axes[0].bar(cheapest.index, cheapest["cheapest_percent"], color=colours)
    for x, (share, count) in enumerate(zip(cheapest["cheapest_percent"],
                                           cheapest["price_differs"])):
        axes[0].text(x, share + 1.5, f"{share:.0f}% of {count}", ha="center", fontsize=9)
    same = cheapest.attrs.get("same_everywhere_percent")
    axes[0].set_title("Where prices differ: how often each store is cheapest\n"
                      f"({same:.0f}% of shared products cost the same everywhere)")
    axes[0].set_ylabel("% of its shared products with a price difference")
    axes[0].set_ylim(0, 100)

    labels = [f"{a} vs {b} (n={n})" for a, b, n in
              zip(pairs["store_a"], pairs["store_b"], pairs["shared_products"])]
    left = np.zeros(len(pairs))
    parts = (("a_cheaper_percent", "first store cheaper", "#2e7d32"),
             ("same_price_percent", "same price", "#cbd5e1"),
             ("b_cheaper_percent", "second store cheaper", "#c62828"))
    for column, label, colour in parts:
        axes[1].barh(labels, pairs[column], left=left, color=colour, label=label)
        for y, (start, width) in enumerate(zip(left, pairs[column])):
            if width >= 7:
                axes[1].text(start + width / 2, y, f"{width:.0f}%", ha="center", va="center",
                             fontsize=8)
        left = left + pairs[column].to_numpy()
    axes[1].invert_yaxis()
    axes[1].set_xlim(0, 100)
    axes[1].set_title("Same product in two stores")
    axes[1].set_xlabel("% of shared products")
    axes[1].legend(loc="lower center", bbox_to_anchor=(0.5, -0.38), ncol=3, fontsize=8)
    return save(figure, "fig06_store_comparison")


def plot_pack_sizes(savings: pd.DataFrame):
    figure, axes = plt.subplots(1, 2, figsize=(13, 4.5))
    clipped = savings["saving_percent"].clip(-60, 80)
    axes[0].hist(clipped, bins=35, color="#1f6f5c")
    axes[0].axvline(savings["saving_percent"].median(), color="#d97706", linewidth=2,
                    label=f"median {savings['saving_percent'].median():.1f}%")
    axes[0].axvline(0, color="black", linewidth=0.8)
    axes[0].set_title(f"Bigger pack vs smaller pack ({len(savings)} products)")
    axes[0].set_xlabel("% cheaper per kg / litre / piece in the bigger pack")
    axes[0].set_ylabel("Products")
    axes[0].legend()

    axes[1].scatter(np.log2(savings["size_ratio"]), clipped, alpha=0.35, s=14, color="#2563eb")
    axes[1].axhline(0, color="black", linewidth=0.8)
    axes[1].set_title("Saving grows with the size difference")
    axes[1].set_xlabel("log2(bigger pack / smaller pack)  (1 = twice as big)")
    axes[1].set_ylabel("% saving per unit")
    return save(figure, "fig07_pack_size_savings")


def plot_correlations(correlations: pd.DataFrame):
    figure, axis = plt.subplots(figsize=(7, 5.5))
    sns.heatmap(correlations, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1,
                square=True, linewidths=0.5, ax=axis)
    axis.set_title("Spearman correlation between the numeric columns")
    return save(figure, "fig08_correlations")


def plot_model_results(table: pd.DataFrame, details: dict):
    figure, axes = plt.subplots(1, 3, figsize=(16, 4.8))
    names = [label.replace(": ", ":\n") for label in table.index]
    palette = {"Baseline": "#9ca3af", "Ridge": "#60a5fa", "Random": "#a78bfa",
               "k-nearest": "#fbbf24", "Average": "#1f6f5c"}
    colours = [next((c for key, c in palette.items() if label.startswith(key)), "#60a5fa")
               for label in table.index]
    axes[0].barh(names, table["median_abs_percent_error"], color=colours)
    for y, (error, r2) in enumerate(zip(table["median_abs_percent_error"], table["r2_log"])):
        axes[0].text(error + 1, y, f"{error:.0f}%  (R² {r2:.2f})", va="center", fontsize=8)
    axes[0].invert_yaxis()
    axes[0].set_xlim(0, max(table["median_abs_percent_error"]) * 1.45)
    axes[0].set_title("Typical error on held-out products")
    axes[0].set_xlabel("Median absolute % error (lower is better)")
    axes[0].tick_params(axis="y", labelsize=8)

    actual, predicted = details["actual"], details["predicted"]
    axes[1].scatter(actual / np.log(10), predicted / np.log(10), s=4, alpha=0.25,
                    color="#1f6f5c")
    low, high = np.percentile(actual / np.log(10), [0.5, 99.5])
    axes[1].plot([low, high], [low, high], color="#d97706", linewidth=1.5, label="perfect")
    axes[1].set_title("Actual vs predicted (final model)")
    axes[1].set_xlabel("Actual log10 price")
    axes[1].set_ylabel("Predicted log10 price")
    axes[1].legend()

    residual = actual - predicted
    axes[2].hist((residual / robust_spread(residual)).clip(-8, 8), bins=64, color="#2563eb")
    for limit, colour in ((config.ONLINE_WATCH_Z, "#d97706"), (config.ONLINE_SPIKE_Z, "#c62828")):
        axes[2].axvline(limit, color=colour, linestyle="--", linewidth=1.5)
    axes[2].set_title("Errors as z-scores (robust spread)\nwith the Watch and Spike limits")
    axes[2].set_xlabel("z = (log actual - log predicted) / (1.4826 x MAD), cut at ±8")
    return save(figure, "fig09_price_model")


def plot_trap_models(scores: pd.DataFrame, details: dict):
    figure, axes = plt.subplots(1, 3, figsize=(16, 4.8))
    colours = {"Logistic regression": "#2563eb", "Decision tree (depth 4)": "#d97706",
               "Random forest (300 trees)": "#1f6f5c"}
    for label, colour in colours.items():
        false_alarm, found, _ = roc_curve(details["target"], details["probabilities"][label])
        axes[0].plot(false_alarm, found, color=colour, linewidth=1.8,
                     label=f"{label} (AUC {scores.loc[label, 'roc_auc']:.2f})")
    axes[0].plot([0, 1], [0, 1], color="#9ca3af", linestyle="--", label="guessing (AUC 0.50)")
    axes[0].set_title("ROC curves, 5-fold cross-validation")
    axes[0].set_xlabel("Share of normal packs wrongly flagged")
    axes[0].set_ylabel("Share of traps found")
    axes[0].legend(fontsize=8, loc="lower right")

    labels = ["no trap", "trap"]
    sns.heatmap(details["confusion"], annot=True, fmt="d", cmap="Greens", cbar=False,
                xticklabels=labels, yticklabels=labels, ax=axes[1])
    axes[1].set_title(f"{details['best']}: what it said vs the truth")
    axes[1].set_xlabel("Model said")
    axes[1].set_ylabel("Truth")

    importance = details["importance"].head(9)[::-1]
    axes[2].barh([TRAP_INPUT_LABELS.get(name, name) for name in importance.index],
                 importance.values, color="#1f6f5c")
    axes[2].set_title("What the random forest looks at most")
    axes[2].set_xlabel("Importance (share of all splits' gain)")
    return save(figure, "fig10_pack_trap_classifier")


# ---------------------------------------------------------------- run everything

def run_all(data: pd.DataFrame | None = None) -> dict:
    setup_charts()
    data = online_data.load_clean() if data is None else data
    wfp = load_wfp()
    results = {"data": data, "wfp": wfp}

    results["staples"] = staple_comparison(data, wfp)
    results["staples"].to_csv(config.ONLINE_STAPLES_FILE)
    results["matched"] = matched_products(data)
    results["pairs"] = store_pair_differences(results["matched"])
    results["cheapest"] = cheapest_store_counts(results["matched"])
    results["savings"] = pack_size_savings(data)
    results["correlations"] = numeric_correlations(data)
    results["models"], results["details"] = evaluate_models(data)
    results["cv"], out_of_fold = cross_validate(data)
    results["checked"] = price_check(data, out_of_fold)
    results["checked"][["product_key", "store", "name", "price", "fair_price",
                        "price_vs_fair_percent", "z", "level"]].to_csv(
        config.ONLINE_PRICE_CHECK_FILE, index=False)
    results["traps"] = pack_trap_table(data, results["savings"])
    results["trap_models"], results["trap_details"] = evaluate_trap_models(results["traps"])

    plot_category_heatmap(data)
    plot_price_distribution(data)
    plot_price_by_category(data)
    plot_staples_vs_market(results["staples"])
    plot_wfp_trends(wfp, results["staples"])
    plot_store_comparison(results["cheapest"], results["pairs"])
    plot_pack_sizes(results["savings"])
    plot_correlations(results["correlations"])
    plot_model_results(results["models"], results["details"])
    plot_trap_models(results["trap_models"], results["trap_details"])
    plt.close("all")
    return results


def main() -> int:
    try:
        data = online_data.load_clean()
    except FileNotFoundError:
        print("Run 'python online_data.py' first to make the clean data.")
        return 1
    results = run_all(data)
    pd.set_option("display.width", 200)
    print(results["staples"][["online_median", "wfp_price", "online_vs_market_percent",
                              "cheapest_store"]])
    print(results["cheapest"])
    print(results["models"])
    print(results["cv"])
    print(results["trap_models"])
    print(f"Charts saved to {config.FIGURES_FOLDER}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
