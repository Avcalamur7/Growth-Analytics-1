"""Keeps about 1 in 100 users, with all their events, from the big Kaggle file."""
import pandas as pd

parts = []
for chunk in pd.read_csv("data/2019-Oct.csv", chunksize=500_000):
    parts.append(chunk[chunk["user_id"] % 100 == 0])
    print(".", end="", flush=True)   # progress dot(to verify the program is working)

sample = pd.concat(parts)
sample.to_csv("data/sample.csv", index=False)
print("\nSaved", len(sample), "rows")
