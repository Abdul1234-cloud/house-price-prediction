import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import numpy as np
import joblib

# Load dataset

data = pd.read_csv('datasets/Bangalore.csv')

# Remove missing values

data = data.dropna()

# Fake coordinates

data['Latitude'] = np.random.uniform(12.8, 13.2, len(data))
data['Longitude'] = np.random.uniform(77.4, 77.8, len(data))

# Features

X = data[
[
'Area',
'No. of Bedrooms',
'Latitude',
'Longitude'
]
]

# Target

y = data['Price']

# Train model

model = RandomForestRegressor(
n_estimators=100,
random_state=42
)

model.fit(X, y)

# Save model

joblib.dump(model, 'predictor/ml_model/model.pkl')

print("Model trained successfully")
