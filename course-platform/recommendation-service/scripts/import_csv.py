import pandas as pd
from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/recommendation_db"

engine = create_engine(DATABASE_URL)

df = pd.read_csv("data/recommendation_dataset_clean.csv")

# Rename columns to match PostgreSQL
df = df.rename(
    columns={
        "Title": "title",
        "Short Intro": "short_intro",
        "Category": "category",
        "Sub-Category": "sub_category",
        "Skills": "skills",
        "Instructors": "instructors",
        "Rating": "rating",
        "Number of viewers": "number_of_viewers",
    }
)

# Clean viewers column
df["number_of_viewers"] = (
    df["number_of_viewers"]
    .astype(str)
    .str.replace(",", "", regex=False)
)

df["number_of_viewers"] = pd.to_numeric(
    df["number_of_viewers"],
    errors="coerce",
)

# Clean rating
df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce",
)

# Remove invalid rows
df = df.dropna(
    subset=[
        "rating",
        "number_of_viewers",
    ]
)

# Insert into PostgreSQL
df.to_sql(
    "courses",
    engine,
    if_exists="append",
    index=False,
)

print(f"Imported {len(df)} courses successfully.")