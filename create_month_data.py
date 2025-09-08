import pandas as pd

# Monthly counseling sessions
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
sessions = [20,25,30,40,35,50,55,45,38,28,22,18]  # sample pattern

monthly_df = pd.DataFrame({"Month": months, "Sessions": sessions})
monthly_df.to_csv("MonthlySessions.csv", index=False)

print("✅ MonthlySessions.csv created successfully")
