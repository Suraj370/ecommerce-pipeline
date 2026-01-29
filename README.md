#  Commerce Pipeline

A multi-service commerce pipeline that fetches product data from a public API, processes and filters it, renders a dynamic product catalog, and tracks user engagement events in real time.

## Architecture

```
                    +---------------------------+
                    |   Open Food Facts API     |
                    |  (openfoodfacts.org)      |
                    +------------+--------------+
                                 |
                          HTTPS GET request
                                 |
                    +------------v--------------+
                    |   processor-python        |
                    |   (fetch-feed.py)         |
                    |                           |
                    |  Fetches & filters data   |
                    |  1,404 raw -> 47 cleaned  |
                    +------+----------+---------+
                           |          |
                     raw_data.json  cleaned_feed.json
                           |          |
                           +----+-----+
                                |
                    +-----------v---------------+
                    |   manager-php             |
                    |   (index.php)             |
                    |                           |
                    |  Renders product grid     |
                    |  Brand-specific messaging |
                    |  "Buy Now" interactions   |
                    +------------+--------------+
                                 |
                        User clicks "Buy Now"
                                 |
                    +------------v--------------+
                    |   tracker-node            |
                    |   (app.js)                |
                    |                           |
                    |  POST /track              |
                    |  Logs engagement events   |
                    +---------------------------+
```

## Data Sources

| Source | URL | Purpose |
|--------|-----|---------|
| **Open Food Facts API** | `https://world.openfoodfacts.org/cgi/search.pl?search_terms=kitkat&json=1` | Product metadata (names, brands, images, nutrition) |
| **Open Food Facts CDN** | `https://images.openfoodfacts.org/...` | Product images |
| **Placeholder.com** | `https://via.placeholder.com/150` | Fallback image when product has no image |

## Project Structure

```
commerce-pipeline/
├── data/                    # Shared JSON data store
│   ├── raw_data.json        # Unfiltered API response (1,404 products)
│   └── cleaned_feed.json    # Filtered products with names & images (47 products)
├── processor-python/        # Data ingestion & transformation
│   └── fetch-feed.py
├── manager-php/             # Product catalog UI
│   └── index.php
├── tracker-node/            # Real-time event tracking server
│   ├── app.js
│   ├── package.json
│   └── package-lock.json
└── README.md
```

## Services

### 1. Processor - Python (Data Ingestion)

Fetches KitKat product data from the [Open Food Facts](https://world.openfoodfacts.org/) public API and filters it down to products that have both a `product_name` and an `image_url`.

- **Input:** Open Food Facts search API
- **Output:** `data/raw_data.json` and `data/cleaned_feed.json`
- **Filtering:** 1,404 raw products reduced to 47 usable products

```bash
cd processor-python
python fetch-feed.py
```

### 2. Manager - PHP (Catalog UI)

Reads the cleaned product feed and renders a responsive product grid using Tailwind CSS. Includes brand-specific messaging:

| Brand | Message |
|-------|---------|
| Nestle | "Have a break, have a" |
| Unilever | "Experience the quality of" |
| Default | "Check out our featured product:" |

Each product card has a **Buy Now** button that triggers engagement tracking via JavaScript.

```bash
cd manager-php
php -S localhost:8000
```

### 3. Tracker - Node.js (Event Logging)

An Express.js server that receives and logs user engagement events (clicks, views) sent from the PHP frontend.

- **Endpoint:** `POST /track`
- **Payload:** `{ event, product, timestamp }`
- **Port:** 3000

```bash
cd tracker-node
npm install
node app.js
```

## Tech Stack

| Layer | Technology |
|-------|------------|
| Data Ingestion | Python 3, `requests` |
| Catalog UI | PHP, Tailwind CSS (CDN), JavaScript |
| Event Tracking | Node.js, Express.js 4.21, CORS |
| Data Storage | JSON files (filesystem) |

## Getting Started

1. **Fetch product data:**
   ```bash
   cd processor-python
   python fetch-feed.py
   ```

2. **Start the tracker service:**
   ```bash
   cd tracker-node
   npm install
   node app.js
   ```

3. **Start the PHP catalog:**
   ```bash
   cd manager-php
   php -S localhost:8000
   ```

4. Open `http://localhost:8000` in your browser to view the product catalog. Click "Buy Now" on any product to trigger an engagement event logged by the tracker.

## Pipeline Flow

1. **Extract** - Python pulls product data from Open Food Facts API
2. **Transform** - Filters to products with valid names and images
3. **Load** - Saves raw and cleaned JSON to the shared `data/` directory
4. **Present** - PHP reads the cleaned feed and renders an interactive catalog
5. **Track** - Node.js captures user engagement events in real time

https://github.com/user-attachments/assets/7a64b8b5-f5d0-430c-969a-8ab3f87c8015




