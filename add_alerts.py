import pandas as pd
import numpy as np
from faker import Faker

# Initialize Faker
fake = Faker()

# Load dataset
df = pd.read_csv("StressLevelDataset.csv")

# Add random scores between 1 and 10
df["Urgent_Alert"] = np.random.randint(1, 11, size=len(df))

# Add random names
df["Name"] = [fake.name() for _ in range(len(df))]

# Save updated dataset
df.to_csv("StressLevelDataset_with_names.csv", index=False)

print("✅ New file saved: StressLevelDataset_with_names.csv")
