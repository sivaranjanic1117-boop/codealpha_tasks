import pandas as pd
import matplotlib.pyplot as plt
import os

# Create folder to save plots
if not os.path.exists("plots"):
    os.makedirs("plots")

# Load cleaned dataset
df = pd.read_csv("Unemployment_Cleaned.csv")

# Convert Date
df['Date'] = pd.to_datetime(df['Date'])

# ==============================
# 1. Overall Unemployment Trend
# ==============================
plt.figure(figsize=(10, 5))
plt.plot(df['Date'], df['Unemployment_Rate'], color='blue', marker='o', linewidth=1)
plt.xlabel("Year")
plt.ylabel("Unemployment Rate (%)")
plt.title("Unemployment Rate Trend in India")
plt.grid(True)
plt.tight_layout()
plt.savefig("plots/unemployment_trend.png")
plt.show()

# =================================
# 2. Rural vs Urban Unemployment
# =================================
area_avg = df.groupby('Area')['Unemployment_Rate'].mean()

plt.figure(figsize=(6, 5))
area_avg.plot(kind='bar', color=['green', 'orange'])
plt.xlabel("Area")
plt.ylabel("Average Unemployment Rate (%)")
plt.title("Rural vs Urban Unemployment Rate")
plt.grid(axis='y')
plt.tight_layout()
plt.savefig("plots/rural_vs_urban.png")
plt.show()

# =================================
# 3. State-wise Unemployment (Top 10)
# =================================
state_avg = df.groupby('State')['Unemployment_Rate'].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
state_avg.head(10).plot(kind='bar', color='red')
plt.xlabel("State")
plt.ylabel("Average Unemployment Rate (%)")
plt.title("Top 10 States with Highest Unemployment Rate")
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y')
plt.tight_layout()
plt.savefig("plots/top_10_states.png")
plt.show()

# ==============================
# 4. COVID-19 Impact Analysis
# ==============================
covid_start = pd.to_datetime("2020-03-01")

pre_covid = df[df['Date'] < covid_start]
post_covid = df[df['Date'] >= covid_start]

print("Average Unemployment Rate:")
print("Pre-COVID :", round(pre_covid['Unemployment_Rate'].mean(), 2))
print("Post-COVID:", round(post_covid['Unemployment_Rate'].mean(), 2))

plt.figure(figsize=(10, 5))
plt.plot(pre_covid['Date'], pre_covid['Unemployment_Rate'],
         label='Pre-COVID', color='green')
plt.plot(post_covid['Date'], post_covid['Unemployment_Rate'],
         label='Post-COVID', color='red')
plt.xlabel("Year")
plt.ylabel("Unemployment Rate (%)")
plt.title("Impact of COVID-19 on Unemployment in India")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("plots/covid_impact.png")
plt.show()
