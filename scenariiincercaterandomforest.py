import pandas as pd
import numpy as np
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

# folderul cu scenarii
scenario_folder = r"D:\PROIECT LICENTA\Scenarii"
output_folder = r"D:\PROIECT LICENTA\RANDOMFOREST"

# Creare folder daca nu exista
if not os.path.exists(output_folder):
    os.makedirs(output_folder)


scenario_files = [f for f in os.listdir(scenario_folder) if f.endswith('.csv')]


results = []

for scenario_file in scenario_files:
    
    scenario_path = os.path.join(scenario_folder, scenario_file)

    data = pd.read_csv(scenario_path)

    
    features = data.iloc[:, 2:-1]  
    target = data.iloc[:, -1] 

    # Impartim datele în seturi de antrenare și testare (80%/20%)
    train_features, test_features, train_target, test_target = train_test_split(
        features, target, test_size=0.2, random_state=42
    )

    # Initializam modelul Random Forest
    model = RandomForestRegressor(n_estimators=100, random_state=42)

    # Antrenam modelul
    model.fit(train_features, train_target)

    # Predictii pentru setul de antrenare
    train_predictions = model.predict(train_features)
    train_r2 = r2_score(train_target, train_predictions)
    train_mae = mean_absolute_error(train_target, train_predictions)

    # Predictii pentru setul de testare
    test_predictions = model.predict(test_features)
    test_r2 = r2_score(test_target, test_predictions)
    test_mae = mean_absolute_error(test_target, test_predictions)

    # Adaugam rezultatele în lista
    results.append({
        'Scenario': scenario_file,
        'R2_antrenare': train_r2,
        'MAE_antrenare': train_mae,
        'R2_testare': test_r2,
        'MAE_testare': test_mae
    })

    # Salvam rezultatele intr-un fisier Excel
    train_results = train_features.copy()
    train_results['Prediction'] = train_predictions
    train_results['Target'] = train_target
    train_results.to_excel(os.path.join(output_folder, f"train_results_{scenario_file}.xlsx"), index=False)

    test_results = test_features.copy()
    test_results['Prediction'] = test_predictions
    test_results['Target'] = test_target
    test_results.to_excel(os.path.join(output_folder, f"test_results_{scenario_file}.xlsx"), index=False)

# Salvam toate metricele într-un fisier CSV
results_df = pd.DataFrame(results)
results_df.to_csv(os.path.join(output_folder, "summary_results.csv"), index=False)

print(f"Rezultatele pentru toate scenariile au fost salvate în: {output_folder}")
