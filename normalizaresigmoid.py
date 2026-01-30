import pandas as pd
import numpy as np

# Calea către fișierul CSV original
file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features.csv'

# Încărcăm datele din CSV
print(f"Încărcăm datele din fișierul: {file_path}")
data = pd.read_csv(file_path, header=None)  # Încărcăm datele fără să tratăm prima linie ca antet
print(f"Datele au fost încărcate cu succes. Dimensiunea datelor: {data.shape}")

# Salvăm prima linie (antetul) separat
header = data.iloc[0]
data_values = data.iloc[1:].astype(float)  # Ignorăm prima linie pentru procesare

# Cream un DataFrame gol pentru datele normalizate
normalized_data = pd.DataFrame()

# Normalizăm toate coloanele folosind kernel-ul sigmoid
for column in data_values.columns:
    print(f"Procesăm coloana: {header[column]}")
    # Eliminăm valorile extreme folosind percentilă
    lower_bound = np.percentile(data_values[column].dropna(), 1)
    upper_bound = np.percentile(data_values[column].dropna(), 99)
    data_values[column] = np.clip(data_values[column], lower_bound, upper_bound)

    mean_value = data_values[column].mean()  # Calculăm media coloanei
    std_dev = data_values[column].std(skipna=True)  # Calculăm deviația standard a coloanei, ignorând valorile NaN
    print(f"Media coloanei {header[column]}: {mean_value}, Deviația standard: {std_dev}")

    # Verificăm dacă deviația standard este foarte mică
    if std_dev < 1e-10:
        print(f"Deviația standard este foarte mică pentru coloana {header[column]}. Setăm toate valorile la 0.5.")
        normalized_data[column] = 0.5  # Setăm toate valorile la 0.5
    else:
        sigmoid_values = 1 / (1 + np.exp(-(data_values[column] - mean_value) / std_dev))
        normalized_data[column] = (sigmoid_values - sigmoid_values.min()) / (sigmoid_values.max() - sigmoid_values.min())
        print(f"Kernel sigmoid aplicat și normalizat între 0 și 1 pentru coloana {header[column]}.")

# Adăugăm prima linie (antetul) înapoi la începutul setului de date normalizat
normalized_data.columns = header  # Restaurăm antetul ca nume de coloane
normalized_data = pd.concat([header.to_frame().T, normalized_data], ignore_index=True)

# Salvăm setul de date normalizat într-un nou fișier CSV
output_file_path = 'D:/PROIECT LICENTA/csvfinaldate_24features_normalizat_sigmoid.csv'
print(f"Salvăm datele normalizate în fișierul: {output_file_path}")
normalized_data.to_csv(output_file_path, index=False, header=False)

print(f"Setul de date normalizat a fost salvat în: {output_file_path}")
