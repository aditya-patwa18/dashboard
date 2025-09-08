import pandas as pd
import random
from faker import Faker

# initialize faker
fake = Faker()

# number of rows
N = 1100

# generate data
data = {
    "Name": [fake.name() for _ in range(N)],
    "score": [random.randint(0, 10) for _ in range(N)]
}

# create dataframe
df = pd.DataFrame(data)

# save as CSV
df.to_csv("StudentScores.csv", index=False)

print("✅ StudentScores.csv created successfully with 1100 rows.")
