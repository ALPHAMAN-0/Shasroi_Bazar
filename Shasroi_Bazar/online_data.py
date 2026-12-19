"""Load and clean the online shop prices (final-term extension).

The data comes from the BD_Products_CSV repository: one products.csv per store
(Chaldal, Shwapno, Prince Bazar, Arogga), collected 10-12 Nov 2026, with the columns
name, price and image_path. This module turns the four raw files into one clean table:

1. read every store and add a store column
2. tidy the text (spaces, symbols, letter case)
3. handle missing and non-numeric values
4. drop exact duplicates
5. make inconsistent units the same (gm, g, gr -> g; Ltr, liter -> L, and so on)
6. flag price errors and outliers
7. add new columns: pack size, unit price, category, promotion, staple product

Run it on its own to write data/online/products_clean.csv:

    python online_data.py
"""

import re
import sys
import unicodedata

import numpy as np
import pandas as pd

import config

STORE_FILES = {
    "Chaldal": "chaldal.csv",
    "Shwapno": "shwapno.csv",
    "Prince Bazar": "prince_bazar.csv",
    "Arogga": "arogga.csv",
}

RAW_COLUMNS = ("name", "price", "image_path")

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
LOOSE_KG_PATTERN = re.compile(r"(?:^|[\s\-(/])(?:per\s+)?kg\b")
DOZEN_PATTERN = re.compile(r"\b(\d+)?\s*dozen\b")
HALI_PATTERN = re.compile(r"\b(\d+)?\s*hali\b")
# '(12-25 kg)' on a diaper is the baby's weight, not the pack size.
RANGE_PATTERN = re.compile(r"\d+(?:\.\d+)?\s*-\s*\d+(?:\.\d+)?\s*(?:kg|kgs)\b")
SLUG_ID_PATTERN = re.compile(r"-(?:[0-9a-f]{12,}|\d{4,})(?:-\d+)?$")

PROMO_PATTERN = re.compile(
    r"\bb\d\s*g\d\b|buy\s*\d|get\s*\d|\bfree\b|\bcombo\b|\boffer\b|\bbundle\b|\bpack of\b")
BANGLA_PATTERN = re.compile(r"[ঀ-৿]")

BASE_UNIT = {"kg": "kg", "g": "kg", "L": "L", "ml": "L", "pcs": "pcs"}
TO_BASE = {"kg": 1.0, "g": 0.001, "L": 1.0, "ml": 0.001, "pcs": 1.0}

# Categories, checked in this order: the first match wins. A name that matches nothing
# is "Medicine & health" at Arogga (an online pharmacy) and "Other" at the grocery shops.
CATEGORY_RULES = (
    ("Baby care", r"\bbaby\b|diaper|\bwipes?\b|feeding bottle|\bnipple|cerelac|lactogen|"
                  r"\bnan\b|similac|aptamil|\bformula\b|infant|pampers|huggies|teether"),
    ("Medicine & health",
     r"\btab(let)?s?\b|\bcap(sule)?s?\b|\bsyrup\b|suspension|injection|\binj\b|\bdrops?\b|"
     r"ointment|\bmg\b|\bmcg\b|\biu\b|vitamin|supplement|\bors\b|saline|thermometer|"
     r"glucometer|nebuli[sz]er|pressure monitor|bp machine|pregnancy|condom|bandage|"
     r"\bgauze\b|antiseptic|savlon|dettol liquid|hexisol|sanitizer|\bmask\b|"
     r"strip|lancet|test kit|inhaler|omega|collagen|protein powder|whey"),
    ("Personal care & beauty",
     r"shampoo|conditioner|\bsoap\b|body wash|face ?wash|cleanser|lotion|(?<!ice )\bcream\b|"
     r"serum|"
     r"sunscreen|sun block|toothpaste|tooth ?brush|mouthwash|mouth wash|deodorant|"
     r"body spray|perfume|fragrance|hair oil|hair color|hair colour|hair dye|hair gel|"
     r"lipstick|lip balm|mascara|kajal|eyeliner|foundation|makeup|make up|nail|"
     r"razor|shaving|shave|sanitary|napkin|\bpad\b|\bpads\b|petroleum jelly|vaseline|"
     r"talcum|face pack|scrub|toner|moisturi[sz]er|\bgel\b|cologne|roll on|comb|"
     r"coconut oil|olive oil.*(hair|skin)|massage|beauty|skin|hair|\bedt\b|\bedp\b|parfum|"
     r"tooth ?powder|colgate|pepsodent|sensodyne|closeup|miswak|lip care|antiperspirant|"
     r"gillette|blade|hand ?wash|glow|dental|\bdeo\b|\bsalon|cosmetic"),
    ("Household & cleaning",
     r"detergent|washing powder|\bwash\b|dish|cleaner|toilet|harpic|\bvim\b|tissue|"
     r"air freshener|freshener|aerosol|insect|mosquito|\bcoil\b|broom|bucket|garbage|"
     r"\bfoil\b|cling|zip ?lock|battery|batteries|\bbulb\b|\blight\b|bleach|phenyl|"
     r"lizol|glass cleaner|scrubber|sponge|mop|\bbag\b|\bbags\b|container|"
     r"lunch box|bottle|\bglass\b|\bmug\b|plate|spoon|\bbowl\b|kitchen|\bpan\b|"
     r"match|candle|lighter|hanger|bin\b|\bbrush\b|softener|stain|\btape\b|blender|kettle|"
     r"tawa|basket|chopstick|toothpick|cartridge|filter|pureit|liquid blue|ujala|surf|"
     r"\baer\b|towel|linen|refill|\bpot\b|fabric|electric|\biron\b|\bfan\b|cooker|"
     r"cookware|non ?stick|knife|cutter|\btray\b|\bjug\b|tiffin|flask|blanket|pillow|"
     r"cushion|curtain|\bmat\b|\brack\b|\bhook|\bclip|\bjar\b.*(plastic|glass)|"
     r"\bfry ?pan|\bkarai|\bdekchi|\bbucket|\bmug|\btub\b|\bstool|\bchair"),
    ("Stationery, toys & clothes",
     r"\bpen\b|pencil|khata|notebook|\bnote book|exercise book|eraser|sharpener|marker|"
     r"highlighter|\bglue\b|stapler|\bfile\b|\bbook\b|\btoy\b|\bball\b|crayon|scale|"
     r"t ?shirt|\bshirt|kurti|panjabi|punjabi|saree|sharee|three piece|\bpant|trouser|"
     r"frock|\bdress|\btops\b|leggings|socks|\bcap\b|labubu|science|\bbus\b|\bgame|"
     r"puzzle|\bdoll|\bcar\b|lego|\bkids? set"),
    ("Snacks, biscuits & sweets",
     r"biscuit|cookie|chips|crisp|cracker|chanachur|chanachoor|noodle|pasta|macaroni|"
     r"spaghetti|vermicelli|semai|shemai|chocolate|\bcandy\b|lollipop|\bcake\b|wafer|"
     r"ice ?cream|\bsweets?\b|popcorn|\bpuffs?\b|bhujia|kurkure|alooz|pringles|toast|"
     r"rusk|\bbun\b|bread|muffin|\bpie\b|jelly|pudding|custard|cereal|corn ?flakes|"
     r"chocos|muesli|\bgum\b|mint|\bnuts?\b|cashew|almond|peanut|dates|\bkhejur|"
     r"raisin|dry fruit|\bfrozen\b|paratha|puri|samosa|singara|nugget|sausage|meatball|"
     r"\bsnacks?\b|\bbar\b|chanachur|mixture|halwa|laddu|\bpitha|praline|pistachio|badam|"
     r"chupa|munch|choco|fries|spring roll|chapati|udon|ramen|kheer|olives|basil seed|"
     r"\bagar|roshogolla|rasgulla|\bmisti\b|\bsondesh|\bfirni|\bjelly"),
    ("Beverages",
     r"\btea\b|coffee|juice|drink|\bwater\b|\bcola\b|\bcoke\b|pepsi|sprite|7\s?up|fanta|"
     r"mountain dew|\bdew\b|\bsoda\b|horlicks|boost|complan|ovaltine|energy|lassi|"
     r"\bmojo\b|\bspeed\b|tang\b|\brooh afza|syrup drink|squash|cordial|nescafe|"
     r"\blemonade|malt|milk shake|milkshake"),
    ("Dairy", r"\bmilk\b|\bdahi\b|yogh?urt|\bcheese\b|butter\b|\bghee\b|\bcream\b|"
              r"\bpaneer\b|\bmattha\b|\bmisti doi|\bdoi\b|milk powder|dano|diploma|"
              r"marks\b|\bnido\b|anchor|\blaban\b|\bborhani"),
    ("Sauces, pickles & spreads",
     r"sauce|ketchup|pickle|achar|\bjam\b|honey|mayo|mayonnaise|spread|vinegar|"
     r"chutney|dressing|\bpaste\b|soy sauce|marmalade|\bdip\b|syrup"),
    ("Oil & ghee", r"\boil\b|\bghee\b|\bvanaspati|dalda"),
    ("Pulses", r"\bdal\b|\bdaal\b|lentil|masur|mosur|moshur|mushur|chickpea|\bchola\b|"
               r"\bboot\b|\bmoog\b|\bmung\b|mashkalai|kalai|khesari|anchor dal|\bbeans?\b|"
               r"\bpeas\b|\bmotor\b|\bmator"),
    ("Rice, flour & grains",
     r"\brice\b|\bchal\b|chinigura|miniket|minicate|nazirshail|najirshail|basmati|"
     r"kataribhog|katarivog|polao|\batta\b|\baata\b|\bmaida\b|\bmoida\b|\bflour\b|"
     r"\bsuji\b|\bsooji\b|semolina|\boats?\b|\bmuri\b|\bchira\b|\bchira|barley|"
     r"\bwheat\b|corn\b|\bkhichuri"),
    ("Sugar, salt & spices",
     r"\bsugar\b|\bchini\b|\bsalt\b|\blobon\b|masala|spice|turmeric|holud|chilli powder|"
     r"chili powder|morich gura|cumin|\bjeera|\bjira|coriander|dhonia|cinnamon|daruchini|"
     r"cardamom|elach|\belachi|clove|\blong\b|pepper|golmorich|bay leaf|tejpata|"
     r"mustard seed|kalojira|black seed|nutmeg|mace|saffron|\bjafran|star anise|"
     r"panch phoron|fennel|mouri|\bglucose\b|jaggery|\bgur\b|stevia|sweetener|radhuni|"
     r"\bshan\b|\bmix\b|nihari|haleem|tikka|kabab|baking powder|baking soda|vanilla|"
     r"essence|food colou?r|seasoning|\bgura\b"),
    ("Meat, fish & eggs",
     r"\begg(s)?\b|chicken|\bbeef\b|mutton|\bmeat\b|\bfish\b|prawn|shrimp|\bhilsa|"
     r"\bilish|\brui\b|\bruhi\b|pangas|tilapia|\bkoi\b|\bshing|\bmagur|\bboal|"
     r"\bpabda|\btuna\b|\bsardine|\bduck\b|\bquail|captured|\bbaila|\btengra|\bputi\b|"
     r"chingri|\bkatla|\bmrigel|\bkachki|\bloitta|\bpoa\b|\bcarp\b"),
    ("Vegetables & fruits",
     r"onion|piyaj|peyaj|potato|\balu\b|\baloo\b|garlic|roshun|rosun|ginger|\bada\b|"
     r"chilli|chili|morich|tomato|vegetable|\bsobji|\bfruit|apple|banana|\bkola\b|"
     r"orange|malta|mango|\bam\b|lemon|\blebu\b|lime|grape|pomegranate|anar|guava|"
     r"papaya|pineapple|watermelon|melon|cucumber|\bshosha|carrot|gajor|cabbage|"
     r"cauliflower|brinjal|begun|pumpkin|\blau\b|gourd|\bshak\b|spinach|\bpui\b|"
     r"okra|dherosh|\bbean\b|capsicum|mushroom|\bloose\b|coconut|\bdab\b|\bpear\b|"
     r"kiwi|dragon|strawberr|\bberry|kakrol|\bpotol|\bjhinga|\bkochu|\bmula\b|radish|"
     r"\bbeet|\bsalad|lettuce|\bpeper|\bpepe\b|\bpape\b|nashpati|angur|komola"),
)
CATEGORY_PATTERNS = tuple((name, re.compile(rule)) for name, rule in CATEGORY_RULES)
CATEGORIES = tuple(name for name, _ in CATEGORY_RULES) + ("Other",)
PHARMACY_STORE = "Arogga"
PHARMACY_DEFAULT = "Medicine & health"

# The ten products of the mid-term app. A name is a staple when it matches "include",
# does not match "exclude", and has the right kind of unit (kg, L or pieces). The exclude
# lists keep out snacks, sauces, soaps and pet food that only mention the word.
STAPLE_RULES = {
    "RICE": (r"\brice\b|\bchal\b|chinigura|miniket|minicate|nazirshail|najirshail|basmati|"
             r"kataribhog|katarivog|polao rice",
             r"bran|puffed|muri|flake|noodle|vermicelli|cracker|chips|cake|cream|milk|cerelac|"
             r"stick|vinegar|wine|paper|flour|powder|cereal|pudding|khichuri|mix|ready|"
             r"cooker|biryani masala|seasoning|wafer|crisp|snack|\bpop|cooked|instant|"
             r"bowl|starch|water|\btoner|mask|face|serum|essence|kheer|payesh|semai|soup|"
             r"\bcat\b|\bdog\b|kitten|puppy|\bpet\b|tuna|chicken|soap|polish|\bgel\b|roti|"
             r"chira|flattened|flated|kaun|\bpuff|smartheart|c\.food|sunscreen|spf|"
             # aromatic and speciality rice is left out, to compare with WFP's everyday rice
             r"chinigura|basmati|basmoti|bashmati|aromatic|kalijira|kataribhog|katarivog|"
             r"kataribogh|polao|\bblack\b|\bbrown\b|\bred\b|binne|low gi|payes|sugondhi|"
             r"shugondhi|banglamati|biryani|sella|kernel|jasmine|sushi|glutinous|\bthai\b"),
    "ATTA": (r"\batta\b|\baata\b|wheat flour",
             r"roti|rooti|ruti|paratha|noodle|biscuit|cookie|bread|cake|pitha|ready|frozen|mix|"
             r"maida"),
    "DAL": (r"(masur|mosur|moshur|mushur|lentil)",
            r"papor|papad|vaja|vaza|bhaja|soup|chanachur|snack|chips|noodle|powder|"
            r"\bmix\b|cracker|crisp|ready|instant|khichuri|bori|flour|beson|besan"),
    "OIL": (r"soya?bean oil|soyabin oil|soybin oil",
            r"hair|body|massage|baby|skin|spray|capsule|\bcap\b|lecithin|rice bran"),
    "SUGAR": (r"\bsugar\b|\bchini\b",
              r"kabab|daru|chinigura|free|icing|cube|candy|syrup|biscuit|cookie|gum|cake|"
              r"coated|stevia|sugarless|low sugar|no sugar|less sugar|control|sweetener|"
              r"substitute|scrub|wax|test|strip|monitor|lip|mint|lozenge|powdered|castor|"
              r"glaze|sprinkle|caramel|mishri|misri|rock|toast|chocolate|cappuccino|coffee|kebab|"
              r"added|brown|raw|molasses|\bgi\b|akher|hand made|organic"),
    "ONION": (r"\bonions?\b|piyaj|peyaj|pyaj",
              r"chip|crisp|cream|shampoo|\boil\b|powder|fried|paste|ring|seed|flavou?r|sauce|"
              r"soup|hair|extract|pickle|cracker|snack|dried|dehydrated|serum|mask|conditioner|"
              r"\bpuffs?\b|noodle|bhaji|pakora|masala|spring|leaves|green onion|piyaju|mix"),
    "POTATO": (r"\bpotato(es)?\b|\balu\b|\baloo\b",
               r"chip|crisp|cracker|puri|ring|fries|french|starch|stick|flavou?r|alooz|"
               r"pringles|noodle|samosa|singara|paratha|bhujia|kurkure|wedge|smiley|nugget|"
               r"bukhara|bokhara|sweet potato|mister potato|snack|vodka|masher|peeler|"
               r"\bpops?\b|tikki|chop|mash|bhaja|frozen|ready|sweet|cerelac|heinz|baby|stic|"
               r"face ?pack|spot|whiten|beef|chicken|pumpkin|pellet|pallet|\bfry\b"),
    "GARLIC": (r"\bgarlic\b|roshun|rosun|rasun",
               r"paste|powder|sauce|pickle|achar|\boil\b|chips|bread|capsule|\bcap\b|tablet|"
               r"\btab\b|mayo|salt|flavou?r|ginger|chilli|chili|cracker|crisp|snack|"
               r"seasoning|granule|flake|fried|dip|butter|noodle|pearl|softgel|extract|"
               r"black garlic|press|crusher|toast|biscuit|meat ?ball|franks|sausage|cheese|spread|"
               r"honey|fermented|chicken|beef|chanachur"),
    "CHILLI": (r"green chil|kacha morich|kancha morich|kancha marich|kacha marich|"
               r"green morich|chilli green|chili green",
               r"sauce|pickle|achar|powder|chips|flavou?r|paste|cracker|crisp|snack|dried|"
               r"flake|seasoning|noodle|tuna|fish"),
    "EGG": (r"\beggs?\b|\bdim\b",
            r"noodle|eggy|pasta|roll|biscuit|cake|shampoo|white|mayo|powder|plant|easter|"
            r"chocolate|toy|boiler|beater|tray|cooker|whisk|separator|conditioner|mask|"
            r"cream|serum|soap|kinder|surprise|chips|cracker|snack|bun|sandwich|curry|"
            r"masala|bhuna|ready|frozen|substitute|vermicelli|holder|tart|puff|paratha|"
            r"tofu|omelet|omelette|custard|pudding|nog|quail|duck|hasher"),
}
STAPLE_PATTERNS = {pid: (re.compile(inc), re.compile(exc))
                   for pid, (inc, exc) in STAPLE_RULES.items()}
STAPLE_UNITS = {"RICE": "kg", "ATTA": "kg", "DAL": "kg", "OIL": "L", "SUGAR": "kg",
                "ONION": "kg", "POTATO": "kg", "GARLIC": "kg", "CHILLI": "kg", "EGG": "pcs"}

CLEAN_COLUMNS = (
    "product_key", "store", "name", "price", "size_value", "size_unit", "quantity",
    "base_unit", "unit_price", "category", "staple_id", "is_promo", "has_bangla",
    "name_repeats", "is_outlier", "image_path",
)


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


def slug_text(image_path: str) -> str:
    """The picture's file name as words, without the store's ID at the end."""
    stem = str(image_path).rsplit("/", 1)[-1].rsplit(".", 1)[0].lower()
    stem = SLUG_ID_PATTERN.sub("", stem)
    stem = re.sub(r"(?<=\d)-(?=\d+-?(?:kg|g|gm|ml|l|ltr|litre|liter)\b)", ".", stem)
    return stem.replace("-", " ")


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


def parse_size(text: str) -> tuple:
    """Return (value, unit) of the pack size in a product name, or (nan, None).

    A weight or volume wins over a piece count: '10pcs 450g' is 450 g. '2 x 500 gm' is
    1000 g. A loose item sold 'per kg' is 1 kg, a dozen is 12 pieces and a hali 4.
    """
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
        return 4.0 * int(hali.group(1) or 1), "pcs"
    if LOOSE_KG_PATTERN.search(text):
        return 1.0, "kg"
    return np.nan, None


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


def robust_outliers(log_prices: pd.Series, limit: float) -> pd.Series:
    """True where a log price is far from the median, measured in MADs (robust z-score)."""
    median = log_prices.median()
    mad = (log_prices - median).abs().median()
    if mad == 0 or pd.isna(mad):
        return pd.Series(False, index=log_prices.index)
    robust_z = 0.6745 * (log_prices - median) / mad
    return robust_z.abs() > limit


def unlikely_unit_price(data: pd.DataFrame) -> pd.Series:
    """True for a staple pack whose price per kg is far from the median of that staple.

    'Far' is more than ONLINE_UNIT_RATIO times the median, or less than the median divided
    by it. Staples with fewer than MIN_HISTORY packs are not checked.
    """
    staples = data[data["staple_id"].notna()]
    median = staples.groupby("staple_id")["unit_price"].transform("median")
    count = staples.groupby("staple_id")["unit_price"].transform("size")
    ratio = staples["unit_price"] / median
    limit = config.ONLINE_UNIT_RATIO
    wrong = ((ratio > limit) | (ratio < 1 / limit)) & (count >= config.MIN_HISTORY)
    return wrong.reindex(data.index, fill_value=False).astype(bool)


def clean(raw: pd.DataFrame) -> tuple[pd.DataFrame, list]:
    """Clean the raw rows. Returns the clean table and a log of every step (step, rows, note)."""
    log = []
    data = raw.copy()
    log.append(("Raw rows from 4 stores", len(data), "Chaldal, Shwapno, Prince Bazar, Arogga"))

    # 1. Tidy text: same spaces and symbols everywhere, so equal names compare equal.
    for column in ("name", "price", "image_path"):
        data[column] = data[column].map(tidy_text)

    # 2. Missing values: a row needs a name and a price to be useful.
    blank = (data["name"] == "") | (data["price"] == "")
    log.append(("Rows with a missing name or price (dropped)", int(blank.sum()), ""))
    data = data[~blank]

    # 3. Prices must be numbers above zero.
    data["price"] = pd.to_numeric(data["price"].str.replace(",", ""), errors="coerce")
    bad_price = data["price"].isna() | (data["price"] <= 0)
    log.append(("Rows with a non-numeric or zero price (dropped)", int(bad_price.sum()), ""))
    data = data[~bad_price].copy()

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

    # 7. New columns.
    data["category"] = [find_category(n, s) for n, s in zip(data["name"], data["store"])]
    data["staple_id"] = [find_staple(n, u) for n, u in zip(data["name"], data["base_unit"])]
    data["is_promo"] = data["name"].str.lower().str.contains(PROMO_PATTERN)
    data["has_bangla"] = data["name"].str.contains(BANGLA_PATTERN)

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

    data = data.sort_values(["store", "category", "name"]).reset_index(drop=True)
    log.append(("Clean rows", len(data), ""))
    return data[list(CLEAN_COLUMNS)], log


def load_clean(path=config.ONLINE_CLEAN_FILE) -> pd.DataFrame:
    data = pd.read_csv(path, encoding="utf-8", dtype={"staple_id": "string"})
    data["staple_id"] = data["staple_id"].astype(object).where(data["staple_id"].notna(), None)
    return data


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


if __name__ == "__main__":
    sys.exit(main())
