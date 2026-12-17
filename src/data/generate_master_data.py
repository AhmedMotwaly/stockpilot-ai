"""Day 6 build: synthetic data generator v1, master data.

What it does:
    1. Builds four master files with a fixed random seed:
       branches, suppliers, supplier_warehouse_lead_times and products.
    2. Checks every rule from DATA_DICTIONARY.md before saving.
       If one rule fails, it stops and names the rows that broke it.
    3. Saves the files as CSV in data/generated/ (ignored by Git).

Same seed, same files: running it today or next month gives the same rows
(DATA_DICTIONARY.md, consistency rule 7).

How to run (from the project folder, with .venv active):
    python src\\data\\generate_master_data.py
    python src\\data\\generate_master_data.py 10000

The optional number is the SKU count (default 5,000, no upper limit; D-036).
All data is simulated. No real company, person or address.
"""

import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# 1. Settings
# ---------------------------------------------------------------------------

SEED = 42
NUM_SKUS = 5000
OUTPUT_DIR = Path("data/generated")

# The 12 months of daily sales that later generators will build.
# No product may launch after the last day.
DATA_START_DATE = date(2025, 12, 1)
DATA_END_DATE = date(2026, 11, 30)

# Share of SKUs with status discontinued, and share launched inside the year.
DISCONTINUED_SHARE = 0.04
NEW_ITEM_SHARE = 0.15

# ---------------------------------------------------------------------------
# 2. Reference lists (from DATA_DICTIONARY.md, D-036)
# ---------------------------------------------------------------------------

# 16 categories and 110 subcategories. Each product type has one place only.
CATEGORIES = {
    "Grocery": [
        "Snacks & Chips", "Beverages", "Canned & Packaged Goods",
        "Cereal & Breakfast", "Condiments & Sauces", "Coffee, Tea & Cocoa",
        "Pasta, Rice & Grains", "International Foods", "Baby Food & Formula",
    ],
    "Health & Personal Care": [
        "Over-the-Counter Medicines", "Vitamins & Supplements", "First Aid",
        "Personal Care", "Oral Care", "Eye Care & Reading Glasses",
        "Hearing Aids", "Feminine Care", "Mobility & Home Health",
    ],
    "Apparel": [
        "Men's Clothing", "Women's Clothing", "Kids' & Baby Clothing",
        "Shoes & Footwear", "Accessories", "Activewear",
        "Sleepwear & Underwear", "Uniforms & Workwear", "Seasonal Clothing",
    ],
    "Electronics": [
        "TVs & Home Theater", "Computers & Laptops", "Tablets",
        "Cell Phones & Accessories", "Audio", "Gaming Consoles & Games",
        "Smart Home Devices", "Cameras & Drones", "Wearables",
        "Batteries & Chargers",
    ],
    "Home & Furniture": [
        "Furniture", "Kitchen & Dining", "Cookware & Bakeware",
        "Small Kitchen Appliances", "Bedding & Mattresses", "Bath & Towels",
        "Home Decor", "Storage & Organization", "Cleaning Supplies",
        "Laundry Supplies", "Air Care & Vacuums",
    ],
    "Hardware & Tools": [
        "Hand Tools", "Power Tools", "Paint & Supplies",
        "Electrical & Lighting", "Plumbing", "Hardware & Fasteners",
        "Automotive Tools", "Home Improvement",
    ],
    "Automotive": [
        "Tires & Wheels", "Motor Oil & Fluids", "Car Batteries",
        "Auto Parts & Accessories", "Car Electronics", "Car Care & Cleaning",
        "Interior Accessories",
    ],
    "Outdoor & Sports": [
        "Sports Equipment", "Fitness Equipment", "Camping & Hiking",
        "Fishing & Hunting", "Bikes & Scooters", "Pool & Water Sports",
        "Team Sports Gear", "Outdoor Games",
    ],
    "Garden & Patio": [
        "Plants & Seeds", "Garden Tools", "Patio Furniture",
        "Grills & Outdoor Cooking", "Outdoor Power Equipment",
        "Soil & Fertilizer", "Insect & Pest Control",
    ],
    "Baby & Kids": [
        "Baby Gear", "Toys", "Kids' Furniture", "Diapers & Wipes",
        "Baby Feeding & Nursery",
    ],
    "Office & School Supplies": [
        "Paper & Notebooks", "Pens & Writing Supplies", "Printers & Ink",
        "Office Furniture", "Backpacks & Lunchboxes", "Arts & Crafts Supplies",
    ],
    "Books, Media & Stationery": [
        "Books", "Magazines & Newspapers", "DVDs & Blu-rays", "Music & Vinyl",
        "Greeting Cards & Gift Wrap",
    ],
    "Pet Supplies": [
        "Dog Food & Treats", "Cat Food & Litter", "Pet Toys & Beds",
        "Aquarium Supplies", "Pet Health & Grooming",
    ],
    "Seasonal & Holiday": [
        "Christmas Decorations", "Halloween", "Easter & Spring",
        "Summer & BBQ Season", "Back-to-School", "Party & Celebration",
    ],
    "Jewelry & Watches": ["Fine Jewelry", "Fashion Jewelry", "Watches"],
    "Travel & Luggage": ["Luggage & Suitcases", "Travel Accessories"],
}

# Per category: unit cost range in EUR per sellable unit, gross margin range
# (profit as a share of the selling price), and the supplier carton sizes that
# make sense (a TV does not come 48 to a carton). Margins are assumptions for
# simulated data, not market figures (Q-12, D-036).
CATEGORY_RULES = {
    "Grocery":                   {"cost": (0.30, 8.00),   "margin": (0.15, 0.30), "packs": [6, 12, 24, 48]},
    "Health & Personal Care":    {"cost": (0.80, 40.00),  "margin": (0.25, 0.45), "packs": [6, 12, 24]},
    "Apparel":                   {"cost": (3.00, 45.00),  "margin": (0.45, 0.65), "packs": [1, 4, 6, 12]},
    "Electronics":               {"cost": (4.00, 600.00), "margin": (0.10, 0.30), "packs": [1, 2, 4, 10]},
    "Home & Furniture":          {"cost": (1.50, 400.00), "margin": (0.30, 0.50), "packs": [1, 2, 6, 12]},
    "Hardware & Tools":          {"cost": (0.50, 150.00), "margin": (0.30, 0.45), "packs": [1, 6, 12, 24]},
    "Automotive":                {"cost": (2.00, 120.00), "margin": (0.25, 0.40), "packs": [1, 4, 6, 12]},
    "Outdoor & Sports":          {"cost": (2.00, 250.00), "margin": (0.30, 0.45), "packs": [1, 2, 4, 6]},
    "Garden & Patio":            {"cost": (1.00, 300.00), "margin": (0.30, 0.50), "packs": [1, 4, 6, 12]},
    "Baby & Kids":               {"cost": (2.00, 150.00), "margin": (0.25, 0.45), "packs": [1, 4, 6, 12]},
    "Office & School Supplies":  {"cost": (0.40, 120.00), "margin": (0.30, 0.50), "packs": [6, 12, 24, 48]},
    "Books, Media & Stationery": {"cost": (1.00, 25.00),  "margin": (0.20, 0.35), "packs": [6, 12, 24]},
    "Pet Supplies":              {"cost": (0.80, 40.00),  "margin": (0.25, 0.40), "packs": [4, 6, 12, 24]},
    "Seasonal & Holiday":        {"cost": (0.50, 60.00),  "margin": (0.40, 0.60), "packs": [6, 12, 24]},
    "Jewelry & Watches":         {"cost": (5.00, 300.00), "margin": (0.45, 0.70), "packs": [1, 2, 6]},
    "Travel & Luggage":          {"cost": (4.00, 150.00), "margin": (0.40, 0.60), "packs": [1, 2, 4]},
}

# 10 stores in two regions, each served by the warehouse of its region.
# Fictional city names.
STORES = [
    ("BR01", "Harbour Store",     "Northport",   "North"),
    ("BR02", "Market Square",     "Ashford",     "North"),
    ("BR03", "Riverside Store",   "Northport",   "North"),
    ("BR04", "Hillcrest Store",   "Brookvale",   "North"),
    ("BR05", "Lakeside Store",    "Elmstead",    "North"),
    ("BR06", "Central Mall",      "Southmere",   "South"),
    ("BR07", "Old Town Store",    "Redcliff",    "South"),
    ("BR08", "Station Store",     "Southmere",   "South"),
    ("BR09", "Parkway Store",     "Stonebridge", "South"),
    ("BR10", "Coastline Store",   "Saltmarsh",   "South"),
]
WAREHOUSES = [
    ("WH01", "North Regional Warehouse", "Northport", "North"),
    ("WH02", "South Regional Warehouse", "Southmere", "South"),
]

# 10 fictional suppliers: (name, type, country, city, currency, incoterm, contact).
SUPPLIERS = [
    ("Brightway Home Goods",   "local",  "Germany",     "Hamburg",   "EUR", "DAP", "Lena Hoffmann"),
    ("Kestrel Trading",        "local",  "Germany",     "Cologne",   "EUR", "DDP", "Jonas Weber"),
    ("Northline Housewares",   "import", "Poland",      "Gdansk",    "EUR", "FCA", "Anna Nowak"),
    ("Silverleaf Supplies",    "local",  "Netherlands", "Utrecht",   "EUR", "DAP", "Sanne de Vries"),
    ("Orient Bridge Imports",  "import", "China",       "Ningbo",    "USD", "FOB", "Wei Chen"),
    ("Meridian Electronics",   "import", "Taiwan",      "Taichung",  "USD", "FOB", "Lin Yu"),
    ("Alpine Outdoor Co",      "import", "Austria",     "Graz",      "EUR", "FCA", "Paul Gruber"),
    ("Sunvale Garden Supply",  "local",  "Belgium",     "Ghent",     "EUR", "DAP", "Emma Peeters"),
    ("Anatolia Textiles",      "import", "Turkey",      "Bursa",     "USD", "CIF", "Mehmet Kaya"),
    ("Coastal Pet and Baby",   "import", "Spain",       "Valencia",  "EUR", "CIF", "Lucia Garcia"),
]

# ---------------------------------------------------------------------------
# 3. Builders: one function per file
# ---------------------------------------------------------------------------


def build_branches(rng):
    """Stores and warehouses. Stores get a random size_factor; warehouses 0."""
    warehouse_of_region = {region: wid for wid, _, _, region in WAREHOUSES}
    rows = []
    for branch_id, name, city, region in STORES:
        rows.append({
            "branch_id": branch_id,
            "branch_name": name,
            "branch_type": "store",
            "city": city,
            "region": region,
            "supplying_branch_id": warehouse_of_region[region],
            "size_factor": round(float(rng.uniform(0.6, 1.8)), 2),
        })
    for branch_id, name, city, region in WAREHOUSES:
        rows.append({
            "branch_id": branch_id,
            "branch_name": name,
            "branch_type": "warehouse",
            "city": city,
            "region": region,
            "supplying_branch_id": "",
            "size_factor": 0.0,
        })
    return pd.DataFrame(rows)


def build_suppliers(rng):
    """Fictional suppliers with fictional contact details (example.com only)."""
    rows = []
    for number, (name, s_type, country, city, currency, incoterm, contact) in enumerate(SUPPLIERS, start=1):
        supplier_id = f"SUP{number:02d}"
        # Some local suppliers have no minimum order value (0). Import suppliers always have one.
        if s_type == "local" and rng.random() < 0.5:
            min_order_value = 0.0
        else:
            min_order_value = float(rng.choice([250, 500, 1000, 1500, 2500]))
        rows.append({
            "supplier_id": supplier_id,
            "supplier_name": name,
            "supplier_type": s_type,
            "country": country,
            "address": f"{city}, {country}",
            "contact_name": contact,
            "contact_email": f"sales@{supplier_id.lower()}.example.com",
            "phone": f"+00 000 000 0{100 + number}",
            "currency": currency,
            "incoterm": incoterm,
            "payment_terms_days": int(rng.choice([0, 15, 30, 45, 60, 90])),
            "min_order_value": min_order_value,
            "status": "active",
        })
    return pd.DataFrame(rows)


def build_lead_times(rng, suppliers):
    """Promised lead time per supplier and warehouse.

    One warehouse is nearer the supplier (or its port or airport); the other
    takes 0 to 4 days longer. Which one is nearer is random per supplier.
    """
    warehouse_ids = [wid for wid, _, _, _ in WAREHOUSES]
    rows = []
    for supplier in suppliers.itertuples():
        if supplier.supplier_type == "local":
            base_days = int(rng.integers(2, 6))     # 2 to 5 days
        else:
            base_days = int(rng.integers(7, 31))    # 7 to 30 days
        nearer = rng.choice(warehouse_ids)
        for warehouse_id in warehouse_ids:
            extra = 0 if warehouse_id == nearer else int(rng.integers(0, 5))
            rows.append({
                "supplier_id": supplier.supplier_id,
                "warehouse_id": warehouse_id,
                "promised_lead_time_days": base_days + extra,
            })
    return pd.DataFrame(rows)


def build_products(rng, suppliers, num_skus):
    """One row per SKU, spread evenly over the 110 subcategories."""
    # Every (category, subcategory) pair, repeated until there are num_skus,
    # then shuffled. This gives each subcategory about the same number of SKUs.
    pairs = [(cat, sub) for cat, subs in CATEGORIES.items() for sub in subs]
    order = rng.permutation(np.resize(np.arange(len(pairs)), num_skus))

    # Each category is bought from two suppliers.
    supplier_ids = list(suppliers["supplier_id"])
    category_suppliers = {
        cat: [supplier_ids[k % len(supplier_ids)], supplier_ids[(k + 3) % len(supplier_ids)]]
        for k, cat in enumerate(CATEGORIES)
    }

    days_before_start = (DATA_START_DATE - date(2020, 1, 1)).days
    days_in_period = (DATA_END_DATE - DATA_START_DATE).days

    rows = []
    for number, pair_index in enumerate(order, start=1):
        category, subcategory = pairs[pair_index]
        rules = CATEGORY_RULES[category]

        # Cost: spread evenly on a log scale, so cheap items are as common as dear ones.
        low, high = rules["cost"]
        unit_cost = round(float(np.exp(rng.uniform(np.log(low), np.log(high)))), 2)
        # Price from a gross margin drawn from the category range:
        # price = cost / (1 - margin). Example: cost 10.00, margin 20% -> 12.50.
        # Then set to end in .x9: keep the first decimal and add 0.09
        # (12.50 -> 12.59, 0.375 -> 0.39). Ending in .x9 instead of .99 keeps
        # cheap items near their margin: cost 0.30 at 20% gives 0.39, not 0.99.
        low_margin, high_margin = rules["margin"]
        margin = rng.uniform(low_margin, high_margin)
        exact_price = unit_cost / (1 - margin)
        unit_price = round(float(np.floor(round(exact_price * 10, 6)) / 10 + 0.09), 2)

        # Launch date: most items are older than the data period; some launch inside it.
        if rng.random() < NEW_ITEM_SHARE:
            launch = DATA_START_DATE + timedelta(days=int(rng.integers(0, days_in_period + 1)))
        else:
            launch = DATA_START_DATE - timedelta(days=int(rng.integers(1, days_before_start + 1)))

        rows.append({
            "sku_id": f"SKU{number:05d}",
            "product_name": f"{subcategory} item {number:05d}",
            "category": category,
            "subcategory": subcategory,
            "supplier_id": str(rng.choice(category_suppliers[category])),
            "unit_cost": unit_cost,
            "unit_price": unit_price,
            "pack_size": int(rng.choice(rules["packs"])),
            "status": "discontinued" if rng.random() < DISCONTINUED_SHARE else "active",
            "launch_date": launch.isoformat(),
        })
    return pd.DataFrame(rows)


def generate_all(num_skus=NUM_SKUS, seed=SEED):
    """Build all four tables. Same seed and num_skus give the same tables."""
    rng = np.random.default_rng(seed)
    branches = build_branches(rng)
    suppliers = build_suppliers(rng)
    lead_times = build_lead_times(rng, suppliers)
    products = build_products(rng, suppliers, num_skus)
    return {
        "branches": branches,
        "suppliers": suppliers,
        "supplier_warehouse_lead_times": lead_times,
        "products": products,
    }

# ---------------------------------------------------------------------------
# 4. Validation: every rule from DATA_DICTIONARY.md
# ---------------------------------------------------------------------------


def validate(tables):
    """Check the rules. Raise ValueError listing every broken rule, or return None."""
    branches = tables["branches"]
    suppliers = tables["suppliers"]
    lead_times = tables["supplier_warehouse_lead_times"]
    products = tables["products"]
    problems = []

    def check(rule, bad_rows, id_column):
        """Record a broken rule with up to five example IDs."""
        if len(bad_rows) > 0:
            examples = ", ".join(bad_rows[id_column].astype(str).head(5))
            problems.append(f"{rule}: {len(bad_rows)} rows, for example {examples}")

    # branches
    check("branch_id not unique", branches[branches["branch_id"].duplicated()], "branch_id")
    stores = branches[branches["branch_type"] == "store"]
    warehouses = branches[branches["branch_type"] == "warehouse"]
    check("store size_factor not above 0", stores[stores["size_factor"] <= 0], "branch_id")
    check("warehouse size_factor not 0", warehouses[warehouses["size_factor"] != 0], "branch_id")
    region_of = dict(zip(warehouses["branch_id"], warehouses["region"]))
    wrong_supply = stores[stores["supplying_branch_id"].map(region_of) != stores["region"]]
    check("store not supplied by a warehouse of its region", wrong_supply, "branch_id")
    no_warehouse = set(branches["region"]) - set(warehouses["region"])
    if no_warehouse:
        problems.append(f"region without a warehouse: {sorted(no_warehouse)}")

    # suppliers
    check("supplier_id not unique", suppliers[suppliers["supplier_id"].duplicated()], "supplier_id")
    check("email not on example.com",
          suppliers[~suppliers["contact_email"].str.endswith(".example.com")], "supplier_id")
    check("min_order_value below 0", suppliers[suppliers["min_order_value"] < 0], "supplier_id")
    check("payment_terms_days below 0", suppliers[suppliers["payment_terms_days"] < 0], "supplier_id")

    # supplier_warehouse_lead_times
    check("lead time not above 0",
          lead_times[lead_times["promised_lead_time_days"] <= 0], "supplier_id")
    check("lead time supplier missing from suppliers",
          lead_times[~lead_times["supplier_id"].isin(suppliers["supplier_id"])], "supplier_id")
    check("lead time warehouse is not a warehouse",
          lead_times[~lead_times["warehouse_id"].isin(warehouses["branch_id"])], "supplier_id")

    # products
    check("sku_id not unique", products[products["sku_id"].duplicated()], "sku_id")
    check("sku_id not SKU + 5 digits",
          products[~products["sku_id"].str.fullmatch(r"SKU\d{5}")], "sku_id")
    check("product_name empty", products[products["product_name"].str.strip() == ""], "sku_id")
    check("orphan supplier_id (not in suppliers)",
          products[~products["supplier_id"].isin(suppliers["supplier_id"])], "sku_id")
    valid_pairs = {(cat, sub) for cat, subs in CATEGORIES.items() for sub in subs}
    pair_ok = [(c, s) in valid_pairs for c, s in zip(products["category"], products["subcategory"])]
    check("subcategory not under its category", products[[not ok for ok in pair_ok]], "sku_id")
    check("unit_cost not above 0", products[products["unit_cost"] <= 0], "sku_id")
    check("unit_price below unit_cost", products[products["unit_price"] < products["unit_cost"]], "sku_id")
    check("pack_size below 1", products[products["pack_size"] < 1], "sku_id")
    check("status not active or discontinued",
          products[~products["status"].isin(["active", "discontinued"])], "sku_id")
    check("launch_date after the data end date",
          products[products["launch_date"] > DATA_END_DATE.isoformat()], "sku_id")

    if problems:
        raise ValueError("Data rules broken:\n- " + "\n- ".join(problems))

# ---------------------------------------------------------------------------
# 5. Save and run
# ---------------------------------------------------------------------------


def save(tables, folder=OUTPUT_DIR):
    """Write each table to folder/<name>.csv."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for name, table in tables.items():
        table.to_csv(folder / f"{name}.csv", index=False)


def main():
    num_skus = int(sys.argv[1]) if len(sys.argv) > 1 else NUM_SKUS
    tables = generate_all(num_skus=num_skus)
    validate(tables)
    save(tables)

    products = tables["products"]
    print(f"Seed {SEED}. Files written to {OUTPUT_DIR}/ (simulated data).")
    for name, table in tables.items():
        print(f"  {name}.csv: {len(table)} rows")
    print(f"Categories: {products['category'].nunique()}, "
          f"subcategories: {products['subcategory'].nunique()}")
    per_sub = products.groupby("subcategory").size()
    print(f"SKUs per subcategory: {per_sub.min()} to {per_sub.max()}")
    print("All data rules passed.")


if __name__ == "__main__":
    main()
