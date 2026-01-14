import streamlit as st
from streamlit_option_menu import option_menu
import pymysql
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv('dev.env')
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

SPORTSRADAR_API_KEY = os.getenv("SPORTSRADAR_API_KEY")

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Tennis Sports Analytics",
    layout="wide"
)

# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------
def get_connection():
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

# --------------------------------------------------
# SIDEBAR MENU
# --------------------------------------------------
with st.sidebar:
    selected = option_menu(
        "🎾 Tennis Analytics",
        ["Overview", "Competitions", "Venues", "Competitors", "Country Analysis"],
        icons=["house", "trophy", "geo-alt", "people", "globe"],
        default_index=0
    )

# ==================================================
# 🏠 OVERVIEW
# ==================================================
if selected == "Overview":
    st.title("🏠 Tennis Sports Analytics Dashboard")
    conn = get_connection()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👥 Competitors",
        pd.read_sql("SELECT COUNT(*) FROM competitors", conn).iloc[0, 0])
    col2.metric("🌍 Countries",
        pd.read_sql("SELECT COUNT(DISTINCT country) FROM competitors", conn).iloc[0, 0])
    col3.metric("🏆 Competitions",
        pd.read_sql("SELECT COUNT(*) FROM competitions", conn).iloc[0, 0])
    col4.metric("🔥 Max Points",
        pd.read_sql("SELECT MAX(points) FROM competitor_rankings", conn).iloc[0, 0])

    st.subheader("📊 Competition Type Distribution")
    type_df = pd.read_sql("""
        SELECT type, COUNT(*) count
        FROM competitions
        GROUP BY type
    """, conn)
    st.bar_chart(type_df.set_index("type"))

# ==================================================
# 🏆 COMPETITIONS
# ==================================================
elif selected == "Competitions":
    st.title("🏆 Competitions Analysis")
    conn = get_connection()

    col1, col2 = st.columns(2)
    with col1:
        gender = st.selectbox(
            "Filter by Gender",
            ["All"] + pd.read_sql("SELECT DISTINCT gender FROM competitions", conn)["gender"].tolist()
        )
    with col2:
        comp_type = st.selectbox(
            "Filter by Type",
            ["All"] + pd.read_sql("SELECT DISTINCT type FROM competitions", conn)["type"].tolist()
        )

    query = """
        SELECT c.competition_name, c.gender, c.type, cat.category_name
        FROM competitions c
        JOIN categories cat ON c.category_id = cat.category_id
        WHERE 1=1
    """
    if gender != "All":
        query += f" AND c.gender='{gender}'"
    if comp_type != "All":
        query += f" AND c.type='{comp_type}'"

    df = pd.read_sql(query, conn)

    st.subheader("📊 Competitions by Category")
    st.bar_chart(df.groupby("category_name").size())

    st.dataframe(df, use_container_width=True)

# ==================================================
# 🏟 VENUES
# ==================================================
elif selected == "Venues":
    st.title("🏟 Venues & Complexes")
    conn = get_connection()

    country = st.selectbox(
        "Filter by Country",
        ["All"] + pd.read_sql("SELECT DISTINCT country_name FROM venues", conn)["country_name"].tolist()
    )

    query = """
        SELECT v.venue_name, v.city_name, v.country_name, c.complex_name
        FROM venues v
        JOIN complexes c ON v.complex_id = c.complex_id
    """
    if country != "All":
        query += f" WHERE v.country_name='{country}'"

    df = pd.read_sql(query, conn)

    col1, col2 = st.columns(2)
    col1.metric("Total Venues", len(df))
    col2.metric("Total Complexes", df["complex_name"].nunique())

    st.subheader("📊 Venues by Country")
    st.bar_chart(df.groupby("country_name").size())

    st.dataframe(df, use_container_width=True)

# ==================================================
# 👥 COMPETITORS
# ==================================================
elif selected == "Competitors":
    st.title("👥 Competitor Rankings")
    conn = get_connection()

    col1, col2 = st.columns(2)
    with col1:
        rank_range = st.slider("Rank Range", 1, 200, (1, 10))
    with col2:
        country = st.selectbox(
            "Country",
            ["All"] + pd.read_sql("SELECT DISTINCT country FROM competitors", conn)["country"].tolist()
        )

    query = f"""
        SELECT c.name, c.country, r.competitor_rank, r.points, r.movement
        FROM competitors c
        JOIN competitor_rankings r ON c.competitor_id = r.competitor_id
        WHERE r.competitor_rank BETWEEN {rank_range[0]} AND {rank_range[1]}
    """
    if country != "All":
        query += f" AND c.country='{country}'"

    df = pd.read_sql(query, conn)

    col1, col2, col3 = st.columns(3)
    col1.metric("Players", len(df))
    col2.metric("Avg Points", int(df["points"].mean()) if len(df) else 0)
    col3.metric("Max Points", df["points"].max() if len(df) else 0)

    st.subheader("📊 Points vs Rank")
    st.line_chart(df.set_index("competitor_rank")["points"])

    st.dataframe(df, use_container_width=True)

# ==================================================
# 🌍 COUNTRY ANALYSIS
# ==================================================
elif selected == "Country Analysis":
    st.title("🌍 Country-Wise Analysis")
    conn = get_connection()

    top_n = st.slider("Top N Countries", 5, 30, 10)

    df = pd.read_sql("""
        SELECT c.country,
               COUNT(*) total_players,
               AVG(r.points) avg_points
        FROM competitors c
        JOIN competitor_rankings r ON c.competitor_id = r.competitor_id
        GROUP BY c.country
        ORDER BY total_players DESC
    """, conn).head(top_n)

    col1, col2 = st.columns(2)
    col1.metric("Countries Displayed", len(df))
    col2.metric("Avg Points", int(df["avg_points"].mean()))

    st.subheader("📊 Players by Country")
    st.bar_chart(df.set_index("country")["total_players"])

    st.dataframe(df, use_container_width=True)
