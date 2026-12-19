import pandas as pd

# load raw data
df = pd.read_csv("retail-sales-raw.csv")

# drop exact duplicates (keep first copy)
dups = df[df.duplicated(keep="first")].copy()
dups["reason"] = "exact duplicate order_id"
df_dedup = df.drop_duplicates(keep="first").copy()

# check date format strictly and missing unit_price
parsed_date = pd.to_datetime(df_dedup["date"], format="%Y-%m-%d", errors="coerce")
bad_date = parsed_date.isna()
no_price = df_dedup["unit_price"].isna()

# quarantine bad rows
quarantine = df_dedup[bad_date | no_price].copy()
quarantine["reason"] = [
    "invalid date; missing unit_price" if (bd and np_) else
    "invalid date" if bd else
    "missing unit_price"
    for bd, np_ in zip(bad_date[bad_date | no_price], no_price[bad_date | no_price])
]

# save quality log
quality_log = pd.concat([dups, quarantine], ignore_index=True)
quality_log.to_csv("quality-log.csv", index=False)

# build clean dataset
clean = df_dedup[~(bad_date | no_price)].copy()
clean["date"] = parsed_date[~(bad_date | no_price)].dt.strftime("%Y-%m-%d")
clean["region"] = clean["region"].str.strip()
clean["category"] = clean["category"].str.strip().str.title()

# revenue = quantity * unit_price for non-returned orders
clean["revenue"] = (clean["quantity"] * clean["unit_price"]).where(clean["returned"] == 0, 0.0).round(2)
clean.to_csv("retail-sales-clean.csv", index=False)

print(f"Raw: {len(df)} | Clean: {len(clean)} | Dups: {len(dups)} | Quarantined: {len(quarantine)}")
print(f"Total non-returned revenue: {clean['revenue'].sum():.2f}")
