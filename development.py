import pandas as pd
import random

# List of sample cities in Jammu & Kashmir
cities = [
    "Srinagar", "Jammu", "Kathua", "Baramulla", "Anantnag", "Ganderbal",
    "Udhampur", "Pulwama", "Kupwara", "Budgam", "Bandipora", "Shopian",
    "Rajouri", "Poonch", "Samba", "Kishtwar"
]

# Build data
data = {
    "City": cities,
    "development": [random.randint(1, 10) for _ in cities]
}

# Create DataFrame and save
df = pd.DataFrame(data)
df.to_csv("JK_City_Development.csv", index=False)

print("Created JK_City_Development.csv with development scores!")
