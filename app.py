import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

DB_PATH = "food.db"

# -------- Database Connection --------
def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def run_query_df(query, params=()):
    conn = get_conn()
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df

def run_exec(query, params=()):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(query, params)
    conn.commit()
    conn.close()

# -------- CRUD (Auto-ID) --------
def add_provider(data):
    run_exec("INSERT INTO providers (Name, Type, Address, City, Contact) VALUES (?, ?, ?, ?, ?)", data)

def add_receiver(data):
    run_exec("INSERT INTO receivers (Name, Type, City, Contact) VALUES (?, ?, ?, ?)", data)

def add_food_listing(data):
    run_exec("""
        INSERT INTO food_listings (Food_Name, Quantity, Expiry_Date, Provider_ID, Provider_Type, Location, Food_Type, Meal_Type)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, data)

def add_claim(data):
    run_exec("INSERT INTO claims (Food_ID, Receiver_ID, Status, Timestamp) VALUES (?, ?, ?, ?)", data)

# -------- Dashboard Metrics --------
def get_metric(query):
    df = run_query_df(query)
    return df.iloc[0, 0] if not df.empty else 0

# -------- Predefined Queries --------
QUERIES = [
    ("Providers per city", "SELECT City, COUNT(*) AS total_providers FROM providers GROUP BY City;"),
    ("Receivers per city", "SELECT City, COUNT(*) AS total_receivers FROM receivers GROUP BY City;"),
    ("Top provider types by quantity",
     "SELECT p.Type, SUM(f.Quantity) AS total_qty FROM food_listings f JOIN providers p ON f.Provider_ID = p.Provider_ID GROUP BY p.Type ORDER BY total_qty DESC;"),
    ("Contact info of providers in a city", "SELECT Name, Contact, Address FROM providers WHERE City = ?;"),
    ("Receivers with most claims",
     "SELECT r.Name, COUNT(c.Claim_ID) AS claim_count FROM claims c JOIN receivers r ON c.Receiver_ID = r.Receiver_ID GROUP BY r.Name ORDER BY claim_count DESC;"),
    ("Total quantity available", "SELECT SUM(Quantity) AS total_qty FROM food_listings;"),
    ("City with most listings", "SELECT Location, COUNT(*) AS listings FROM food_listings GROUP BY Location ORDER BY listings DESC;"),
    ("Most common food types", "SELECT Food_Type, COUNT(*) AS count FROM food_listings GROUP BY Food_Type ORDER BY count DESC;"),
    ("Claims per food item",
     "SELECT f.Food_Name, COUNT(c.Claim_ID) AS claims FROM food_listings f LEFT JOIN claims c ON f.Food_ID = c.Food_ID GROUP BY f.Food_Name;"),
    ("Provider with most completed claims",
     "SELECT p.Name, SUM(CASE WHEN c.Status='Completed' THEN 1 ELSE 0 END) AS completed FROM providers p JOIN food_listings f ON p.Provider_ID=f.Provider_ID JOIN claims c ON f.Food_ID=c.Food_ID GROUP BY p.Name ORDER BY completed DESC;"),
    ("Claim status breakdown", "SELECT Status, COUNT(*) AS count FROM claims GROUP BY Status;"),
    ("Avg quantity claimed per receiver",
     "SELECT r.Name, AVG(f.Quantity) AS avg_qty FROM claims c JOIN receivers r ON c.Receiver_ID=r.Receiver_ID JOIN food_listings f ON c.Food_ID=f.Food_ID GROUP BY r.Name;"),
    ("Most claimed meal type",
     "SELECT f.Meal_Type, COUNT(c.Claim_ID) AS claims FROM food_listings f JOIN claims c ON f.Food_ID=c.Food_ID GROUP BY f.Meal_Type ORDER BY claims DESC;"),
    ("Total donated per provider",
     "SELECT p.Name, SUM(f.Quantity) AS donated FROM providers p JOIN food_listings f ON p.Provider_ID=f.Provider_ID GROUP BY p.Name ORDER BY donated DESC;"),
    ("Items expiring soon",
     "SELECT Food_Name, Quantity, Expiry_Date FROM food_listings WHERE date(Expiry_Date) <= date('now', '+3 days');")
]

# -------- Streamlit App --------
st.set_page_config(page_title="Local Food Wastage Management System", layout="wide")

# ---- Premium Dark Theme CSS ----
st.markdown("""
    <style>
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #111 !important;
        color: white !important;
    }
    section[data-testid="stSidebar"] * {
        color: white !important;
    }

    /* Main background */
    div[data-testid="stAppViewContainer"] {
        background-color: #181818 !important;
        color: white !important;
    }

    /* Input boxes */
    input, select, textarea {
        background-color: #222 !important;
        color: white !important;
        border-radius: 6px;
        border: 1px solid #444;
    }

    /* Tabs styling */
    div[data-baseweb="tab-list"] {
        background-color: #181818 !important;
    }
    div[data-baseweb="tab"] {
        color: white !important;
    }

    /* Headings */
    h1, h2, h3, h4, h5, h6 {
        color: #ffffff !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🍲 Local Food Wastage Management System")

# Menu with Icons
menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "➕ Add Data",
        "📊 Run SQL Queries",
        "📥 Export Data"
    ]
)

# --- Dashboard ---
if menu == "🏠 Dashboard":
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Providers", get_metric("SELECT COUNT(*) FROM providers"))
    col2.metric("Receivers", get_metric("SELECT COUNT(*) FROM receivers"))
    col3.metric("Food Quantity", int(get_metric("SELECT SUM(Quantity) FROM food_listings") or 0))
    col4.metric("Claims", get_metric("SELECT COUNT(*) FROM claims"))

    st.subheader("📊 Top Cities by Listings")
    df_cities = run_query_df("SELECT Location, COUNT(*) AS listings FROM food_listings GROUP BY Location ORDER BY listings DESC LIMIT 10;")
    st.bar_chart(df_cities.set_index("Location"))

    st.subheader("🥗 Food Types Distribution")
    df_food = run_query_df("SELECT Food_Type, COUNT(*) AS count FROM food_listings GROUP BY Food_Type;")
    st.bar_chart(df_food.set_index("Food_Type"))

    st.subheader("📌 Claim Status")
    df_status = run_query_df("SELECT Status, COUNT(*) AS count FROM claims GROUP BY Status;")
    st.bar_chart(df_status.set_index("Status"))

# --- Add Data ---
elif menu == "➕ Add Data":
    tab1, tab2, tab3, tab4 = st.tabs(["Add Provider", "Add Receiver", "Add Food Listing", "Add Claim"])

    with tab1:
        with st.form("provider_form"):
            name = st.text_input("Provider Name")
            ptype = st.text_input("Provider Type")
            address = st.text_input("Address")
            city = st.text_input("City")
            contact = st.text_input("Contact")
            if st.form_submit_button("Add Provider"):
                add_provider((name, ptype, address, city, contact))
                st.success("Provider added successfully!")

    with tab2:
        with st.form("receiver_form"):
            name = st.text_input("Receiver Name")
            rtype = st.text_input("Receiver Type")
            city = st.text_input("City")
            contact = st.text_input("Contact")
            if st.form_submit_button("Add Receiver"):
                add_receiver((name, rtype, city, contact))
                st.success("Receiver added successfully!")

    with tab3:
        with st.form("food_form"):
            fname = st.text_input("Food Name")
            qty = st.number_input("Quantity", min_value=1)
            expiry = st.date_input("Expiry Date")
            pid = st.number_input("Provider ID", min_value=1)
            ptype = st.text_input("Provider Type")
            location = st.text_input("Location")
            ftype = st.text_input("Food Type")
            mtype = st.text_input("Meal Type")
            if st.form_submit_button("Add Food Listing"):
                add_food_listing((fname, qty, expiry.strftime("%Y-%m-%d"), pid, ptype, location, ftype, mtype))
                st.success("Food listing added successfully!")

    with tab4:
        with st.form("claim_form"):
            fid = st.number_input("Food ID", min_value=1)
            rid = st.number_input("Receiver ID", min_value=1)
            status = st.selectbox("Status", ["Pending", "Completed", "Cancelled"])
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if st.form_submit_button("Add Claim"):
                add_claim((fid, rid, status, timestamp))
                st.success("Claim added successfully!")

# --- Run Queries ---
elif menu == "📊 Run SQL Queries":
    query_names = [q[0] for q in QUERIES]
    choice = st.selectbox("Select a query", query_names)
    idx = query_names.index(choice)
    title, query = QUERIES[idx]

    if "?" in query:
        param_value = st.text_input("Enter parameter (e.g., city name)")
        if st.button("Run Query"):
            if param_value.strip():
                df = run_query_df(query, (param_value,))
                st.dataframe(df)
            else:
                st.warning("Please enter a value before running this query.")
    else:
        if st.button("Run Query"):
            df = run_query_df(query)
            st.dataframe(df)

# --- Export Data ---
elif menu == "📥 Export Data":
    for table in ["providers", "receivers", "food_listings", "claims"]:
        df = run_query_df(f"SELECT * FROM {table}")
        st.download_button(f"Download {table}.csv", df.to_csv(index=False), file_name=f"{table}.csv")
