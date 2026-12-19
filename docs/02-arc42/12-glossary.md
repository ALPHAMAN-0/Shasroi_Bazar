# 12. Glossary

Domain words and acronyms used in the code and in these docs. Final-term terms are marked
"(final term)". Updated on 2026-12-19.

| Term | Definition |
|------|------------|
| ADR | Architecture Decision Record: a short document for one technical decision. See [`docs/04-adr/`](../04-adr/README.md) |
| Adjusted Rand index (ARI) | (final term) A score from 0 to 1 that compares two groupings of the same items, here the k-means groups and the keyword categories. 0 means chance; the notebook reports 0.01 |
| Alert level | Normal, Watch or Spike for one price, from the two alert rules (mid-term) or the robust z-score rule (online) |
| Arogga | (final term) One of the four online shops. Mostly medicine and personal care; it is the pharmacy in the data |
| arc42 | A 12-section template for describing a software architecture (https://arc42.org) |
| Atta | Wheat flour (product ID `ATTA`) |
| Basket | The Shopper's weekly shopping list: products with quantities, plus a weekly budget. Saved in `basket.json` |
| Bazar | A local market in Bangladesh |
| BazarWatch BD | The name shown in the window title, header and reports. Same app as Shasroi Bazar |
| BD_Products_CSV | (final term) The repository that holds the four raw online shop CSV files |
| BDT / Tk | Bangladeshi Taka, the currency of every price |
| Best single market | The market where the whole basket costs least, among markets that sell every item |
| Bigger-pack trap | (final term) A product where the biggest pack costs more per kg, litre or piece than the smallest pack. The label of the classifier in §7.3 of the notebook |
| Budget status | Within budget (≤ 90 %), Close to budget (≤ 100 %), Over budget (> 100 %) or No budget |
| C4 model | Architecture diagrams at four zoom levels: context, container, component, code (https://c4model.com) |
| CC BY-IGO | Creative Commons Attribution licence for intergovernmental organisations; the WFP data licence |
| Chaldal, Shwapno, Prince Bazar | (final term) The other three online shops in the data |
| Cheapest market | The market with the lowest average price of a product in the recent window |
| Clean table | (final term) `data/online/products_clean.csv`: one row per online product, after cleaning, with the flags |
| Cross-validation | (final term) Testing a model on several splits of the data, and averaging the scores. Here 5 folds |
| Dataset price | A WFP price from `dataset_prices.csv`, ID `D0001`…, source `dataset`; read-only |
| Fair price | (final term) The price the model expects for a product, from its name, size, shop and category. An estimate, not a legal or official price |
| GroupKFold | (final term) Cross-validation where all rows of one group (here one product name) are in the same fold |
| GroupShuffleSplit | (final term) A random split, with the same group rule, that holds out 20 % of the product names |
| HDX | Humanitarian Data Exchange, the site that hosts the WFP file |
| k-means | (final term) A clustering method that splits items into k groups by distance. Unsupervised: it has no answer to learn |
| k-nearest neighbours (k-NN) | (final term) A model that predicts from the k most similar rows. Here k = 5: similarity uses 3 to 5 letter pieces of the name and the unit, and it predicts the log price per unit |
| Log price | (final term) The natural logarithm of a price. Models use it because prices are right-skewed |
| Masoor dal | Red lentils (product ID `DAL`) |
| MADR | Markdown Architectural Decision Records, the ADR format used here |
| MAD | (final term) Median absolute deviation: the median distance from the median. The robust spread used in the z-scores |
| Mine / own price | A price the Shopper added, ID `M0001`…, source `mine`; can be edited and deleted |
| MRP | (final term) Maximum retail price printed on a package. Half of the products shared by two shops cost the same everywhere, which the notebook explains by MRP |
| Normal | No alert rule hits |
| Outlier flag | (final term) `is_outlier = True`: a price that is far from its category (or a staple pack with an odd price per kg). Kept in the table, left out of the model |
| Pack size | The quantity in a pack (for example 1 kg, 500 g, 1.5 L, 10 pieces). Read from the product name, or from the picture's file name for Chaldal |
| Perishable product | A product whose price changes a lot (onion, potato, green chilli); uses looser limits, z ≥ 2.5 and +25 % |
| Prince Bazar | See Chaldal |
| Purity | (final term) For each k-means group, the share of its most common keyword category; the average over the groups, weighted by group size. Higher means the groups match the categories better |
| R² (R-squared) | (final term) The share of the variation in log price that the model explains. 1 is perfect; 0 is no better than the average |
| Random forest | (final term) Many decision trees, each trained on a random part of the data, whose answers are averaged (regression) or voted (classification) |
| Recent window | The 365 days before the newest price in the data (`RECENT_DAYS`) |
| Reference price | An official price per unit, typed in by the Shopper; the base of the percent rule |
| Ridge regression | (final term) A linear regression with a penalty on large weights. Used on log price with word and letter features |
| ROC-AUC | (final term) The chance that a random trap is ranked above a random normal pack. 0.5 is guessing, 1 is perfect. The score used to compare the trap classifiers |
| RTM | Requirements Traceability Matrix. See [`docs/05-rtm/`](../05-rtm/README.md) |
| Sadar | The main town of a district; the four markets are district towns around Dhaka (inferred) |
| Shwapno | See Chaldal |
| Silhouette score | (final term) A score from -1 to 1 for how well items fit their own group. The notebook reports 0.10 for the k-means groups |
| Spike | Mid-term: both alert rules hit. Online: the robust z-score against the fair price is at least 2.0 |
| Split plan | Buying each basket item at its own cheapest market; its total is compared with the budget |
| StratifiedGroupKFold | (final term) Cross-validation that keeps the share of traps about equal in each fold, and keeps each product name in one fold |
| TCB | Trading Corporation of Bangladesh, which publishes official market prices; named in the reference-price dialog |
| TF-IDF | (final term) Text to numbers: each word (or letter group) counts more when it is frequent in one name and rare in the others |
| Trap classifier | (final term) The classifier that predicts the bigger-pack trap. Compared with a baseline that always says "no trap" |
| Truncated SVD | (final term) A way to shrink many text features to a few numbers (100 here), used before the random forest and k-means |
| Watch | Mid-term: exactly one alert rule hits. Online: the robust z-score is at least 1.0 |
| WFP | World Food Programme (United Nations), the source of the dataset prices |
| z-score | Mid-term: `(price - mean of older prices) / sample standard deviation`; how unusual a price is compared with its history. Online: `(log price - log fair price) / robust spread`; how far a price is above the model's fair price |
| Staple | (final term) One of the ten products the app tracks (rice, atta, dal, oil, sugar, onion, potato, garlic, green chilli, egg). Matched in the online data by name and unit |

**Evidence:** `Shasroi_Bazar/config.py`, `Shasroi_Bazar/models.py`, `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/data/products.json`, `Shasroi_Bazar/online_data.py`, `Shasroi_Bazar/online_analysis.py`, `Shasroi_Bazar/online_manager.py`, `Shasroi_Bazar/final_term_analysis.ipynb`, `README.md`
