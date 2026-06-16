# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("D:\\CodeAlpha internship\\datasets\\Unemployment_Rate_upto_11_2020.csv")
print("First 5 Rows:")
print(df.head())
print("\nDataset Shape:")
print(df.shape)
print("\nColumn Names:")
print(df.columns)
# Remove extra spaces from column names
df.columns = df.columns.str.strip()
# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove missing values
df.dropna(inplace=True)

# Check duplicates
print("\nDuplicate Rows:", df.duplicated().sum())


print("\nSummary Statistics:")
print(df.describe())

# Average unemployment by state
state_unemployment = df.groupby('Region')[
    'Estimated Unemployment Rate (%)'
].mean().sort_values(ascending=False)

print("\nAverage Unemployment Rate by State:")
print(state_unemployment)


plt.figure(figsize=(12,8))

state_unemployment.plot(kind='bar')

plt.title("Average Unemployment Rate by State")
plt.xlabel("State")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=90)

plt.tight_layout()
plt.show()


monthly_unemployment = df.groupby('Date')[
    'Estimated Unemployment Rate (%)'
].mean()

plt.figure(figsize=(12,6))

monthly_unemployment.plot()

plt.title("Unemployment Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Average Unemployment Rate (%)")

plt.grid(True)
plt.show()


covid_period = df[df['Date'] >= '2020-03-01']

plt.figure(figsize=(12,6))

sns.lineplot(
    x='Date',
    y='Estimated Unemployment Rate (%)',
    data=covid_period
)

plt.title("Impact of COVID-19 on Unemployment")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")

plt.show()

plt.figure(figsize=(8,5))

sns.boxplot(
    x='Area',
    y='Estimated Unemployment Rate (%)',
    data=df
)

plt.title("Urban vs Rural Unemployment")
plt.show()
plt.figure(figsize=(8,6))

numeric_df = df[
    [
        'Estimated Unemployment Rate (%)',
        'Estimated Employed',
        'Estimated Labour Participation Rate (%)'
    ]
]

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")

plt.show()


top10 = state_unemployment.head(10)

plt.figure(figsize=(10,6))

sns.barplot(
    x=top10.values,
    y=top10.index
)

plt.title("Top 10 States with Highest Unemployment")
plt.xlabel("Unemployment Rate (%)")
plt.ylabel("State")

plt.show()


print("\nHighest Unemployment State:")
print(state_unemployment.idxmax())

print("\nHighest Average Unemployment Rate:")
print(round(state_unemployment.max(), 2))

print("\nLowest Unemployment State:")
print(state_unemployment.idxmin())

print("\nLowest Average Unemployment Rate:")
print(round(state_unemployment.min(), 2))