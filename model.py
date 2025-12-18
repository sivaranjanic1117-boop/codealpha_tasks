import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load cleaned data
df = pd.read_csv("Unemployment_Cleaned.csv")

# Convert Date
df['Date'] = pd.to_datetime(df['Date'])
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month

# Encode categorical variables
le_state = LabelEncoder()
le_area = LabelEncoder()

df['State'] = le_state.fit_transform(df['State'])
df['Area'] = le_area.fit_transform(df['Area'])

# Features and target
X = df[['State', 'Area', 'Labour_Participation_Rate', 'Year', 'Month']]
y = df['Unemployment_Rate']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
print("Mean Absolute Error:", round(mean_absolute_error(y_test, y_pred), 2))
print("R2 Score:", round(r2_score(y_test, y_pred), 2))
