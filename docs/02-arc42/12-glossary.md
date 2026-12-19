# 12. Glossary

Domain words and acronyms used in the code and in these docs.

| Term | Definition |
|------|------------|
| ADR | Architecture Decision Record: a short document for one technical decision. See [`docs/04-adr/`](../04-adr/README.md) |
| Alert level | Normal, Watch or Spike for one price, from the two alert rules |
| arc42 | A 12-section template for describing a software architecture (https://arc42.org) |
| Atta | Wheat flour (product ID `ATTA`) |
| Basket | The Shopper's weekly shopping list: products with quantities, plus a weekly budget. Saved in `basket.json` |
| Bazar | A local market in Bangladesh |
| BazarWatch BD | The name shown in the window title, header and reports. Same app as Shasroi Bazar |
| BDT / Tk | Bangladeshi Taka, the currency of every price |
| Best single market | The market where the whole basket costs least, among markets that sell every item |
| Budget status | Within budget (≤ 90 %), Close to budget (≤ 100 %), Over budget (> 100 %) or No budget |
| C4 model | Architecture diagrams at four zoom levels: context, container, component, code (https://c4model.com) |
| CC BY-IGO | Creative Commons Attribution licence for intergovernmental organisations; the WFP data licence |
| Cheapest market | The market with the lowest average price of a product in the recent window |
| Dataset price | A WFP price from `dataset_prices.csv`, ID `D0001`…, source `dataset`; read-only |
| HDX | Humanitarian Data Exchange, the site that hosts the WFP file |
| MADR | Markdown Architectural Decision Records, the ADR format used here |
| Masoor dal | Red lentils (product ID `DAL`) |
| Mine / own price | A price the Shopper added, ID `M0001`…, source `mine`; can be edited and deleted |
| Normal | No alert rule hits |
| Perishable product | A product whose price changes a lot (onion, potato, green chilli); uses looser limits, z ≥ 2.5 and +25 % |
| Recent window | The 365 days before the newest price in the data (`RECENT_DAYS`) |
| Reference price | An official price per unit, typed in by the Shopper; the base of the percent rule |
| RTM | Requirements Traceability Matrix. See [`docs/05-rtm/`](../05-rtm/README.md) |
| Sadar | The main town of a district; the four markets are district towns around Dhaka (inferred) |
| Spike | Both alert rules hit |
| Split plan | Buying each basket item at its own cheapest market; its total is compared with the budget |
| TCB | Trading Corporation of Bangladesh, which publishes official market prices; named in the reference-price dialog |
| Watch | Exactly one alert rule hits |
| WFP | World Food Programme (United Nations), the source of the dataset prices |
| z-score | `(price - mean of older prices) / sample standard deviation`; how unusual a price is compared with its history |

**Evidence:** `Shasroi_Bazar/config.py`, `Shasroi_Bazar/models.py`, `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/data/products.json`, `README.md`
