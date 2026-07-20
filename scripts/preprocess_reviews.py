import pandas as pd

df = pd.read_csv("data/raw/bank_reviews_raw.csv")

print("Initial shape:", df.shape)

# Missing values
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Remove rows with missing review or rating
df = df.dropna(subset=["review", "rating"])

# Normalize dates
df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")

print("Final shape:", df.shape)

df.to_csv("data/raw/cleaned_reviews.csv", index=False)

print("Preprocessing complete")
