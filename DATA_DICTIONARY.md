# Data dictionary

Every dataset in StockPilot AI. All data is synthetic, produced by the generator in `src/data/` with a fixed seed.
Formulas that use these fields: [BUSINESS_RULES.md](BUSINESS_RULES.md). Design: [PROJECT_ARCHITECTURE.md](PROJECT_ARCHITECTURE.md).

## 1. Company

10 stores (BR01 to BR10) in two regions, North and South, with one regional warehouse each (WH01 North, WH02 South; D-036), 5,000 SKUs by default (num_skus setting, no upper limit; D-036), 16 categories and 110 subcategories, about 10 suppliers,
12 months of daily sales. Each store receives transfers from the warehouse of its region. Warehouses receive supplier orders.
No e-commerce channel: physical stores only (D-036).

Types: text, int, decimal (dot as decimal separator), date (YYYY-MM-DD). PK primary key, FK foreign key.

## 2. Source files

Built in two stages: version 1 by Day 13 (products, branches, suppliers, supplier_warehouse_lead_times, sales_history, inventory_snapshots,
inventory_movements) and version 2 by Day 19 (purchase_orders, purchase_order_lines, goods_receipts,
supplier_lead_times, planning_parameters, warehouse_activity). Version 2 also adds, by D-037: supplier_invoices
(for the three-way match of order, receipt and invoice), product_suppliers (primary and backup supplier per SKU),
supplier_price_breaks (volume discounts), freight_cost and duty_cost on purchase_orders, and a cost and price history
(Q-13). Their fields are written here before Day 18.

### products.csv

One row per SKU. Master data.

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| sku_id | text | PK | SKU followed by 5 digits: SKU00001, SKU00002 and so on. Unique |
| product_name | text |  | Not empty |
| category | text |  | One of the 16 categories in the category list below |
| subcategory | text |  | One of the subcategories listed under its category below. Each SKU has exactly one subcategory |
| supplier_id | text | FK suppliers | Must exist in suppliers.csv |
| unit_cost | decimal |  | EUR per sellable unit, not per supplier pack. A sellable unit is what the customer buys under one barcode: one bulb, or one 6-pack of bulbs if the 6-pack is sold as one item. Above 0 |
| unit_price | decimal |  | Selling price in EUR per sellable unit, not per supplier pack. At least unit_cost. Generator: unit_cost / (1 - gross margin), with the margin drawn from a range per category, then set to end in .x9 (D-036) |
| pack_size | int |  | Number of sellable units in one supplier pack (carton). Order multiple only: it does not change unit_cost or unit_price. At least 1 |
| status | text |  | Item lifecycle status: active or discontinued. active: ordered and sold as normal. discontinued: no new purchase orders or transfers; stock on hand is still sold until it runs out; can return to active. Online publishing statuses are out of scope (stores only) |
| launch_date | date |  | YYYY-MM-DD, not after the data end date |

Example record:

```
SKU00042,Glass storage jar 1L,Home & Furniture,Storage & Organization,SUP03,2.40,4.99,12,active,2025-03-01
```

Derived fields (calculated by Python when needed, never stored in the file, D-035):

| Field | Formula | Example (SKU00042) |
|---|---|---|
| pack_cost | unit_cost x pack_size | 2.40 x 12 = 28.80 EUR |
| pack_price | unit_price x pack_size | 4.99 x 12 = 59.88 EUR |
| gross_margin | (unit_price - unit_cost) / unit_price, profit as a share of the selling price | (4.99 - 2.40) / 4.99 = 0.519 (51.9%) |
| markup | (unit_price - unit_cost) / unit_cost, profit as a share of the cost | (4.99 - 2.40) / 2.40 = 1.079 (107.9%) |

Category list (D-036). 16 categories, 110 subcategories. General merchandise only: fresh and chilled food,
prescription medicines, alcohol, tobacco and in-store services are out of scope, because the project does not model
expiry dates, batches or licensed sales. A product type appears under one subcategory only.

| Category | Subcategories | Count |
|---|---|---|
| Grocery | Snacks & Chips; Beverages; Canned & Packaged Goods; Cereal & Breakfast; Condiments & Sauces; Coffee, Tea & Cocoa; Pasta, Rice & Grains; International Foods; Baby Food & Formula | 9 |
| Health & Personal Care | Over-the-Counter Medicines; Vitamins & Supplements; First Aid; Personal Care; Oral Care; Eye Care & Reading Glasses; Hearing Aids; Feminine Care; Mobility & Home Health | 9 |
| Apparel | Men's Clothing; Women's Clothing; Kids' & Baby Clothing; Shoes & Footwear; Accessories; Activewear; Sleepwear & Underwear; Uniforms & Workwear; Seasonal Clothing | 9 |
| Electronics | TVs & Home Theater; Computers & Laptops; Tablets; Cell Phones & Accessories; Audio; Gaming Consoles & Games; Smart Home Devices; Cameras & Drones; Wearables; Batteries & Chargers | 10 |
| Home & Furniture | Furniture; Kitchen & Dining; Cookware & Bakeware; Small Kitchen Appliances; Bedding & Mattresses; Bath & Towels; Home Decor; Storage & Organization; Cleaning Supplies; Laundry Supplies; Air Care & Vacuums | 11 |
| Hardware & Tools | Hand Tools; Power Tools; Paint & Supplies; Electrical & Lighting; Plumbing; Hardware & Fasteners; Automotive Tools; Home Improvement | 8 |
| Automotive | Tires & Wheels; Motor Oil & Fluids; Car Batteries; Auto Parts & Accessories; Car Electronics; Car Care & Cleaning; Interior Accessories | 7 |
| Outdoor & Sports | Sports Equipment; Fitness Equipment; Camping & Hiking; Fishing & Hunting; Bikes & Scooters; Pool & Water Sports; Team Sports Gear; Outdoor Games | 8 |
| Garden & Patio | Plants & Seeds; Garden Tools; Patio Furniture; Grills & Outdoor Cooking; Outdoor Power Equipment; Soil & Fertilizer; Insect & Pest Control | 7 |
| Baby & Kids | Baby Gear; Toys; Kids' Furniture; Diapers & Wipes; Baby Feeding & Nursery | 5 |
| Office & School Supplies | Paper & Notebooks; Pens & Writing Supplies; Printers & Ink; Office Furniture; Backpacks & Lunchboxes; Arts & Crafts Supplies | 6 |
| Books, Media & Stationery | Books; Magazines & Newspapers; DVDs & Blu-rays; Music & Vinyl; Greeting Cards & Gift Wrap | 5 |
| Pet Supplies | Dog Food & Treats; Cat Food & Litter; Pet Toys & Beds; Aquarium Supplies; Pet Health & Grooming | 5 |
| Seasonal & Holiday | Christmas Decorations; Halloween; Easter & Spring; Summer & BBQ Season; Back-to-School; Party & Celebration | 6 |
| Jewelry & Watches | Fine Jewelry; Fashion Jewelry; Watches | 3 |
| Travel & Luggage | Luggage & Suitcases; Travel Accessories | 2 |
| **Total** | | **110** |

Overlaps removed so each product type has one place: pet food sits in Pet Supplies, diapers in Baby & Kids,
smartwatches in Electronics (Wearables), backpacks in Office & School Supplies, lawn care in Garden & Patio, party
supplies in Seasonal & Holiday. Baby Food & Formula (food) stays in Grocery; Baby Feeding & Nursery holds bottles and
feeding equipment only.

An item sold as a package is its own SKU (D-036). Example:

| sku_id | product_name | unit_price | pack_size | Meaning |
|---|---|---|---|---|
| SKU00101 | LED bulb 9W | 1.99 | 24 | One bulb is the sellable unit; 24 bulbs in a carton |
| SKU00102 | LED bulb 9W, 6-pack | 8.99 | 4 | One 6-pack is the sellable unit; 4 six-packs in a carton |

### branches.csv

Stores and regional warehouses. Codes are simple: the first two letters give the type (BR store, WH warehouse) and
the number has no meaning. City and region are separate fields, so a branch that changes region keeps its code and its
history (D-036).

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| branch_id | text | PK | BR01 to BR10 for stores, WH01 to WH02 for warehouses. Unique |
| branch_name | text |  | Not empty |
| branch_type | text |  | store or warehouse. At least one warehouse per region |
| city | text |  | Fictional or generic city name |
| region | text |  | North or South |
| supplying_branch_id | text | FK branches | Stores only: the warehouse that supplies the store, in the same region. Empty for warehouses |
| size_factor | decimal |  | Demand scale used by the generator: how many times an average store's sales this store makes (1.0 average, 2.0 double, 0.5 half). Above 0 for stores, 0 for warehouses, which do not sell to customers |

Example record:

```
BR03,Riverside Store,store,Northport,North,WH01,1.20
WH01,North Regional Warehouse,warehouse,Northport,North,,0
```

### suppliers.csv

Fictional suppliers, local and import. Contact details are fictional and must never match a real person or company:
email addresses use the reserved example.com domain and phone numbers use a fictional format (D-036).

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| supplier_id | text | PK | SUP01 onward. Unique |
| supplier_name | text |  | Fictional |
| supplier_type | text |  | local or import |
| country | text |  | Country name |
| address | text |  | City and country only |
| contact_name | text |  | Fictional sales contact at the supplier |
| contact_email | text |  | Ends in example.com |
| phone | text |  | Fictional format: +00 000 000 0NNN |
| currency | text |  | Invoice currency (EUR, USD and so on), for information only. All costs in the data stay in EUR |
| incoterm | text |  | EXW, FCA, FOB, CIF, DAP or DDP (Day 73) |
| payment_terms_days | int |  | 0 or more |
| min_order_value | decimal |  | Minimum order value in EUR per purchase order. 0 means no minimum, used for a few local suppliers only. A minimum by quantity is set per SKU in planning_parameters (min_order_qty) and pack_size |
| status | text |  | active or inactive. No new purchase orders to an inactive supplier |

Example record:

```
SUP03,Northline Housewares,import,Poland,"Gdansk, Poland",Anna Nowak,sales@sup03.example.com,+00 000 000 0103,EUR,FCA,30,500.00,active
```

### supplier_warehouse_lead_times.csv

Promised lead time per supplier and receiving warehouse. The same supplier can take longer to reach one warehouse than
the other (D-036).

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| supplier_id | text | PK part, FK suppliers | Must exist |
| warehouse_id | text | PK part, FK branches | A warehouse (WH01 or WH02) |
| promised_lead_time_days | int |  | Above 0 |

Example records:

```
SUP03,WH01,9
SUP03,WH02,12
```

### sales_history.csv

Daily sales per store and SKU, only days with sales. 12 months.

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| sale_date | date | PK part | Inside the 12-month window |
| branch_id | text | PK part, FK branches | Stores only |
| sku_id | text | PK part, FK products | Must exist |
| units_sold | int |  | Above 0. Never above stock available that day |
| unit_price | decimal |  | Selling price in EUR per sellable unit. Above 0 |

Example record:

```
2026-03-14,BR03,SKU00042,3,4.99
```

### inventory_snapshots.csv

Weekly stock position per location and SKU.

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| snapshot_date | date | PK part | One per week |
| branch_id | text | PK part, FK branches | Stores and warehouses |
| sku_id | text | PK part, FK products |  |
| on_hand_units | int |  | 0 or more |
| reserved_units | int |  | 0 to on_hand_units |
| counted_units | int |  | Blank unless a count took place. Used for stock accuracy |

Example record:

```
2026-03-15,BR03,SKU00042,27,2,
```

### inventory_movements.csv

Every stock change.

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| movement_id | text | PK | Unique |
| movement_date | date |  |  |
| branch_id | text | FK branches |  |
| sku_id | text | FK products |  |
| movement_type | text |  | RECEIPT, SALE, TRANSFER_IN, TRANSFER_OUT, ADJUSTMENT, DAMAGE |
| quantity | int |  | Signed. Positive for RECEIPT and TRANSFER_IN, negative for SALE, TRANSFER_OUT, DAMAGE. ADJUSTMENT either sign |
| reference_id | text |  | PO or transfer number. Blank for sales |

Example record:

```
MV000123,2026-03-14,BR03,SKU00042,SALE,-3,
```

### purchase_orders.csv

Supplier orders placed by the warehouse (simulated history).

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| po_id | text | PK | Unique |
| supplier_id | text | FK suppliers |  |
| warehouse_id | text | FK branches | A warehouse (WH01 or WH02) |
| order_date | date |  |  |
| expected_date | date |  | On or after order_date |
| status | text |  | OPEN, PARTIAL, RECEIVED, CANCELLED |

Example record:

```
PO2026-0310,SUP03,WH01,2026-03-02,2026-03-11,RECEIVED
```

### purchase_order_lines.csv

Lines of each purchase order.

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| po_id | text | PK part, FK purchase_orders |  |
| line_no | int | PK part | 1, 2, 3 |
| sku_id | text | FK products | Supplied by the order's supplier |
| ordered_qty | int |  | Sellable units, not packs. Above 0, multiple of pack_size |
| unit_cost | decimal |  | EUR per sellable unit. Above 0 |

Example record:

```
PO2026-0310,1,SKU00042,240,2.40
```

Derived fields (calculated by Python when needed, never stored in the file, D-035):

| Field | Formula | Example |
|---|---|---|
| packs_ordered | ordered_qty / pack_size | 240 / 12 = 20 packs |
| line_value | ordered_qty x unit_cost | 240 x 2.40 = 576.00 EUR |

### goods_receipts.csv

Receipts against order lines.

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| receipt_id | text | PK | Unique |
| po_id | text | FK purchase_order_lines | With line_no, must match a PO line |
| line_no | int | FK purchase_order_lines |  |
| receipt_date | date |  | On or after order_date |
| received_qty | int |  | 0 or more |
| damaged_qty | int |  | 0 to received_qty |

Example record:

```
GR000451,PO2026-0310,1,2026-03-13,240,4
```

### supplier_lead_times.csv

Lead-time statistics per supplier, SKU and receiving warehouse, derived from receipts.

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| supplier_id | text | PK part, FK suppliers |  |
| sku_id | text | PK part, FK products |  |
| warehouse_id | text | PK part, FK branches | A warehouse (WH01 or WH02) |
| promised_days | int |  | From supplier_warehouse_lead_times.csv |
| avg_actual_days | decimal |  | Mean of receipt_date minus order_date |
| std_actual_days | decimal |  | Sample standard deviation, 0 or more |
| on_time_rate | decimal |  | 0 to 1. Rule BR-17 |
| observations | int |  | Receipts used, at least 1 |

Example record:

```
SUP03,SKU00042,WH01,9,10.4,2.1,0.75,8
```

### planning_parameters.csv

Planning settings per SKU and location.

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| sku_id | text | PK part, FK products |  |
| location_id | text | PK part, FK branches | A warehouse for supplier orders, a store for transfers |
| target_service_level | decimal |  | Cycle service level, 0.80 to 0.999 |
| review_period_days | int |  | At least 1 |
| min_order_qty | int |  | At least 1 |
| order_multiple | int |  | At least 1, usually pack_size |
| ordering_cost | decimal |  | EUR per order, above 0 |
| holding_cost_rate | decimal |  | Per year, 0 to 1 |

Example record:

```
SKU00042,WH01,0.95,7,24,12,25.00,0.25
```

### warehouse_activity.csv (Day 19, used by Project 2)

Daily warehouse workload for the productivity KPI.

| Field | Type | Key | Business definition and validation rule |
|---|---|---|---|
| activity_date | date | PK part |  |
| location_id | text | PK part, FK branches | A warehouse |
| lines_picked | int |  | 0 or more |
| units_received | int |  | 0 or more |
| labour_hours | decimal |  | Above 0 on working days |

Example record:

```
2026-03-14,WH01,1840,2400,96.0
```


## 3. Hidden evaluation file

**true_demand.csv** holds demand before stock limits (sale_date, branch_id, sku_id, demand_units). Sales stop when stock
runs out, so recorded sales understate demand. This file is used only to measure forecast error in Project 3. The
application never reads it. It stays in `data/generated/` and is never committed. A test checks the app never opens it.

## 4. Application tables (Phases 5 and 6)

| Table | Fields | Purpose |
|---|---|---|
| proposals | proposal_id (PK), created_at, sku_id, location_id, suggested_qty, inputs_json, run_id, status (proposed, approved, rejected) | Draft replenishment proposals |
| decisions | decision_id (PK), proposal_id (FK, unique), decision (approved, rejected), reason (not empty), decided_by, decided_at | One decision per proposal |
| evidence | claim_id (PK), run_id, value, unit, source_tool, business_rule, returned_result, dataset, record_keys | Evidence for each number in AI answers |
| audit_log | event_id (PK), timestamp, run_id, user_question, tools_called, arguments_json, results_hash, response_text, provider, model, tokens_in, tokens_out, cost_eur, decision_id | Full trail of every agent run |

## 5. Relationships

```
suppliers 1--n products
suppliers 1--n purchase_orders 1--n purchase_order_lines n--1 products
purchase_order_lines 1--n goods_receipts
branches (warehouse) 1--n branches (store), through supplying_branch_id
branches 1--n sales_history n--1 products
branches 1--n inventory_snapshots n--1 products
branches 1--n inventory_movements n--1 products
suppliers 1--n supplier_lead_times n--1 products
suppliers 1--n supplier_warehouse_lead_times n--1 branches (warehouse)
products 1--n planning_parameters
proposals 1--0..1 decisions
audit_log n--1 proposals (through run_id)
```

## 6. Consistency rules

1. Every foreign key exists in its parent file.
2. Dates follow the flow: order, then receipt. No receipt before its order.
3. Weekly snapshot balance equals the previous balance plus that week's movements. Differences appear only as ADJUSTMENT movements or counted_units gaps.
4. Stock never goes negative.
5. Sales never exceed stock available that day. Lost sales are recorded only in true_demand.csv.
6. Ordered quantities respect pack size and order multiples.
7. Same seed, same files.

## 7. Size

Full data: roughly 0.5 to 0.9 million sales rows per 500 SKUs; about 5 to 9 million at the default 5,000 (estimate, checked
with a speed test on Day 13). Not committed. Committed sample: 50 SKUs, 3 stores, their warehouse,
3 months, in `data/sample/`.

## 8. Review questions (DEL-02)

Questions found while reading this dictionary. Each gets an answer and, where needed, a change above.

| # | Date | Question | Answer | Status |
|---|---|---|---|---|
| Q-01 | 14 Dec 2026 | Are unit_cost and unit_price per single unit or per pack? A supplier invoice can show a pack price, a unit price and a line total. | Per single unit (each). pack_size is the number of units in one supplier pack and is used as the order multiple. Wording added to products.csv, sales_history.csv and purchase_order_lines.csv. Pack cost, pack price, packs ordered and line value added as derived fields (D-035) | Answered |
| Q-02 | 17 Dec 2026 | Six categories with no subcategory are too simple. A real item master has a hierarchy: category, subcategory, item. | Agreed. subcategory field added. 16 categories and 110 subcategories of general merchandise; fresh food, prescription medicines, alcohol, tobacco and services left out; six overlaps removed so each product type has one subcategory. 5,000 SKUs by default (about 45 per subcategory) through a num_skus setting with no upper limit; sales volume is checked on Day 13 with a speed test (D-036) | Answered |
| Q-03 | 17 Dec 2026 | Some items are sold as a package, for example 6 bulbs in one pack. Is the price per bulb or per pack? | The package sold under one barcode is its own SKU and its own sellable unit. unit_cost and unit_price are per sellable unit. pack_size counts sellable units in the supplier carton (D-036) | Answered |
| Q-04 | 17 Dec 2026 | Real systems have more item statuses: lifecycle (Active, Retired, Archived) and online publishing (Published, Unpublished and others). Which do we need? | Lifecycle only, with two values. active is ordered and sold. discontinued (Retired) gets no new orders and sells down its stock, and can return to active. Archived items have no stock or sales, so they do not appear. Publishing statuses belong to online marketplaces and are out of scope (D-036) | Answered |
| Q-05 | 17 Dec 2026 | Should the branch list include e-commerce branches? | No. The project covers physical stores only, as in Q-04. Online fulfilment is covered in theory on Day 22 (D-036) | Answered |
| Q-06 | 17 Dec 2026 | Should branch_id carry the city, region and type, as many real systems do? | No for city and region: a coded key goes wrong when a branch moves region, and changing a key breaks its history. City and region are separate fields. The first two letters keep the type (BR, WH), which does not change (D-036) | Answered |
| Q-07 | 17 Dec 2026 | Why only one warehouse? Real companies often have one warehouse per region. | Two regions, North and South, with one warehouse each (WH01, WH02) and five stores each. New fields region and supplying_branch_id; more warehouses can be added later without new fields. A distribution center is treated as a warehouse (D-036) | Answered |
| Q-08 | 17 Dec 2026 | What does size_factor mean? The rule says above 0 and also warehouse 0. | It scales a store's demand in the generator: 1.0 average, 2.0 double. It is a generator setting, not a field in a real system. The rule contradicted itself and now reads: above 0 for stores, 0 for warehouses (D-036) | Answered |
| Q-09 | 17 Dec 2026 | One promised lead time per supplier is not enough with two warehouses: an air cargo shipment reaches the warehouse near the airport sooner. | Agreed. promised_lead_time_days moves to a new file, supplier_warehouse_lead_times.csv (supplier x warehouse). supplier_lead_times.csv gains warehouse_id (D-036) | Answered |
| Q-10 | 17 Dec 2026 | Why can min_order_value be 0? Most suppliers have a minimum. | 0 means no minimum and is kept for a few local suppliers only; the generator gives most suppliers a minimum. A minimum by quantity already exists per SKU: min_order_qty in planning_parameters and pack_size in products (D-036) | Answered |
| Q-11 | 17 Dec 2026 | Suppliers are local or global, and a real supplier master holds an address, a phone number, a contact name and an email. Is anything else missing? | Added supplier_type, address, contact_name, contact_email, phone, currency, incoterm and status. Contact details are fictional (example.com emails, fictional phone format) because the repository is public. currency is for information only; all costs stay in EUR (D-036) | Answered |
| Q-12 | 17 Dec 2026 | How is profit calculated? Not every item can have the same profit rule. | Agreed. The generator now draws a gross margin from a range per category (for example Grocery 15 to 30 percent, Electronics 10 to 30, Jewelry 45 to 70); price = cost / (1 - margin). The ranges are assumptions for simulated data, kept in CATEGORY_RULES in the generator. gross_margin and markup added as derived fields (D-036) | Answered |
| Q-13 | 17 Dec 2026 | Costs change over time (exchange rates, customs, fuel), and the selling price changes with them. | Agreed. This needs a cost and price history file. Deferred to generator v2 (Day 19); version 1 is one fixed snapshot of master data. Promotions are planned for Day 10 | Open, v2 |
