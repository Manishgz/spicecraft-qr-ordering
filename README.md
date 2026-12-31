# SpiceCraft — QR Table Ordering & Billing System

Live installable mobile web app (PWA) + Capacitor Android setup for table-side QR menu ordering, UPI/cash checkout, live order tracking, a PIN-protected owner kitchen dashboard, and printable A4 table QR standees.

## Live Link

https://manishgz.github.io/spicecraft-qr-ordering/

## Features
- **Installable Mobile App (PWA):** Includes `manifest.json`, `sw.js` offline service worker, app icons (`icons/`), and an in-app **📲 Install** button.
- **Customer QR Mode (`?table=N`):** When opened from a table QR code (e.g. `?table=3`), the Owner & QR navigation tabs are hidden for a clean customer ordering experience. A subtle **Owner / Staff Login** button in the footer lets staff unlock the dashboard.
- **Owner PIN Lock:** **Owner Dashboard** and **Table QRs & Print** are protected by a configurable 4–6 digit PIN (default: **`1234`**, changeable inside **Table QRs & Print → Settings**). Includes a **🔒 Lock** button in the dashboard header.
- **Customer Menu:** Filterable categories, search, veg/non-veg indicators, cart drawer with 5% GST calculation, dynamic UPI QR & pay-at-counter checkout, and live order tracker.
- **Owner Kitchen Dashboard:** Order cards, live table status grid, Web Audio API chime alerts, status progression, and demo order simulator.
- **Table QRs & Print:** Printable A4 standee cards with Menu Order QR (`?table=N`) and UPI Payment QR.

## Install as Mobile App (PWA)
- **Android (Chrome):** Open the live link → tap **📲 Install** (or Chrome menu `⋮` → **Install app / Add to Home screen**).
- **iPhone (Safari):** Open the live link → tap **Share** → **Add to Home Screen**.

## Build Android APK (Capacitor)
```bash
npm install
npm run android:add
npm run android:sync
npm run android:open   # Opens Android Studio -> Build APK / AAB
```
To build a debug APK from CLI (with Android SDK & Java installed):
```bash
npm run android:apk
```
*(No-code alternative: paste the live URL into https://www.pwabuilder.com to generate an Android `.apk` / `.aab`.)*

## Note on Data Sync
Orders and settings are stored in `localStorage` and sync across tabs on the same device. For live multi-device sync between customer phones and the owner dashboard, connect a cloud database such as Firebase Firestore or Supabase.
