# 🎾 Tennis Sports Analytics Dashboard

## 📌 Project Summary
This project is an **end-to-end Sports Analytics solution** built using **SportRadar Tennis APIs**, **MySQL**, **Python**, and **Streamlit**.

The pipeline covers:
- Fetching raw tennis data from SportRadar APIs
- Cleaning and structuring the data
- Inserting the data into a relational MySQL database
- Building an **interactive Streamlit dashboard** using a single consolidated script with an option-based menu

The dashboard enables users to analyze **competitions, venues, competitors, rankings, and country-wise performance** in a visually intuitive way.

---

## 🧱 Project Architecture

```
Sports-Analysis/
│
├── app.py                  # Streamlit dashboard (single script)
├── data_insertion.py       # API → SQL data ingestion pipeline
├── sql_querys.py           # Raw SQL queries (reference)
├── dev.env                 # Environment variables (DB & API configs)
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## ⚙️ Tech Stack

- **Python**
- **SportRadar Tennis API**
- **MySQL**
- **SQLAlchemy & PyMySQL**
- **Pandas**
- **Streamlit**
- **streamlit-option-menu**

---

## 🔑 Environment Configuration (IMPORTANT)

Create a file named **`dev.env`** in the root directory.

```env
DB_HOST=localhost
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_NAME=your_db_name

SPORTSRADAR_API_URL=https://api.sportradar.com/tennis/trial/v3/en
SPORTSRADAR_API_KEY=your_sportradar_api_key
```

👉 Update the DB credentials according to **your local MySQL setup**.

---

## 🚀 Steps to Run the Project Locally

### 1️⃣ Clone the Repository
```bash
git clone <repo_url>
cd Sports-Analysis
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv env
env\Scripts\activate   # Windows
source env/bin/activate # macOS/Linux
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Create Database in MySQL
```sql
CREATE DATABASE your_db_name;
```

> Ensure MySQL server is running.

---

## 🔄 Data Fetching & SQL Insertion Pipeline

Run the ingestion script:
```bash
python data_insertion.py
```

### What This Script Does

#### 📥 Data Fetching
- Calls **SportRadar APIs** using `requests`
- Uses secure API key from `dev.env`

APIs used:
- `/complexes.json`
- `/competitions.json`
- `/double_competitors_rankings.json`

#### 🧹 Data Processing
- Converts nested JSON into structured Pandas DataFrames
- Removes duplicate competitors using in-memory ID tracking

#### 🗄 SQL Insertion
- Uses **SQLAlchemy engine** for stability
- Inserts data into the following tables:

| Table Name | Description |
|----------|------------|
| complexes | Tennis complexes |
| venues | Stadium & venue details |
| categories | Competition categories |
| competitions | Tournament details |
| competitors | Player details |
| competitor_rankings | Rankings & points |

---

## 📊 Streamlit Dashboard

Start the dashboard:
```bash
streamlit run app.py
```

The dashboard uses **`streamlit-option-menu`**, allowing all pages to run from **a single script**.

---

## 🧭 Dashboard Pages Explained

### 🏠 Overview
**Purpose:** High-level project summary

Features:
- Total competitors
- Total countries
- Total competitions
- Maximum ranking points
- Competition type distribution chart

---

### 🏆 Competitions Analysis
**Purpose:** Analyze tournaments & categories

Features:
- Filter by **gender** and **competition type**
- Bar chart showing competitions by category
- Detailed competition table

---

### 🏟 Venues & Complexes
**Purpose:** Venue infrastructure analysis

Features:
- Country-level venue filter
- Total venues and complexes
- Venues grouped by country
- Venue & complex mapping table

---

### 👥 Competitors
**Purpose:** Player ranking insights

Features:
- Rank range slider
- Country-based filtering
- KPIs: total players, avg points, max points
- Line chart: **Rank vs Points**

---

### 🌍 Country Analysis
**Purpose:** Country-wise performance overview

Features:
- Top-N country selection
- Number of players per country
- Average ranking points
- Country comparison bar chart

---

## 🧠 Key Design Highlights

- 🔐 Secure configuration using `.env`
- 📦 Single Streamlit script (no multi-file routing)
- 🧩 Modular ETL pipeline
- 📊 Filters & charts on every page
- 🛢 Raw SQL execution for transparency

---

## 📌 Future Enhancements

- Incremental data loading (UPSERT logic)
- Scheduled ETL using Airflow / Cron
- Match-level & player-vs-player analysis
- Deployment on Streamlit Cloud / AWS

---

## 👤 Author
**Naman Joshi**  
Sports Analytics & Data Science Project

---

✅ *This project demonstrates real-world data engineering + analytics workflow from API to dashboard.*

