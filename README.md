# 🍲 Local Food Wastage Management System

## 📌 Purpose
Every day, restaurants, hotels, and households generate surplus food that often goes to waste, while many people remain hungry.  
This system connects **food providers** with **receivers** to ensure that extra food is distributed to those in need instead of being wasted.  

The main goals are:
- Reduce food wastage.
- Help needy individuals and organizations get surplus food.
- Track donations, claims, and expiries through a centralized dashboard.
- Provide analytics to improve future food distribution planning.

---

## 🚀 Features
- **Add & Manage Data** — Providers, Receivers, Food Listings, and Claims.
- **Dashboard with Metrics** — Real-time counts and charts for:
  - Total Providers / Receivers
  - Total Food Quantity
  - Claims
  - Food type distribution
  - Top cities by listings
- **SQL Query Runner** — 15+ predefined queries for data analysis.
- **Export to CSV** — Download data for external reporting.
- **Auto-ID Migration** — Automatically generates IDs for all tables.
- **Expiry Alerts** — View items expiring soon.
- **Interactive UI** — Sidebar navigation, hover effects, clean layout.

---

## 🛠 Tech Stack
- **Frontend/UI:** [Streamlit](https://streamlit.io/)
- **Backend:** Python
- **Database:** SQLite (`food.db`)
- **Data Handling:** Pandas
- **Visualization:** Matplotlib, Streamlit Charts

---

## 📂 Project Structure
📁 FOOD_MANAGEMENT_SYSTEM
│── app.py # Main application
│── food.db # SQLite database
│── migrate_autoincrement.py # Script to enable auto-ID
│── queries.sql # Optional SQL query storage
│── requirements.txt # Dependencies
│── README.md # Documentation