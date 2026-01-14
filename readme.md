# 🎾 Sports Analysis – Tennis Analytics Dashboard

## 📌 Project Summary
This project is an **end-to-end Tennis Sports Analytics solution** that demonstrates a complete data workflow — from **fetching live sports data via APIs**, to **storing structured data in MySQL**, and finally **visualizing insights through an interactive Streamlit dashboard**.

The project uses **SportRadar Tennis APIs** as the data source and is designed with industry best practices such as environment-based configuration, modular ETL logic, and a single consolidated Streamlit dashboard using an option menu.

---

## 📂 Project Folder Structure

```
SPORTS-ANALYSIS/
│
├── Docs/                     # Additional documentation (optional)
├── env/                      # Python virtual environment
├── .gitignore                # Git ignore rules
├── app.py                    # Streamlit dashboard (single script)
├── data_insertion.py         # API → MySQL data ingestion script
├── dev.env                   # Environment variables (DB & API configs)
├── README.md                 # Project documentation
├── requirement.txt           # Python dependencies
```

---

## ⚙️ Tech Stack

- **Python 3.x**
- **SportRadar Tennis API**
- **MySQL**
- **SQLAlchemy & PyMySQL**
- **Pandas**
- **Streamlit**
- **streamlit-option-menu**
- **python-dotenv**

---

## 🔐 Environment Configuration (dev.env)

Create a file named **`dev.env`** in the project root directory and add the following configuration:

```env
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=your_database_name

SPORTSRADAR_API_URL=https://api.sportradar.com/tennis/trial/v3/en
SPORTSRADAR_API_KEY=your_sportradar_api_key
```

⚠️ **Important:** Do not commit `dev.env` to GitHub. It contains sensitive credentials.

---

## 🚀 How to Run the Project Locally

### 1️⃣ Clone the Repository
```bash
git clone <repository_url>
cd SPORTS-ANALYSIS
```

---

### 2️⃣ Create & Activate Virtual Environment
```bash
python -m venv env
env\Scripts\activate
```

---

### 3️⃣ Install Dependencies
```bash
pip install -r requirement.txt
```

---

### 4️⃣ Create MySQL Database
```sql
CREATE DATABASE your_database_name;
```

Ensure:
- MySQL server is running
- Credentials match those in `dev.env`

---

## 🔄 Data Fetching & SQL Data Insertion

Run the data ingestion pipeline:

```bash
python data_insertion.py
```

### 🔍 What `data_insertion.py` Does

#### 📥 API Data Fetching
- Fetches tennis data from **SportRadar APIs**
- Uses secure API key loading via `.env`

APIs used:
- `complexes.json`
- `competitions.json`
- `double_competitors_rankings.json`

---

#### 🧹 Data Transformation
- Parses nested JSON responses
- Converts data into Pandas DataFrames
- Handles duplicate competitors using unique IDs

---

#### 🗄 SQL Data Insertion
- Uses **SQLAlchemy engine** for stable database connection
- Inserts structured data into MySQL tables:

| Table Name | Description |
|-----------|------------|
| complexes | Tennis complexes |
| venues | Venue & stadium details |
| categories | Competition categories |
| competitions | Tournament details |
| competitors | Player information |
| competitor_rankings | Player rankings & points |

---

## 📊 Streamlit Dashboard

Launch the dashboard using:

```bash
streamlit run app.py
```

The dashboard is built using **`streamlit-option-menu`**, allowing multiple analytics views within a **single Streamlit script**.

---

## 🧭 Dashboard Pages Explained

### 🏠 Overview
**Purpose:** High-level snapshot of tennis data

Includes:
- Total competitors
- Number of countries
- Total competitions
- Maximum ranking points
- Competition type distribution chart

---

### 🏆 Competitions Analysis
**Purpose:** Tournament and category insights

Includes:
- Filters for gender and competition type
- Category-wise competition distribution
- Detailed competitions table

---

### 🏟 Venues & Complexes
**Purpose:** Infrastructure analysis

Includes:
- Country-based filtering
- Total venues and complexes KPIs
- Venues grouped by country
- Venue–complex relationship table

---

### 👥 Competitors
**Purpose:** Player ranking insights

Includes:
- Rank range slider
- Country filter
- KPIs: total players, average points, maximum points
- Line chart showing **Rank vs Points**

---

### 🌍 Country Analysis
**Purpose:** Country-wise performance comparison

Includes:
- Top-N country selection
- Player count per country
- Average ranking points
- Country comparison bar chart

---

## 🧠 Key Highlights

- 🔐 Secure configuration using environment variables
- 🧩 End-to-end ETL pipeline (API → MySQL → Dashboard)
- 📊 Filters and charts on every dashboard page
- 🛢 Raw SQL execution for transparent analytics
- 💼 Interview-ready real-world project

---

## 🚧 Future Enhancements

- Incremental loading (UPSERT logic)
- Match-level analytics
- Player vs Player comparison
- Automated ETL scheduling
- Cloud deployment

---

## 👤 Author
**Naman Joshi**  
Sports Analytics & Data Engineering Project

---

✅ *This project demonstrates practical data engineering and analytics skills using Python, SQL, and Streamlit.*

