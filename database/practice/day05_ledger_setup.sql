-- Day 5 practice: a small stock ledger for one SKU (simulated data).
-- Builds the table and loads 7 movements, so the first SELECT queries have something to read.
-- Run from the repository root:
--   sqlite3 database\practice.db ".read database/practice/day05_ledger_setup.sql"
-- Safe to run again: it drops the table and builds it from scratch.

DROP TABLE IF EXISTS inventory_movements;

CREATE TABLE inventory_movements (
    movement_id   TEXT    PRIMARY KEY,
    movement_date TEXT    NOT NULL,
    branch_id     TEXT    NOT NULL,
    sku_id        TEXT    NOT NULL,
    movement_type TEXT    NOT NULL
        CHECK (movement_type IN ('RECEIPT', 'SALE', 'TRANSFER_IN',
                                 'TRANSFER_OUT', 'ADJUSTMENT', 'DAMAGE')),
    quantity      INTEGER NOT NULL,
    reference_id  TEXT
) STRICT;

INSERT INTO inventory_movements VALUES
    ('M001', '2026-04-10', 'WH01', 'SKU0042', 'RECEIPT',      240, 'PO0107'),
    ('M002', '2026-04-10', 'WH01', 'SKU0042', 'DAMAGE',        -4, NULL),
    ('M003', '2026-04-12', 'WH01', 'SKU0042', 'TRANSFER_OUT', -120, 'TR0051'),
    ('M004', '2026-04-13', 'BR03', 'SKU0042', 'TRANSFER_IN',   120, 'TR0051'),
    ('M005', '2026-04-14', 'BR03', 'SKU0042', 'SALE',           -3, NULL),
    ('M006', '2026-04-15', 'BR03', 'SKU0042', 'SALE',           -5, NULL),
    ('M007', '2026-04-16', 'BR03', 'SKU0042', 'ADJUSTMENT',     -2, NULL);
