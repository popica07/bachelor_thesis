import pandas as pd
import numpy as np
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

# Căile către fișierele CSV
train_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_train80.csv'
test_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_test20.csv'

# Încărcarea datelor
train_data = pd.read_csv(train_file_path)
test_data = pd.read_csv(test_file_path)

# Separarea valorilor de intrare (features) și ținte (target)
train_features = train_data.iloc[:, :-1] 
train_target = train_data.iloc[:, -1]     

test_features = test_data.iloc[:, :-1]
test_target = test_data.iloc[:, -1]

# Inițializarea modelului KNN
k = 2  # Numărul de vecini
model = KNeighborsRegressor(n_neighbors=k, weights='uniform', metric='nan_euclidean')  # metric='nan_euclidean' permite valorile lipsă

# Antrenarea modelului (valorile lipsă vor fi tratate automat)
model.fit(train_features, train_target)

# Predicții pentru setul de antrenare
train_predictions = model.predict(train_features)

# Calcularea metricilor pentru setul de antrenare
train_mae = mean_absolute_error(train_target, train_predictions)
train_r2 = r2_score(train_target, train_predictions)

# Predicții pentru setul de testare
test_predictions = model.predict(test_features)

# Calcularea metricilor pentru setul de testare
test_mae = mean_absolute_error(test_target, test_predictions)
test_r2 = r2_score(test_target, test_predictions)

# Afișarea metricilor
print("\nMetrici de performanță pe setul de antrenare:")
print(f"MAE (Mean Absolute Error): {train_mae}")
print(f"R² (Coeficientul de determinare): {train_r2}")

print("\nMetrici de performanță pe setul de testare:")
print(f"MAE (Mean Absolute Error): {test_mae}")
print(f"R² (Coeficientul de determinare): {test_r2}")
