import random
import polars as pl
from datetime import datetime, timedelta
from typing import List
import numpy as np

class SyntheticDataGenerator:
    def __init__(self, seed: int = 42):
        random.seed(seed)
        np.random.seed(seed)

        self.merchants = [
            "Amazon", "Walmart", "Target", "Starbucks", "McDonald's",
            "Shell", "CVS Pharmacy", "Home Depot", "Best Buy", "Kroger",
            "Uber", "Lyft", "Netflix", "Apple Store", "Google Play"
        ]

        self.mccs = [
            "5411",  # Grocery
            "5812",  # Restaurants
            "5541",  # Gas stations
            "5912",  # Drug stores
            "5977",  # Online retail
            "4121",  # Taxi/Rideshare
            "5734",  # Software/digital
        ]

        # Major US cities for location generation
        self.cities = [
            (40.7128, -74.0060),  # NYC
            (34.0522, -118.2437), # LA
            (41.8781, -87.6298),  # Chicago
            (29.7604, -95.3698),  # Houston
            (33.4484, -112.0740), # Phoenix
        ]

    def generate_user_profile(self, user_id: str) -> dict:
        """Generate consistent user profile"""
        # Use user_id hash for consistent randomness per user
        user_hash = hash(user_id) % 1000000
        random.seed(user_hash)

        home_city = random.choice(self.cities)
        avg_transaction_amount = random.uniform(20, 200)
        preferred_merchants = random.sample(self.merchants, k=random.randint(3, 6))

        random.seed()  # Reset seed

        return {
            "home_lat": home_city[0],
            "home_lon": home_city[1],
            "avg_amount": avg_transaction_amount,
            "preferred_merchants": preferred_merchants
        }

    def generate_normal_transaction(self, user_id: str, profile: dict, timestamp: datetime) -> dict:
        """Generate a normal transaction for a user"""
        # Stay near home location (90% of time)
        if random.random() < 0.9:
            lat = profile["home_lat"] + random.uniform(-0.1, 0.1)
            lon = profile["home_lon"] + random.uniform(-0.1, 0.1)
        else:
            # Travel transaction
            lat = random.uniform(25, 49)  # US latitude range
            lon = random.uniform(-125, -66)  # US longitude range

        # Amount varies around user's average
        amount = max(5, np.random.normal(profile["avg_amount"], profile["avg_amount"] * 0.3))

        # Prefer user's merchants 70% of time
        if random.random() < 0.7:
            merchant = random.choice(profile["preferred_merchants"])
        else:
            merchant = random.choice(self.merchants)

        return {
            "user_id": user_id,
            "amount": round(amount, 2),
            "merchant": merchant,
            "mcc": random.choice(self.mccs),
            "ts": timestamp,
            "lat": round(lat, 6),
            "lon": round(lon, 6),
            "device_id": f"device_{user_id}",
            "is_fraud": False
        }

    def generate_fraud_transaction(self, user_id: str, profile: dict, timestamp: datetime) -> dict:
        """Generate a fraudulent transaction with specific patterns"""
        fraud_type = random.choice([
            "high_amount",     # Unusually high amount
            "velocity",        # Many transactions quickly
            "geographic",      # Transaction far from home
            "device_mismatch"  # Different device
        ])

        transaction = self.generate_normal_transaction(user_id, profile, timestamp)
        transaction["is_fraud"] = True

        if fraud_type == "high_amount":
            # 5-20x normal amount
            transaction["amount"] = profile["avg_amount"] * random.uniform(5, 20)

        elif fraud_type == "geographic":
            # Transaction very far from home
            transaction["lat"] = random.uniform(25, 49)
            transaction["lon"] = random.uniform(-125, -66)
            # Ensure it's far from home
            while (abs(transaction["lat"] - profile["home_lat"]) < 5 and
                   abs(transaction["lon"] - profile["home_lon"]) < 5):
                transaction["lat"] = random.uniform(25, 49)
                transaction["lon"] = random.uniform(-125, -66)

        elif fraud_type == "device_mismatch":
            # Different device
            transaction["device_id"] = f"fraud_device_{random.randint(1000, 9999)}"

        return transaction

    def generate_dataset(self, num_transactions: int = 100000, fraud_rate: float = 0.03) -> pl.DataFrame:
        """Generate complete synthetic dataset"""
        print(f"Generating {num_transactions} transactions with {fraud_rate*100}% fraud rate...")

        # Generate user IDs
        num_users = min(1000, num_transactions // 20)  # Average 20 transactions per user
        user_ids = [f"user_{i:04d}" for i in range(num_users)]

        # Create user profiles
        user_profiles = {uid: self.generate_user_profile(uid) for uid in user_ids}

        transactions = []
        start_time = datetime.now() - timedelta(days=30)

        for i in range(num_transactions):
            if i % 10000 == 0:
                print(f"Generated {i} transactions...")

            user_id = random.choice(user_ids)
            profile = user_profiles[user_id]

            # Random timestamp in last 30 days
            random_seconds = random.randint(0, 30 * 24 * 3600)
            timestamp = start_time + timedelta(seconds=random_seconds)

            # Decide if fraud
            is_fraud = random.random() < fraud_rate

            if is_fraud:
                transaction = self.generate_fraud_transaction(user_id, profile, timestamp)
            else:
                transaction = self.generate_normal_transaction(user_id, profile, timestamp)

            transaction["id"] = i + 1
            transactions.append(transaction)

        # Convert to Polars DataFrame
        df = pl.DataFrame(transactions)

        # Sort by timestamp
        df = df.sort("ts")

        print(f"Generated {len(df)} transactions")
        print(f"Fraud transactions: {df.filter(pl.col('is_fraud') == True).height}")
        print(f"Normal transactions: {df.filter(pl.col('is_fraud') == False).height}")

        return df

def main():
    """Generate and save synthetic dataset"""
    generator = SyntheticDataGenerator()
    df = generator.generate_dataset(100000, 0.03)

    # Save to CSV
    df.write_csv("synthetic_transactions.csv")
    print("Dataset saved to synthetic_transactions.csv")

    # Display summary statistics
    print("\nDataset Summary:")
    print(f"Total transactions: {len(df)}")
    print(f"Date range: {df['ts'].min()} to {df['ts'].max()}")
    print(f"Amount range: ${df['amount'].min():.2f} to ${df['amount'].max():.2f}")
    print(f"Unique users: {df['user_id'].n_unique()}")
    print(f"Unique merchants: {df['merchant'].n_unique()}")

if __name__ == "__main__":
    main()