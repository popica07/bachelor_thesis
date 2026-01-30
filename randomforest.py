import pandas as pd
import numpy as np
import pickle
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.impute import SimpleImputer

train_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_train80.csv'
test_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_test20.csv'

# aici incarcam datele
train_data = pd.read_csv(train_file_path)
test_data = pd.read_csv(test_file_path)

# se separa intrarile si iesirile
train_features = train_data.iloc[:, :-1]
train_target = train_data.iloc[:, -1]

test_features = test_data.iloc[:, :-1]
test_target = test_data.iloc[:, -1]

# se initiaza modelul randomforest din sklearn
model = RandomForestRegressor(n_estimators=100, random_state=42)

# aici se aplica modelul pentru datele de antrenare
model.fit(train_features, train_target)

model_file_path = 'trained_model.pkl'
with open(model_file_path, 'wb') as model_file:  #salvare modelului intr-un fisier pickle
    pickle.dump(model, model_file)

# aici se fac predictii 
train_predictions = model.predict(train_features)

# si aici avem metricile 
train_mae = mean_absolute_error(train_target, train_predictions)
train_r2 = r2_score(train_target, train_predictions)

# predictii pentru datele de testare
test_predictions = model.predict(test_features)

# metricile pentru datele de testare

test_mae = mean_absolute_error(test_target, test_predictions)
test_r2 = r2_score(test_target, test_predictions)

# afisarea metricilor
print("\nMetrici de performanță pe setul de antrenare:")
print(f"MAE (Mean Absolute Error): {train_mae}")
print(f"R² (Coeficientul de determinare): {train_r2}")

print("\nMetrici de performanță pe setul de testare:")
print(f"MAE (Mean Absolute Error): {test_mae}")
print(f"R² (Coeficientul de determinare): {test_r2}")


print(f"\nRezultatele au fost afisate!")

