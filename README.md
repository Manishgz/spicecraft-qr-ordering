# SpiceCraft — QR Table Ordering & Billing System

Live interactive web app for table-side QR menu ordering, UPI/cash checkout, live order tracking, an owner kitchen dashboard, and printable A4 table QR standees.

## Live Link

https://manishgz.github.io/spicecraft-qr-ordering/

## Features
- **Customer Menu** — Filterable categories, search, veg/non-veg indicators, cart drawer with 5% GST calculation, UPI QR & pay-at-counter options, and live order tracking.
- **Owner Kitchen Dashboard** — Live order cards, table status overview grid, sound alerts (Web Audio API), status transitions (`Order Placed` → `Preparing` → `Ready to Serve` → `Served`), and demo order simulator.
- **Table QRs & Print** — Customizable restaurant name, UPI ID, and table count (1–25) with printable A4 standee cards containing both Menu Order QR (`?table=N`) and UPI Payment QR.

## Note on Data Sync
Orders and settings are stored in `localStorage` and sync across browser tabs on the same device.
