import streamlit as st
from streamlit_option_menu import option_menu
import pymysql
import pandas as pd

# ------------------- CONFIG -------------------
st.set_page_config(
    page_title="Tennis Sports Analytics",
    layout="wide"
)

# ------------------- DB CONNECTION -------------------
def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='root',
        database='sports_analysis'
    )

# ------------------- SIDEBAR MENU -------------------
with st.sidebar:
    selected = option_menu(
        menu_title="🎾 Sports Analytics",
        options=[
            "Overview",
            "Competitions",
            "Venues",
            "Competitors",
            "Country Analysis"
        ],
        icons=[
            "house",
            "trophy",
            "geo-alt",
            "people",
            "globe"
        ],
        default_index=0,
        styles={
            "container": {"padding": "5px"},
            "icon": {"font-size": "18px"},
            "nav-link": {"font-size": "16px"},
            "nav-link-selected": {"background-color": "#1f77b4"},
        }
    )

# =====================================================
# 🏠 OVERVIEW
# =====================================================
if selected == "Overview":
    st.title("🏠 Tennis Sports Analytics Dashboard")

    conn = get_connection()

    col1, col2, col3 = st.columns(3)

    total_competitors = pd.read_sql(
        "SELECT COUNT(*) cnt FROM competitors", conn
    ).iloc[0, 0]

    total_countries = pd.read_sql(
        "SELECT COUNT(DISTINCT country) cnt FROM competitors", conn
    ).iloc[0, 0]

    highest_points = pd.read_sql(
        "SELECT MAX(points) FROM competitor_rankings", conn
    ).iloc[0, 0]

    col1.metric("👥 Total Competitors", total_competitors)
    col2.metric("🌍 Countries Represented", total_countries)
    col3.metric("🔥 Highest Points", highest_points)

    st.info(
        "End-to-End Sports Analytics Project using **Sportradar API → MySQL → Streamlit**"
    )

# =====================================================
# 🏆 COMPETITIONS
# =====================================================
elif selected == "Competitions":
    st.title("🏆 Competitions Analysis")
    conn = get_connection()

    st.subheader("Competition Count by Category")

    comp_cat_df = pd.read_sql("""
        SELECT c.category_name, COUNT(co.competition_id) AS competition_count
        FROM competitions co
        JOIN categories c ON co.category_id = c.category_id
        GROUP BY c.category_name
    """, conn)

    st.bar_chart(comp_cat_df.set_index("category_name"))

    st.subheader("🎾 Doubles Competitions")

    doubles_df = pd.read_sql("""
        SELECT competition_name, gender
        FROM competitions
        WHERE type = 'doubles'
    """, conn)

    st.dataframe(doubles_df, use_container_width=True)

    st.subheader("🔝 Top-Level Competitions (No Parent)")

    top_level_df = pd.read_sql("""
        SELECT competition_name, gender, type
        FROM competitions
        WHERE parent_id = ''
    """, conn)

    st.dataframe(top_level_df, use_container_width=True)

# =====================================================
# 🏟 VENUES
# =====================================================
elif selected == "Venues":
    st.title("🏟 Venues & Complexes")
    conn = get_connection()

    venues_df = pd.read_sql("""
        SELECT v.venue_name, v.city_name, v.country_name, c.complex_name
        FROM venues v
        JOIN complexes c ON v.complex_id = c.complex_id
    """, conn)

    st.dataframe(venues_df, use_container_width=True)

    st.subheader("Venues by Country")

    venue_country = (
        venues_df.groupby("country_name")
        .size()
        .reset_index(name="venue_count")
    )

    st.bar_chart(venue_country.set_index("country_name"))

# =====================================================
# 👥 COMPETITORS
# =====================================================
elif selected == "Competitors":
    st.title("👥 Competitor Rankings")
    conn = get_connection()

    rank_range = st.slider(
        "Select Rank Range",
        min_value=1,
        max_value=100,
        value=(1, 10)
    )

    competitors_df = pd.read_sql(f"""
        SELECT c.name, c.country, r.competitor_rank, r.points, r.movement
        FROM competitors c
        JOIN competitor_rankings r ON c.competitor_id = r.competitor_id
        WHERE r.competitor_rank BETWEEN {rank_range[0]} AND {rank_range[1]}
        ORDER BY r.competitor_rank
    """, conn)

    st.dataframe(competitors_df, use_container_width=True)

    st.subheader("🔥 Top 10 Competitors by Points")

    top_points_df = competitors_df.sort_values(
        by="points", ascending=False
    ).head(10)

    st.bar_chart(top_points_df.set_index("name")["points"])

# =====================================================
# 🌍 COUNTRY ANALYSIS
# =====================================================
elif selected == "Country Analysis":
    st.title("🌍 Country-Wise Analysis")
    conn = get_connection()

    country_df = pd.read_sql("""
        SELECT c.country,
               COUNT(*) AS total_competitors,
               AVG(r.points) AS avg_points
        FROM competitors c
        JOIN competitor_rankings r ON c.competitor_id = r.competitor_id
        GROUP BY c.country
        ORDER BY total_competitors DESC
    """, conn)

    st.dataframe(country_df, use_container_width=True)

    st.subheader("Competitors Distribution by Country")
    st.bar_chart(country_df.set_index("country")["total_competitors"])
