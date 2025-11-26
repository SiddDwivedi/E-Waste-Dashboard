import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

os.makedirs("data", exist_ok=True)

np.random.seed(42)
n = 1000
start = datetime(2024, 1, 1)

dates = [start + timedelta(days=int(x)) for x in np.random.randint(0, 365, n)]
regions = np.random.choice(['North', 'South', 'East', 'West', 'Central'], n)
materials = np.random.choice(['Mobile', 'Laptop', 'Battery', 'PCB', 'Printer'], n)
weights = np.round(np.random.gamma(shape=2.0, scale=1.5, size=n), 2)

df = pd.DataFrame({
    "collection_date": dates,
    "region": regions,
    "material_type": materials,
    "weight_kg": weights
})

df.to_csv("data/sample_e_waste.csv", index=False)
print("✅ Sample data saved at data/sample_e_waste.csv")