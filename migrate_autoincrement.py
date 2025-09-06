import sqlite3

conn = sqlite3.connect("food.db")
cur = conn.cursor()

# Step 1: Rename old tables
cur.execute("ALTER TABLE providers RENAME TO old_providers;")
cur.execute("ALTER TABLE receivers RENAME TO old_receivers;")
cur.execute("ALTER TABLE food_listings RENAME TO old_food_listings;")
cur.execute("ALTER TABLE claims RENAME TO old_claims;")

# Step 2: Create new tables with AUTOINCREMENT IDs
cur.execute("""
CREATE TABLE providers (
    Provider_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT,
    Type TEXT,
    Address TEXT,
    City TEXT,
    Contact TEXT
);
""")

cur.execute("""
CREATE TABLE receivers (
    Receiver_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT,
    Type TEXT,
    City TEXT,
    Contact TEXT
);
""")

cur.execute("""
CREATE TABLE food_listings (
    Food_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Food_Name TEXT,
    Quantity INTEGER,
    Expiry_Date TEXT,
    Provider_ID INTEGER,
    Provider_Type TEXT,
    Location TEXT,
    Food_Type TEXT,
    Meal_Type TEXT
);
""")

cur.execute("""
CREATE TABLE claims (
    Claim_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Food_ID INTEGER,
    Receiver_ID INTEGER,
    Status TEXT,
    Timestamp TEXT
);
""")

# Step 3: Copy data from old tables (without IDs)
cur.execute("INSERT INTO providers (Name, Type, Address, City, Contact) SELECT Name, Type, Address, City, Contact FROM old_providers;")
cur.execute("INSERT INTO receivers (Name, Type, City, Contact) SELECT Name, Type, City, Contact FROM old_receivers;")
cur.execute("INSERT INTO food_listings (Food_Name, Quantity, Expiry_Date, Provider_ID, Provider_Type, Location, Food_Type, Meal_Type) SELECT Food_Name, Quantity, Expiry_Date, Provider_ID, Provider_Type, Location, Food_Type, Meal_Type FROM old_food_listings;")
cur.execute("INSERT INTO claims (Food_ID, Receiver_ID, Status, Timestamp) SELECT Food_ID, Receiver_ID, Status, Timestamp FROM old_claims;")

# Step 4: Drop old tables
cur.execute("DROP TABLE old_providers;")
cur.execute("DROP TABLE old_receivers;")
cur.execute("DROP TABLE old_food_listings;")
cur.execute("DROP TABLE old_claims;")

conn.commit()
conn.close()

print("Migration complete ✅ — IDs are now auto-generated.")
