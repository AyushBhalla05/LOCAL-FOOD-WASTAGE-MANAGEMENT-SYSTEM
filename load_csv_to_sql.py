import pandas as pd
from database import create_connection

def load_csv_to_sql():
    conn = create_connection()

    # Load providers
    providers = pd.read_csv('data/providers_data.csv')
    providers.to_sql('providers', conn, if_exists='append', index=False)

    # Load receivers
    receivers = pd.read_csv('data/receivers_data.csv')
    receivers.to_sql('receivers', conn, if_exists='append', index=False)

    # Load food listings
    food_listings = pd.read_csv('data/food_listings_data.csv')
    food_listings.to_sql('food_listings', conn, if_exists='append', index=False)

    # Load claims
    claims = pd.read_csv('data/claims_data.csv')
    claims.to_sql('claims', conn, if_exists='append', index=False)

    conn.close()

if __name__ == "__main__":
    load_csv_to_sql()
