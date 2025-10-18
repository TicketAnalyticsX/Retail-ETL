# 🧭 Retail ETL Project — Setup & Usage Guide

This document walks you through setting up, running, and exploring the **Retail Sales ETL Pipeline** project.

---

## 📦 1. Requirements

| Tool | Version | Purpose |
|------|----------|----------|
| **Python3** | 3.10+ | Core language |
| **pip3** | latest | Package manager |
| **Git** | latest | Version control |
| **VS Code** | optional (recommend) | IDE with SQLite viewer |
| **SQLite Extension** | optional (recommend) | Explore database visually |

---

## ⚙️ 2. Project Setup

### 🪜 Step 1 — Clone or create the project
```bash
git clone https://github.com/TicketAnalyticsX/retail-etl.git
cd retail-etl
```

If you created the folder manually, make sure it looks like this:
```
Retail ETL/
├── data/
│   ├── raw/
│   └── processed/
├── db/
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── pipeline.py
│   └── utils/
│       ├── io.py
│       └── db.py
├── tests/
├── .env
├── requirements.txt
└── README.md
```

---

### 🪜 Step 2 — Create a virtual environment

**macOS/Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**
```powershell
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
```

---

### 🪜 Step 3 — Install dependencies
```bash
pip3 install -r requirements.txt
```

---

### 🪜 Step 4 — Configure environment variables

Create or copy your `.env` file:
```bash
cp .env.example .env
```

Edit it as needed:
```env
DATA_DIR=./data
DB_PATH=./db/etl.db
SALES_CSV_PATH=./data/raw/retail_sales.csv
```

---

### 🪜 Step 5 — Add the dataset

Place your CSV file into:
```
data/raw/retail_sales.csv
```

✅ Make sure the file name matches the `SALES_CSV_PATH` in `.env`.

---

## ▶️ 3. Run the ETL Pipeline

From the project root:
```bash
python3 -m src.pipeline
```

You should see logs like:
```
[pipeline] start ...
[pipeline] extracted → data/processed/sales_raw.parquet
[pipeline] transformed → ...
[pipeline] loaded → db/etl.db
[pipeline] done ...
```

---

## 🔎 4. Verify Results

After the pipeline runs, you’ll find:
- Processed data → `data/processed/*.parquet`
- SQLite database → `db/etl.db`

Check the tables inside the database:
```bash
python
>>> import sqlite3
>>> con = sqlite3.connect("db/etl.db")
>>> con.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
```

Expected output:
```
[('dim_customer',), ('dim_product_category',), ('fact_sales',),
 ('mart_category_sales',), ('mart_customer_kpis',), ('mart_daily_sales',)]
```

---

## 🧮 5. Explore Data in VS Code

### Step 1 — Install SQLite Extension
- Open VS Code → Extensions 
- Search for **SQLite (alexcvzz) <- I recommend this one. It's popular and user friendly.** → Install

### Step 2 — Connect Database
- Open **SQLite Explorer** (bottom-left)
- Click ➕ **Add Database**
- Choose: `db/etl.db`

### Step 3 — View Data
- Expand `etl.db` → right-click a table (e.g., `fact_sales`)
- Choose **Show Table** → grid view opens inside VS Code

### Step 4 — Run Queries
Create `explore.sql`:
```sql
SELECT product_category, SUM(revenue) AS total_revenue
FROM fact_sales
GROUP BY product_category
ORDER BY total_revenue DESC
LIMIT 10;
```

Run:
- Press `Cmd + Shift + P` → “SQLite: Run Query”

✅ Results appear below in a data grid.

---

## 📊 6. Example Queries

**Top product categories**
```sql
SELECT product_category, SUM(revenue) AS revenue
FROM fact_sales
GROUP BY product_category
ORDER BY revenue DESC
LIMIT 10;
```

**Daily sales summary**
```sql
SELECT date, total_revenue, orders, units
FROM mart_daily_sales
ORDER BY date DESC
LIMIT 30;
```

**Customer KPIs**
```sql
SELECT customer_id, orders, ROUND(aov,2) AS avg_order_value,
       ROUND(total_revenue,2) AS total_revenue
FROM mart_customer_kpis
ORDER BY total_revenue DESC
LIMIT 10;
```

---

## 🕒 7. Automate 

### Run Daily with Cron (macOS/Linux)
```bash
crontab -e
5 7 * * * /usr/bin/bash -lc 'cd /FULL/PATH/Retail\ ETL && source .venv/bin/activate && python -m src.pipeline >> logs.txt 2>&1'
```

### Run Daily with GitHub Actions
Workflow: `.github/workflows/etl.yml`

---

## 🧾 8. Troubleshooting

| Issue | Cause | Fix |
|-------|--------|-----|
| `ModuleNotFoundError: No module named 'src'` | Running from wrong directory | Run from project root |
| `pyarrow` errors | Missing dependency | `pip install pyarrow` |
| Empty query results | Sample dataset uses old dates | Remove time filters or shift dates |
| “Table doesn’t exist” in VS Code | Wrong database connection | Use **SQLite**, not MySQL |

---

## ✅ 9. Done!

You’ve successfully:
- Set up a full ETL pipeline  
- Built an analytics-ready local database  
- Explored sales data interactively  



## 👤 Author

**Htoo Aung Kha**  
Data Engineer / Analyst  
📧 htootristan1006@gmail.com  
🌐 [LinkedIn](www.linkedin.com/in/htoo-aung-kha-ab1802325/) | [GitHub](github.com/TicketAnalyticsX) | [Website] (ticketanalyticsx.com)
