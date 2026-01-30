import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.impute import SimpleImputer

train_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_train60.csv'
test_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_test40.csv'

# Se încarcă datele
train_data = pd.read_csv(train_file_path)
test_data = pd.read_csv(test_file_path)

# Se separă intrările și țintele
train_features = train_data.iloc[:, :-1]  
train_target = train_data.iloc[:, -1]    

test_features = test_data.iloc[:, :-1]
test_target = test_data.iloc[:, -1]

# Se inițiază modelul de regresie liniară
model = LinearRegression()

# Se antrenează modelul pe setul de antrenare
model.fit(train_features, train_target)

# Predicții pentru setul de antrenare
train_predictions = model.predict(train_features)

# Metrici pentru setul de antrenare
train_mae = mean_absolute_error(train_target, train_predictions)
train_r2 = r2_score(train_target, train_predictions)

# Predicții pentru setul de testare
test_predictions = model.predict(test_features)

# Metrici pentru setul de testare
test_mae = mean_absolute_error(test_target, test_predictions)
test_r2 = r2_score(test_target, test_predictions)

# Afișarea metricilor de performanță
print("\nMetrici de performanță pe setul de antrenare:")
print(f"MAE (Mean Absolute Error): {train_mae}")
print(f"R² (Coeficientul de determinare): {train_r2}")

print("\nMetrici de performanță pe setul de testare:")
print(f"MAE (Mean Absolute Error): {test_mae}")
print(f"R² (Coeficientul de determinare): {test_r2}")
