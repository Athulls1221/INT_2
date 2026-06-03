import pandas as pd
from pathlib import Path

RAW = Path("data/raw")
INTERIM = Path("data/interim")

csv_file = RAW / "polyhouse_sensors.csv"

df = pd.read_csv(
    csv_file,
    parse_dates=["timestamp"]
)

print("\nColumns:")
print(df.columns.tolist())

print("\nShape:")
print(df.shape)

print("\nDtypes:")
print(df.dtypes)

print("\nFirst 5 Rows:")
print(df.head())

print("\nInfo:")
print(df.info())

df.to_parquet(
    INTERIM / "01_loaded.parquet",
    index=False
)

print("\nSnapshot saved successfully!")